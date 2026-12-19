#!/usr/bin/env python3
"""ADDIE tracker server (stdlib plus the repo's own scripts). Binds to 127.0.0.1 only.

Shows every journey under journeys/ : an overview of all projects, then one page per project with
the five ADDIE phases (Analyze, Design, Develop, Implement, Evaluate), then a deep dive per phase
down to the content itself. Reads the files; writes only comments and cascades through
scripts/sync_addie.py.

Usage: python3 journeys/<slug>/tracker/serve.py [--journey <dir>] [--journeys <folder>] [--port 8765]
"""
import argparse, hashlib, json, re, sys, webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlparse, parse_qs

import yaml

HERE = Path(__file__).resolve().parent


def find_root() -> Path:
    for p in [HERE, *HERE.parents]:
        if (p / "scripts" / "sync_addie.py").exists():
            return p
    sys.exit("error: scripts/sync_addie.py not found above the tracker folder")


ROOT = find_root()
sys.path.insert(0, str(ROOT / "scripts"))
import sync_addie as S  # noqa: E402

try:
    import check_lineage as L  # noqa: E402
except Exception:  # the checker is optional for the tracker
    L = None

JOURNEYS = ROOT / "journeys"
PATHWAYS = ROOT / "apps" / "training" / "content" / "pathways"
LEVELS = {"journey", "analysis", "design_option", "session", "topic", "screen_plan", "screen", "implement", "evaluate"}
FORMATS = {"quick_note", "excel_cell", "transcript_paste", "eval_flag", "persona_check", "freeform"}
CASCADES = {"analysis", "design", "topic", "screen_plan", "implement", "evaluate"}
SCORE = {"full": 1.0, "partial": 0.5, "missing": 0.0}
KNOW_DIMS = ("facts", "evidence", "currency", "company_fit")

# How far a piece of work counts toward its phase.
W = {"done": 1.0, "review": 0.75, "draft": 0.4, "stale": 0.5, "legacy": 0.25, "todo": 0.0}
PHASES = [
    ("analyze", "Analyze", "A"), ("design", "Design", "D"), ("develop", "Develop", "D"),
    ("implement", "Implement", "I"), ("evaluate", "Evaluate", "E"),
]
PHASE_LEVELS = {
    "analyze": {"analysis"}, "design": {"design", "design_option", "session", "topic"},
    "develop": {"screen_plan", "screen"}, "implement": {"implement"}, "evaluate": {"evaluate"},
}
PHASE_BLURB = {
    "analyze": "The analysis file: topic, audience and its maturity, constraints, goals, learning need and hypotheses, objectives and the hand-off to design. Each element below is what the file records; the owner validates it.",
    "design": "Decided in this order: the research brief, then the course structure (sessions, titles, goals, budgets), then for each session its frame (goal, skills, outcomes, assessment), the method trail (concept map to visuals) and last the blueprint rows. A session waits until the structure is validated.",
    "develop": "Built from the approved blueprint rows, in order: page list, screens, attendee text, then interactions, graphics and the trainer screen. The screens, checked against the approved page list: attendee text, interactions, graphics on the audience side; speaker notes, engagement figures, deep dives and sources on the trainer side.",
    "implement": "What is released to learners: screens approved for delivery, pages and interactions published in the training app, the run sheet for the trainer.",
    "evaluate": "What is learned from delivery: evaluation notes, the recalibration thresholds, the simulated panel read, and the real signals a live session will add.",
}
STEPS = [
    (1, "Objectives and concept map"), (2, "Benchmark of similar courses"), (3, "Evidence"),
    (4, "Sequencing and angle"), (5, "Narrative with page list"), (6, "Owner's opinion on the page list"),
    (7, "Visuals"), (8, "Blueprint rows"),
]
SECTIONS = [
    ("Audience and context", r"target audience"), ("Learner personas", r"persona"), ("Constraints", r"^constraints"),
    ("Goals", r"^goals"), ("Learning problem and gaps", r"learning problem"), ("Hypothesis register", r"hypothesis register"),
    ("Objectives", r"^objectives"), ("Session grouping and design handoff", r"design handoff|topic clusters|session grouping"),
    ("Evidence and sources", r"evidence (&|and) sources"),
]
ALLOWED_DIRS = {"addie", "kb", "modules", "reviews", "style"}
ALLOWED_EXT = {".md", ".yaml", ".yml", ".json", ".jsonl", ".csv", ".txt", ".html"}


# ---------- small helpers ----------

def fm_split(text: str):
    m = re.match(r"^---\n(.*?)\n---\n?", text, re.S)
    if not m:
        return {}, text
    try:
        d = yaml.safe_load(m.group(1)) or {}
    except Exception:
        d = {}
    if not isinstance(d, dict):
        d = {}
    return {k: (v if isinstance(v, (dict, list)) else str(v)) for k, v in d.items()}, text[m.end():]


def sections_of(text: str, level: int = 2) -> dict:
    out, cur = {}, None
    for ln in text.splitlines():
        m = re.match(r"^(#{1,6})\s+(.*)", ln)
        if m and len(m.group(1)) == level:
            cur = m.group(2).strip()
            out[cur] = []
        elif cur is not None:
            out[cur].append(ln)
    return {k: "\n".join(v).strip() for k, v in out.items()}


def section_text(text: str, heading: str) -> str:
    lines, out, level, on = text.splitlines(), [], 0, False
    for ln in lines:
        m = re.match(r"^(#{1,6})\s+(.*)", ln)
        if m:
            if on and len(m.group(1)) <= level:
                break
            if not on and m.group(2).strip() == heading:
                on, level = True, len(m.group(1))
        if on:
            out.append(ln)
    return "\n".join(out)


def open_points(text: str) -> list:
    m = re.search(r"^## (?:Open points|Open questions|Questions)[^\n]*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    out, cur = [], None
    for ln in (m.group(1).splitlines() if m else []):
        if re.match(r"^\s*(\d+\.|[-*])\s+", ln):
            if cur:
                out.append(cur)
            cur = re.sub(r"^\s*(\d+\.|[-*])\s+", "", ln).strip()
        elif cur and ln.strip() and not ln.startswith("|"):
            cur += " " + ln.strip()
    if cur:
        out.append(cur)
    return [re.sub(r"\*\*|`", "", x)[:280] for x in out if not x.startswith("~~")]


def st_from_status(s) -> str:
    return {"approved": "done", "in_review": "review", "reviewed": "review", "draft": "draft",
            "stale_upstream": "stale", "rework_late": "stale"}.get(str(s or "").strip(), "draft")


def node(nid, label, state="info", ref=None, meta="", children=None, chips=None, comment=None):
    n = {"id": nid, "label": label, "state": state}
    if state in W:
        n["w"] = W[state]
    if ref:
        n["ref"] = ref
    if meta:
        n["meta"] = meta
    if chips:
        n["chips"] = chips
    if comment:
        n["comment"] = comment
    if children is not None:
        n["children"] = children
        pct, st = roll(children)
        n["pct"] = pct
        if state == "info" or children:
            n["state"] = st
        n["w"] = pct / 100
    return n


def roll(children):
    ks = [c for c in children if c.get("w") is not None]
    if not ks:
        return 0, "todo"
    pct = round(100 * sum(c["w"] for c in ks) / len(ks))
    sts = [c["state"] for c in ks]
    if all(s == "done" for s in sts):
        st = "done"
    elif all(s == "todo" for s in sts):
        st = "todo"
    elif all(s == "legacy" for s in sts):
        st = "legacy"
    elif any(s == "stale" for s in sts):
        st = "stale"
    else:
        st = "progress"
    return pct, st


def md_cell(x) -> str:
    return re.sub(r"\s+", " ", str(x if x is not None else "")).replace("|", "/").strip()



# ---------- elements: what each stage records, in the format of its output ----------

def h(x) -> str:
    return hashlib.sha1(str(x).encode()).hexdigest()[:10]


def plain(s) -> str:
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", str(s))
    return re.sub(r"\*\*|`", "", s)


def clip(s, n=190) -> str:
    s = " ".join(plain(s).split())
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def parse_tables(text: str):
    L, out, i = text.splitlines(), [], 0
    cells = lambda r: [c.strip() for c in r.strip().strip("|").split("|")]
    while i < len(L):
        if L[i].startswith("|") and i + 1 < len(L) and re.match(r"^\|[\s:|-]+\|?\s*$", L[i + 1]):
            head, rows = cells(L[i]), []
            i += 2
            while i < len(L) and L[i].startswith("|"):
                rows.append(cells(L[i]))
                i += 1
            out.append((head, rows))
        else:
            i += 1
    return out


def md_table(head, rows) -> str:
    return "\n".join(["| " + " | ".join(md_cell(c) for c in head) + " |", "|" + "---|" * len(head)] +
                     ["| " + " | ".join(md_cell(c) for c in r) + " |" for r in rows])


def strength(cell) -> str:
    m = re.findall(r"\b(Strong|Indicative|Assumed)\b", str(cell))
    return m[-1].lower() if m else ""


def scr_sections(body: str) -> dict:
    out, cur = {}, None
    for ln in body.splitlines():
        m = re.match(r"^#{2,3}\s+(.*)", ln)
        if m:
            cur = m.group(1).strip().lower()
            out[cur] = []
        elif cur is not None:
            out[cur].append(ln)
    return {k: "\n".join(v).strip() for k, v in out.items()}


def has_text(s) -> bool:
    s = (s or "").strip()
    return len(s) > 12 and not re.match(r"^(none|n/a|not applicable)\b", s, re.I)


try:
    import publish_journey as PJ
    INTERACTIVE = set(PJ.INTERACTIVE)
except Exception:
    INTERACTIVE = {"diagnostic_poll", "decision_scenario", "spot_the_flaw", "compare_and_rank", "before_after_rewrite",
                   "tradeoff_slider_or_toggles", "copy_prompt_sandbox", "live_prompt_chat", "commitment_card"}


class Elements:
    def vals(self):
        if getattr(self, "_vals", None) is None:
            self._vals = {r.get("vref"): r for r in S.read_jsonl(self.j / "reviews" / "validations.jsonl")}
        return self._vals

    def graph(self):
        if getattr(self, "_graph", None) is None:
            g = {}
            for k in ("analyze", "design", "develop", "implement", "evaluate"):
                for e in getattr(self, f"{k}_elements")():
                    g[e["id"]] = e
            self._graph = g
        return self._graph

    def needs_of(self, vref):
        """The hierarchy: what must be validated before this element can be. Mirrors the order of the skills."""
        p, g = vref.split(":"), self.graph()
        ph = p[0]
        if ph == "analyze":
            ch = {"problem": ["audience", "constraints", "goals"], "gaps": ["problem"], "needs": ["gaps"], "topics": ["gaps"], "bundling": ["gaps"],
                  "objectives": ["needs", "topics", "bundling"], "handoff": ["objectives"]}
            return [f"analyze:{k}" for k in ch.get(p[1], [])]
        if ph == "design":
            if p[1] == "journey":
                return {"research": ["analyze:objectives", "analyze:handoff"], "direction": ["design:journey:research"],
                        "structure": ["design:journey:direction"]}.get(p[2], [])
            sid = p[1]
            seq = ["goal", "skills", "outcomes", "assessment"] + [f"step{n}" for n in range(1, 8)] + ["topics", "mix"]
            if p[2] == "goal":
                return ["design:journey:structure"]
            return [f"design:{sid}:{seq[seq.index(p[2]) - 1]}"] if p[2] in seq else []
        if ph == "develop":
            sid = p[1]
            ch = {"pagelist": [f"design:{sid}:topics"], "screens": [f"develop:{sid}:pagelist"], "attendee": [f"develop:{sid}:screens"],
                  "interactions": [f"develop:{sid}:attendee"], "graphics": [f"develop:{sid}:attendee"], "script": [f"develop:{sid}:attendee"],
                  "kpis": [f"develop:{sid}:script"], "deepdive": [f"develop:{sid}:script"], "sources": [f"develop:{sid}:deepdive"]}
            return ch.get(p[2], [])
        if ph == "implement":
            if p[1] == "journey":
                return []
            sid = p[1]
            if p[2] == "approved":
                return [v for v in g if v.startswith(f"develop:{sid}:") and not v.endswith(":legacy")]
            return {"pages": [f"implement:{sid}:approved"], "interactions": [f"implement:{sid}:pages"], "runsheet": [f"implement:{sid}:pages"]}.get(p[2], [])
        if ph == "evaluate":
            if p[1] == "journey" or p[2] == "panel":
                return []
            return [f"implement:{p[1]}:runsheet"]
        return []

    def element(self, vref, group, label, summary="", text="", base="review", source="", session=None, hint="", note="", hash_src=None):
        e = {"id": vref, "group": group, "label": label, "summary": summary, "source": source, "session": session, "hint": hint}
        if not str(text).strip() and not summary:
            e.update(state="todo", valid="missing", hash="", text="")
            return e
        hs = h(hash_src if hash_src is not None else (summary + "\n" + str(text)))
        rec = self.vals().get(vref)
        if rec and rec.get("hash") == hs:
            state, valid = "done", "validated"
        elif rec:
            state, valid = "stale", "changed"
        elif base == "done":
            state, valid = "done", "approved"
        elif base == "review":
            state, valid = "review", "to_validate"
        elif base == "stale":
            state, valid = "stale", "out_of_date"
        elif base == "legacy":
            state, valid = "legacy", "earlier_method"
        else:
            state, valid = "draft", "draft"
        e.update(state=state, valid=valid, hash=hs, text=str(text), note=note if valid == "approved" else "")
        if rec:
            e["validated"] = {"by": rec.get("by", ""), "ts": str(rec.get("ts", ""))[:10], "note": rec.get("note", "")}
        return e

    # --- Analyze: the analysis file, element by element
    def analyze_elements(self):
        rel = "addie/01_analysis.md"
        t = self.text(rel)
        body = fm_split(t)[1] if t else ""
        secs, secs3 = sections_of(body), sections_of(body, 3)
        sm = re.search(r"^Status:\s*([^\n]+)", body, re.M)
        status = sm.group(1).strip() if sm else ""
        base = "done" if re.match(r"approved", status, re.I) else "review"
        note = clip(status, 110)

        def sec(rx, level=2):
            for k, v in (secs if level == 2 else secs3).items():
                if re.search(rx, k, re.I):
                    return k, v
            return None, ""

        def bullet(text, label):
            m = re.search(r"^[-*]\s+\*\*" + label + r"[^*]*\*\*\s*(.+)$", text, re.M | re.I)
            return m.group(1).strip() if m else ""

        def first_table(text):
            tb = parse_tables(text)
            return tb[0] if tb else ([], [])

        out = []
        def add(key, group, label, summary, text, hint, frag, k=None):
            src = f"{rel}#{k}" if k else rel
            out.append(self.element(f"analyze:{key}", group, label, summary, text, base, src, None, hint, note))

        G1, G2, G3 = "Topic and audience", "Learning need", "Outputs for design"
        hk, hv = sec(r"hypothesis register")
        fr = re.search(r"^Framing:\s*(.+)$", hv, re.M)
        add("topic", G1, "Topic and framing", clip(fr.group(1), 230) if fr else "", plain(fr.group(1)) if fr else "",
            "State the topic and the learners in one framing sentence at the top of the Hypothesis Register.", "", hk)
        ak, av = sec(r"target audience")
        who, skill, ind, ng = bullet(av, "Who"), bullet(av, "Existing skills"), bullet(av, "Industry overlay"), bullet(av, "Non-goal")
        add("audience", G1, "Audience", clip(who), plain(who), "Who the learners are, in which role families. Section 'Target Audience & Context', bullet 'Who'.", "", ak)
        add("maturity", G1, "Audience maturity", clip(skill, 230), plain(skill),
            "What learners can already do, what they get wrong, how much training they had. Bullet 'Existing skills and baseline'.", "", ak)
        add("overlay", G1, "Industry overlay", clip(ind), plain(ind), "Sector constraints that colour the examples. Bullet 'Industry overlay'.", "", ak)
        add("nongoals", G1, "Non-goals", clip(ng), plain(ng), "What the course will not teach. Bullet 'Non-goal'.", "", ak)
        pk, pv = sec(r"persona")
        head, rows = first_table(pv)
        names = [re.sub(r"\s*\(.*", "", plain(r[0])) for r in rows if r]
        add("roles", G1, "Role families", f"{len(rows)} role families: " + ", ".join(names) if rows else "", pv if rows else "",
            "One row per role family: core tasks, where AI helps, where it is risky, main need, evidence.", "", pk)
        ck, cv = sec(r"^constraints")
        head, rows = first_table(cv)
        add("constraints", G1, "Constraints", "; ".join(f"{plain(r[0])}: {plain(r[1])}" for r in rows if len(r) > 1) if rows else "", cv if rows else "",
            "Only what is given: delivery, language, tools. Write 'None specified' rather than inventing.", "", ck)
        gk, gv = sec(r"^goals")
        goals = re.findall(r"^\d+\.\s+\*\*([^*]+?):?\*\*", gv, re.M)
        add("goals", G1, "Goals and measures", f"{len(goals)} goals: " + ", ".join(goals) if goals else "", gv if goals else "",
            "The sponsor's goals, each with a proposed measure.", "", gk)
        lk, lv = sec(r"learning problem")
        st = re.search(r"\*\*Statement:\*\*\s*(.+)", lv)
        add("problem", G2, "Learning problem", clip(st.group(1), 230) if st else "", plain(st.group(1)) if st else "",
            "The performance gap in one statement, limited to what training can close.", "", lk)
        head, rows = first_table(lv)
        add("gaps", G2, "Learning gaps", f"{len(rows)} gaps: " + "; ".join(plain(r[0]) for r in rows) if rows else "",
            md_table(head, rows) if rows else "", "A table of gaps: what people do now, what the job needs, how we know.", "", lk)
        for key, rx, label, hintx in (("needs", r"needs", "Needs (HN)", "Falsifiable needs, each 'The audience needs to ...', with evidence and a test."),
                                      ("topics", r"key topics", "Key topics and skills (HT)", "What to learn, why it matters for the needs, what to leave out."),
                                      ("bundling", r"bundling", "Bundling (HB)", "How topics group into sessions and why.")):
            k3, v3 = sec(rx, 3)
            head, rows = first_table(v3)
            from collections import Counter
            c = Counter(strength(r[2]) for r in rows if len(r) > 2)
            mix = ", ".join(f"{c[x]} {x}" for x in ("strong", "indicative", "assumed") if c[x])
            add(key, G2, label, f"{len(rows)} hypotheses: {mix}" if rows else "", md_table(head, rows) if rows else "", hintx, "", hk)
        ok, ov = sec(r"^objectives")
        head, rows = first_table(ov)
        ov1 = re.search(r"\*\*Overall objective:[^*]*\*\*", ov)
        add("objectives", G3, "Objectives", f"{len(rows)} objectives. " + (clip(ov1.group(0), 150) if ov1 else "") if rows else "", ov if rows else "",
            "Observable objectives, each naming the hypotheses it rests on and the evidence it worked.", "", ok)
        dk, dv = sec(r"design handoff|topic clusters|session grouping")
        cl = re.findall(r"^\*\*(C\d[^*]*?)\.?\*\*", dv, re.M)
        add("handoff", G3, "Topic clusters for design", f"{len(cl)} clusters: " + "; ".join(cl) if cl else "", dv if cl else "",
            "Clusters with topics, core content, hands-on type and weight, as the input for Design.", "", dk)
        ek, ev = sec(r"evidence (&|and) sources")
        n_src = len(re.findall(r"\]\(http", ev))
        first = (ev.strip().split("\n\n")[0] if ev.strip() else "")
        add("sources", G3, "Evidence and sources", f"{n_src} linked sources. " + clip(first, 150) if n_src else "", ev if n_src else "",
            "One line per source with date, type and caveat.", "", ek)
        return out

    # --- Design: the blueprint output per session, then the method trail
    def design_elements(self):
        """Design in the order of the skill: research, then the course structure, then each session (frame, method trail, blueprint rows)."""
        GR, GS = "Research", "Course structure (decided before any session content)"
        GF, GT, GB = "Session frame (backward design)", "Method trail, steps 1 to 7", "Blueprint rows (step 8, written from the agreed page list)"
        cov = self.kb().get("coverage") or {}
        dopt = self.text("addie/02_design_options.md") or ""
        dbody = fm_split(dopt)[1] if dopt else ""
        dsecs = sections_of(dbody)
        J = []
        rk, rv = next(((k, v) for k, v in dsecs.items() if re.search(r"design research brief", k, re.I)), (None, ""))
        nf = len(re.findall(r"^\s*(?:[-*]|\d+\.)\s+\*\*", (sections_of(rv, 3).get("Findings and what they mean for structure", "") if rv else ""), re.M))
        J.append(self.element("design:journey:research", GR, "Design research brief",
                              clip(next((ln for ln in rv.splitlines() if ln.strip() and not ln.startswith(("#", "|"))), ""), 200) if rv else "", rv, "review",
                              "addie/02_design_options.md", None, "Needs mapped to core topics, structure evidence and assessment evidence, each with a so-what for structure."))
        if cov:
            sess = cov.get("sessions") or {}
            pcts = [s.get("readiness_pct") for s in sess.values() if s.get("readiness_pct") is not None]
            avg = round(sum(pcts) / len(pcts)) if pcts else 0
            gaps = [g for g in cov.get("gaps", []) or [] if g.get("design_changing") and g.get("status") != "closed"]
            J.append(self.element("design:journey:kb", GR, "Knowledge base readiness", f"{avg}% ready on average; {len(gaps)} open gaps could change the design",
                                  md_table(["Session", "Readiness %"], [[k, v.get("readiness_pct")] for k, v in sess.items()]) +
                                  "\n\nOpen the knowledge base coverage under All content for the topic-by-topic view.", "review" if avg >= 70 else "draft", "kb/coverage.yaml"))
        i = dbody.find("## Course Structure Variants")
        dirn = dbody[i:] if i >= 0 else ""
        chosen = next((ln.lstrip("# ").strip() for ln in dirn.splitlines() if re.search(r"chosen", ln, re.I) and ln.startswith("#")), "")
        J.append(self.element("design:journey:direction", GS, "Course structure variants and the chosen one", clip(chosen, 200), dirn, "review",
                              "addie/02_design_options.md", None, "Three variants (title, goal, topics taught, skills per session), the recommendation and the owner's choice."))
        rows, tot = [], 0
        for ses in self.sessions:
            tp, _ = self.bp_session(ses["id"])
            first = tp[0] if tp else {}
            names = "; ".join(str(r.get("topic_name", "")) for r in tp)
            rows.append([ses["id"], ses["title"], clip(str(first.get("session_goal", "")).strip(), 160), names, ses["budget"]])
            tot += int(float(ses["budget"] or 0))
        J.append(self.element("design:journey:structure", GS, "Session structure: titles, order, goals, budgets",
                              f"{len(rows)} sessions, {tot} min in total. Sessions are fixed here before their content is decided.",
                              md_table(["Session", "Title", "Goal", "Topics taught", "Budget (min)"], rows) if rows else "", "review",
                              "journey.yaml", None, "Session count, titles, order, learning goal and minutes for each session."))
        out = list(J)
        for ses in self.sessions:
            sid = ses["id"]
            topics, prims = self.bp_session(sid)
            first = topics[0] if topics else {}
            sts = [st_from_status(r.get("status")) for r in topics]
            base = "done" if topics and all(x == "done" for x in sts) else ("stale" if "stale" in sts else ("review" if "review" in sts else "draft"))
            trail_states = [self.step_state(sid, n)[0] for n in range(1, 8)]
            rbase = "legacy" if all(x == "todo" for x in trail_states) else base
            note = "blueprint rows approved"
            src = "addie/02_blueprint.xlsx"
            frame, trail, rowsl = [], [], []
            def add(lst, key, label, summary, text, hint, g, b=None):
                lst.append(self.element(f"design:{sid}:{key}", g, label, summary, text, b or base, src, sid, hint, note))
            goal, fmt = str(first.get("session_goal", "")).strip(), str(first.get("session_format", "")).strip()
            add(frame, "goal", "Goal and format", clip(goal, 200), f"**Goal:** {goal}\n\n**Format:** {fmt}\n\n**Budget:** {ses['budget']} min." if goal else "",
                "One sentence on what learners can do afterwards, and the format (content-led or exercise-led).", GF)
            for key, col, label, hint in (("skills", "new_skills", "New skills", "Skills learners gain, as verbs."),
                                          ("outcomes", "learning_outcomes", "Learning outcomes", "Observable evidence for each skill."),
                                          ("assessment", "assessment_plan", "Assessment plan", "How the outcomes are checked in the session.")):
                v = str(first.get(col, "")).strip()
                add(frame, key, label, clip(v, 200), v, hint, GF)
            tt = sum(int(float(r.get("topic_duration_min") or 0)) for r in topics)
            trs = [[r.get("topic_id"), r.get("topic_name"), r.get("topic_duration_min"), r.get("hands_on_type"), r.get("status")] for r in topics]
            add(rowsl, "topics", "Topics and minutes", f"{len(topics)} topics, {tt} of {ses['budget']} min" if topics else "",
                md_table(["Topic", "Name", "Min", "Hands-on type", "Status"], trs) if topics else "", "Topics with minutes that add up to the session budget.", GB, rbase)
            ho = sum(int(float(r.get("primitive_duration_min") or 0)) for r in prims if str(r.get("primitive_mode", "")) == "hands_on")
            n_ho = sum(1 for r in prims if str(r.get("primitive_mode", "")) == "hands_on")
            add(rowsl, "mix", "Hands-on and hands-off mix", f"{ho} of {tt} min hands-on ({round(100 * ho / tt) if tt else 0}%), {n_ho} interactions" if prims else "",
                md_table(["Topic", "Primitive", "Mode", "Min"], [[r.get("topic_id"), r.get("primitive"), r.get("primitive_mode"), r.get("primitive_duration_min")] for r in prims]) if prims else "",
                "One row per page with its mode and minutes; interactions are short consolidation moments.", GB, rbase)
            for n in range(1, 8):
                label = STEPS[n - 1][1]
                st, files = self.step_state(sid, n)
                vref = f"design:{sid}:step{n}"
                if st == "todo":
                    trail.append(self.element(vref, GT, f"{n}. {label}", "", "", session=sid, hint=f"Step {n} of the design method for this session has not been written."))
                    continue
                if n == 6:
                    vs = self.view_sum(f"s6:{sid}")
                    nr = f"addie/02_narrative_{sid.lower()}.md"
                    trail.append(self.element(vref, GT, f"{n}. {label}", "Page list shown to the owner; the go is the status of the narrative file.", vs.get("text", ""),
                                              "done" if self.fm(nr)[0].get("status") == "approved" else "review", nr, sid, "", "narrative approved", h(self.fm(nr)[0].get("status", ""))))
                    continue
                texts = [fm_split(self.text(f) or "")[1] for f in files]
                fmeta = [self.fm(f)[0] for f in files]
                b = {"done": "done", "review": "review", "draft": "draft", "stale": "stale"}.get(st, "draft")
                lead = next((ln for ln in texts[0].splitlines() if ln.strip() and not ln.startswith(("#", "|", "-", "```"))), "")
                summ = (f"{len(self.pages(sid))} pages, {sum(int(float(p['min'])) for p in self.pages(sid))} min. " if n == 5 and self.pages(sid) else "") + \
                       clip(lead, 150) + " (" + ", ".join(str(m.get("status", "draft")).replace("_", " ") for m in fmeta) + ")"
                trail.append(self.element(vref, GT, f"{n}. {label}", summ, "\n\n---\n\n".join(texts)[:60000], b, files[0], sid, "", "file approved",
                                          h("".join(texts))))
            out += frame + trail + rowsl
        return out

    # --- Develop: screens against the page list, by section of the screen format
    def dev_pages(self, sid):
        pages, scr, rows = self.pages(sid), self.screens(sid), []
        for p in pages:
            s_ = scr.get(p["page"])
            d = dict(p, built=bool(s_), page_id=p["page"])
            if s_:
                fm, body = self.fm(s_["rel"])
                d.update(fm=fm, secs=scr_sections(body), rel=s_["rel"], status=st_from_status(fm.get("status")), body_hash=h(body))
                ok = True
                if L:
                    try:
                        ok = fm.get("page_hash") == L.row_hash(p["title"], p["nav"], p["idea"], p["form"], p["min"])
                    except Exception:
                        ok = True
                d["hash_ok"] = ok
            rows.append(d)
        return rows

    def develop_elements(self):
        out = []
        P, A, T = "Plan", "Audience screen", "Trainer screen"
        for ses in self.sessions:
            sid = ses["id"]
            pages = self.dev_pages(sid)
            scr = self.screens(sid)
            if not pages:
                if scr:
                    out.append(self.element(f"develop:{sid}:legacy", P, "Screens from the earlier method", f"{len(scr)} screens written before the page-list method",
                                            md_table(["Screen", "Title", "Status"], [[k, v["title"], v["fm"].get("status", "")] for k, v in scr.items()]),
                                            "legacy", "modules/" + sid + "/screens", sid))
                out.append(self.element(f"develop:{sid}:pagelist", P, "Page list", "", "", session=sid,
                                        hint="One line per page with exact title, nav label, idea, form and minutes, approved by the owner before screens are written."))
                continue
            n = len(pages)
            tot = sum(int(float(p["min"])) for p in pages)
            nr = f"addie/02_narrative_{sid.lower()}.md"
            appr = self.fm(nr)[0].get("status") == "approved"
            def add(key, g, label, summary, text, hint, b, hs=None, source=nr):
                out.append(self.element(f"develop:{sid}:{key}", g, label, summary, text, b, source, sid, hint, "", hs))
            add("pagelist", P, "Page list", f"{n} pages, {tot} of {ses['budget']} min", md_table(["Page", "Exact title", "Form", "Min"], [[p["page_id"], p["title"], p["form"], p["min"]] for p in pages]),
                "", "done" if appr else "review", h("".join(p["page_id"] + p["title"] + p["form"] + p["min"] for p in pages)))
            built = [p for p in pages if p["built"]]
            stale = [p for p in built if not p["hash_ok"]]
            unappr = [p for p in built if p["status"] != "done"]
            b = "draft" if len(built) < n else ("stale" if stale else ("done" if not unappr else "review"))
            add("screens", P, "Screens match the page list", f"{len(built)} of {n} built, {len(stale)} out of date, {len(unappr)} not approved",
                md_table(["Page", "Title", "Built", "Matches page line", "Status"], [[p["page_id"], p["title"], "yes" if p["built"] else "no", "yes" if p.get("hash_ok", True) else "no",
                                                                                  str(p.get("fm", {}).get("status", "")).replace("_", " ")] for p in pages]),
                "", b, h("".join(p.get("body_hash", "x") for p in pages)), "modules/" + sid + "/screens")
            def cover(key, g, label, section_keys, hint, extra=None, every=True):
                have = [p for p in built if any(has_text(p["secs"].get(k)) for k in section_keys)]
                rows = [[p["page_id"], p["title"], "yes" if p in have else "missing"] for p in built]
                summ = f"{len(have)} of {len(built)} screens"
                if extra:
                    summ = extra(have, built, summ)
                add(key, g, label, summ if built else "", md_table(["Page", "Title", "Recorded"], rows) if built else "", hint,
                    "review" if built and (len(have) == len(built) or (not every and have)) else "draft", h("".join(p["body_hash"] for p in have)), "modules/" + sid + "/screens")
            cover("attendee", A, "Attendee text", ["attendee view"], "Word-for-word text the learners read.",
                  lambda have, built, s: s + f" have attendee text ({sum(len((p['secs'].get('attendee view') or '').split()) for p in have)} words)")
            inter = [p for p in built if p["form"] in INTERACTIVE]
            keyed = [p for p in inter if re.search(r"feedback", p["secs"].get("interaction", ""), re.I) and re.search(r"key|correct|answer|expected", p["secs"].get("interaction", ""), re.I)]
            add("interactions", A, "Interactions", f"{len(inter)} interactive pages, {len(keyed)} with answer key and feedback" if built else "",
                md_table(["Page", "Title", "Form", "Key and feedback"], [[p["page_id"], p["title"], p["form"], "yes" if p in keyed else "missing"] for p in inter]) if inter else "No interactive page.",
                "Every interaction names its key and its feedback line.", "review" if built and len(keyed) == len(inter) else "draft", h("".join(p["body_hash"] for p in inter)), "modules/" + sid + "/screens")
            cover("graphics", A, "Graphics", ["graphics"], "Charts, diagrams and tables each page shows.",
                  lambda have, built, s: s + " carry a graphic or table", every=False)
            cover("script", T, "Speaker notes", ["script"], "The script the trainer follows, with timings.")
            cover("kpis", T, "Engagement KPIs", ["engagement kpis"], "What the trainer sees about participation on each page.")
            cover("deepdive", T, "Deep dives", ["deep dive"], "Sources, likely questions and extra depth for the trainer.")
            flagged = [p for p in built if re.search(r"to source|unsourced|to confirm|course wording", p["secs"].get("sources and checks", "") + p["secs"].get("deep dive", ""), re.I)]
            cover("sources", T, "Sources and checks", ["sources and checks"], "Source tags and misconceptions to watch for.",
                  lambda have, built, s: s + f" list sources; {len(flagged)} flag a claim still to source")
        return out

    # --- Implement: what is in the training app
    def implement_elements(self):
        out, base = [], PATHWAYS / self.slug
        G, A = "Release gate", "Published content"
        for ses in self.sessions:
            sid = ses["id"]
            scr = self.screens(sid)
            pub = sorted(p.stem for p in (base / "nodes").glob(f"{sid}-*.html")) if (base / "nodes").exists() else []
            appr = [k for k, v in scr.items() if st_from_status(v["fm"].get("status")) == "done"]
            def add(key, g, label, summary, text, hint, b, hs=None, source=""):
                out.append(self.element(f"implement:{sid}:{key}", g, label, summary, text, b, source, sid, hint, "", hs))
            add("approved", G, "Screens approved for delivery", f"{len(appr)} of {len(scr)} screens approved" if scr else "",
                md_table(["Screen", "Title", "Status"], [[k, v["title"], str(v["fm"].get("status", "")).replace("_", " ")] for k, v in scr.items() if k not in appr]) if len(appr) < len(scr) else "Every screen is approved.",
                "Only approved screens should reach learners.", "done" if scr and len(appr) == len(scr) else "review", h("".join(sorted(appr))), "modules/" + sid + "/screens")
            add("pages", A, "Pages in the training app", f"{len(pub)} of {len(scr)} screens published" if scr else "",
                md_table(["Screen", "Published"], [[k, "yes" if k in pub else "no"] for k in scr]) if scr else "",
                "Run the publisher for this session.", "draft" if len(pub) < len(scr) else "review", h("".join(pub)), "apps/training/content/pathways/" + self.slug)
            prim = sorted(p.stem for p in (base / "primitives").glob(f"{sid}-*.json")) if (base / "primitives").exists() else []
            want = [k for k, v in scr.items() if str(v["fm"].get("interaction_type", "")) in INTERACTIVE]
            add("interactions", A, "Interactions in the training app", f"{len(prim)} of {len(want)} interactive pages published" if want else "",
                md_table(["Screen", "Published"], [[k, "yes" if k in prim else "no"] for k in want]) if want else "", "Each interactive page has its primitive file.",
                "draft" if len(prim) < len(want) else "review", h("".join(prim)), "apps/training/content/pathways/" + self.slug)
            sheet = self.j / "dist" / f"{sid}_runsheet.md"
            add("runsheet", A, "Facilitator run sheet", "Run sheet written" if sheet.exists() else "", sheet.read_text(encoding="utf-8")[:40000] if sheet.exists() else "",
                "A readable run sheet for the trainer in dist/.", "review", None, f"dist/{sid}_runsheet.md")
        man = base / "manifest.json"
        out.append(self.element("implement:journey:manifest", "Pathway", "Manifest and theme", "Pathway manifest and theme written" if man.exists() else "",
                                man.read_text(encoding="utf-8")[:6000] if man.exists() else "", "review", "apps/training/content/pathways/" + self.slug, None,
                                "Written by the publisher."))
        return out

    # --- Evaluate: the evaluation notes and the recalibration signals
    def evaluate_elements(self):
        out, rec = [], self.meta.get("recalibration") or {}
        G0, G1 = "Evaluation notes", "Signals"
        notes = self.text("addie/03_eval_notes.md")
        out.append(self.element("evaluate:journey:notes", G0, "Evaluation notes", "Skills observed, pacing and budget, friction points, next iterations" if notes else "",
                                notes or "", "review", "addie/03_eval_notes.md", None,
                                "Written after a live session: skills and outcomes observed, pacing and budget, friction points, next iterations."))
        out.append(self.element("evaluate:journey:thresholds", G0, "Recalibration thresholds", f"{len(rec)} rules" if rec else "",
                                self.view_sum("thresholds").get("text", "") if rec else "", "review", "journey.yaml", None,
                                "Lines past which a topic is flagged for rework."))
        runs = self.runs_by_session()
        pmin_i, pmin_s = rec.get("pulse_min_importance", 3), rec.get("pulse_min_satisfaction", 3)
        for ses in self.sessions:
            sid = ses["id"]
            latest = {}
            for r in runs.get(sid, []):
                nm = r.get("name") or r.get("topic")
                imp = r.get("importance", r.get("median_importance"))
                sat = r.get("satisfaction", r.get("median_satisfaction"))
                if nm and imp is not None:
                    latest[nm] = (imp, sat, r.get("framing", ""))
            low = [k for k, (i, s_, _) in latest.items() if float(i) < pmin_i or float(s_ or 0) < pmin_s]
            out.append(self.element(f"evaluate:{sid}:panel", G1, "Learner panel read (simulated)",
                                    f"{len(latest)} topics read; {len(low)} below the pulse line ({pmin_i} importance, {pmin_s} satisfaction)" if latest else "",
                                    md_table(["Topic", "Importance", "Satisfaction", "Framing"], [[k, v[0], v[1], v[2]] for k, v in latest.items()]) if latest else "",
                                    "draft", "reviews/panel_runs.jsonl", sid, "Simulated panel runs on the topics of this session."))
            real = [c for c in self.comments if c.get("format") == "eval_flag" and str(c.get("target_id", "")).startswith(sid)]
            for key, label, hint in (("pulse", "Pulse after each topic (real)", "Importance and satisfaction from learners, collected by the app in a live session."),
                                     ("checks", "Check-question results (real)", "Share answering each check correctly, from the app."),
                                     ("timing", "Timing and overruns (real)", "Trainer notes on overruns against the budget."),
                                     ("retake", "Starting-point retake against the baseline", "Closing ratings and statements compared with the starting poll.")):
                out.append(self.element(f"evaluate:{sid}:{key}", G1, label, "", "", session=sid, hint=hint))
        return out


# ---------- the model of one journey ----------

class Model(Elements):
    def __init__(self, j: Path):
        self.j = j
        self.slug = j.name
        self.meta = yaml.safe_load((j / "journey.yaml").read_text(encoding="utf-8")) or {}
        self.sessions = [{"id": str(s["session_id"]), "title": s.get("title", str(s["session_id"])),
                          "budget": s.get("session_budget_min", 0), "retired": s.get("status") == "retired"}
                         for s in self.meta.get("sessions", [])]
        self.sessions = [s for s in self.sessions if not s["retired"]]
        self.comments = S.read_jsonl(j / "reviews" / "comments.jsonl")
        self.open = [c for c in self.comments if (c.get("status") or "open") == "open"]
        self._txt = {}
        self._bp = None
        self._lin = {}
        self._els = {}
        self._vals = None
        self._graph = None

    # --- files
    def text(self, rel: str):
        if rel not in self._txt:
            p = self.j / rel
            self._txt[rel] = p.read_text(encoding="utf-8") if p.is_file() else None
        return self._txt[rel]

    def fm(self, rel: str):
        t = self.text(rel)
        return fm_split(t) if t is not None else ({}, "")

    def blueprint(self):
        if self._bp is None:
            addie = self.j / "addie"
            try:
                _, rows = S.load_rows_from_sheet(addie / "02_blueprint.xlsx", addie / "02_blueprint.csv", "Blueprint")
            except Exception:
                rows = []
            self._bp = rows
        return self._bp

    def bp_session(self, sid):
        topics, prims = [], []
        for r in self.blueprint():
            if str(r.get("session_id", "")).strip() != sid:
                continue
            (prims if str(r.get("row_type", "")).strip() == "primitive" else topics).append(r)
        return topics, prims

    def lineage(self, sid):
        if sid not in self._lin:
            try:
                self._lin[sid] = L.check(self.j, sid) if L else ([], [])
            except Exception as e:
                self._lin[sid] = ([f"Lineage check failed: {e}"], [])
        return self._lin[sid]

    def pages(self, sid):
        narr = self.j / "addie" / f"02_narrative_{sid.lower()}.md"
        if L and narr.exists():
            try:
                return L.parse_pages(narr)
            except Exception:
                return []
        return []

    def screens(self, sid):
        out = {}
        for md in sorted((self.j / "modules" / sid / "screens").glob("*.md")) if (self.j / "modules" / sid / "screens").exists() else []:
            rel = str(md.relative_to(self.j))
            fm, body = self.fm(rel)
            h1 = re.search(r"^# (.+)$", body, re.M)
            out[fm.get("screen_id", md.stem)] = {"fm": fm, "rel": rel, "title": h1.group(1).strip() if h1 else ""}
        return out

    def comments_for(self, levels=None, target=None, only_open=True):
        res = []
        for c in self.comments:
            if only_open and (c.get("status") or "open") != "open":
                continue
            if levels is not None and c.get("level") not in levels:
                continue
            if target is not None and str(c.get("target_id", "")) != target:
                continue
            res.append(c)
        return res

    def flag_comments(self, discuss, key):
        """Late feedback and eval flags need a conversation. Logged decisions stay in the feedback log."""
        for c in self.comments_for(PHASE_LEVELS[key]):
            if c.get("timing") == "late_feedback" or c.get("format") in ("eval_flag", "persona_check"):
                discuss.append({"kind": "comment", "text": c.get("body", ""), "target": c.get("target_id", ""), "level": c.get("level", "")})

    def updated(self):
        stamps = [str(v.get("timestamp", ""))[:10] for v in S.read_jsonl(self.j / "versions.jsonl")]
        for p in list((self.j / "addie").glob("*.md")) + list((self.j / "kb").glob("*.md")):
            fm, _ = fm_split(p.read_text(encoding="utf-8"))
            if fm.get("updated"):
                stamps.append(str(fm["updated"])[:10])
        return max([s for s in stamps if re.match(r"\d{4}-\d\d-\d\d", s)], default="")

    # --- phase: analyze
    def analyze(self):
        rel = "addie/01_analysis.md"
        t = self.text(rel)
        discuss, kids = [], []
        if t is None:
            return self.phase("analyze", [node("a-file", "Analysis file", "todo", meta="not written yet")],
                              [{"kind": "gap", "text": "The analysis file does not exist yet."}])
        fm, body = fm_split(t)
        base = st_from_status(fm.get("status")) if fm.get("status") else "review"
        secs = sections_of(body)
        for label, rx in SECTIONS:
            head = next((h for h in secs if re.search(rx, h, re.I)), None)
            body_ok = head is not None and len(secs[head]) >= 80
            kids.append(node(f"a-{label}", label, base if body_ok else "todo", ref=f"file:{rel}#{head}" if head else None,
                             meta="" if body_ok else "section missing or empty", comment={"level": "analysis", "target": "analysis"}))
            if not body_ok:
                discuss.append({"kind": "gap", "text": f"Analysis section missing or empty: {label}."})
        hyp = next((h for h in secs if re.search(r"hypothesis register", h, re.I)), None)
        n_assumed = sum(1 for ln in (secs.get(hyp, "").splitlines() if hyp else []) if ln.startswith("|") and re.search(r"\bassumed\b", ln, re.I))
        if n_assumed:
            discuss.append({"kind": "gap", "text": f"{n_assumed} hypotheses rest on assumed evidence. They are tested by the starting poll and the pilot."})
        self.flag_comments(discuss, "analyze")
        for x in open_points(t):
            discuss.append({"kind": "open_point", "text": x, "ref": f"file:{rel}"})
        if not fm.get("status"):
            discuss.append({"kind": "approval", "text": "No approval is recorded in the analysis file. Add 'status: approved' to its front matter once the owner has approved it."})
        tree = [node("a-root", "Analysis", "info", ref=f"file:{rel}", children=kids, meta=f"{len(body.split())} words")]
        return self.phase("analyze", tree, discuss)

    # --- phase: design
    def step_state(self, sid, n):
        s = sid.lower()
        cm_rel = f"addie/02_concept_map_{s}.md"
        started = self.text(cm_rel) is not None
        def one(rel):
            fm, _ = self.fm(rel)
            return st_from_status(fm.get("status")), fm
        if n == 1:
            return (one(cm_rel)[0], [cm_rel]) if started else ("todo", [])
        if n == 2:
            b = "kb/course_benchmark.md"
            return (one(b)[0], [b]) if (started and self.text(b) is not None) else ("todo", [])
        if n == 3:
            e = f"kb/evidence_{s}.md"
            return (one(e)[0], [e]) if self.text(e) is not None else ("todo", [])
        if n == 4:
            files = [f for f in (f"addie/02_sequencing_{s}.md", f"addie/02_angle_{s}.md") if self.text(f) is not None]
            if not files:
                return "todo", []
            sts = [one(f)[0] for f in files]
            return (min(sts, key=lambda x: W[x]) if len(files) == 2 else "draft"), files
        if n == 5:
            nr = f"addie/02_narrative_{s}.md"
            return (one(nr)[0], [nr]) if self.text(nr) is not None else ("todo", [])
        if n == 6:
            nr = f"addie/02_narrative_{s}.md"
            if self.text(nr) is None or not self.pages(sid):
                return "todo", []
            fm, _ = self.fm(nr)
            return ("done" if fm.get("status") == "approved" else "review"), [nr]
        if n == 7:
            v = f"addie/02_visuals_{s}.md"
            return (one(v)[0], [v]) if self.text(v) is not None else ("todo", [])
        topics, prims = self.bp_session(sid)
        if not topics:
            return "todo", []
        sts = [st_from_status(r.get("status")) for r in topics]
        st = "done" if all(x == "done" for x in sts) else ("stale" if "stale" in sts else ("review" if "review" in sts else "draft"))
        return ("legacy" if (not started and st != "done") else st), []

    def design(self):
        discuss, sess_nodes = [], []
        for ses in self.sessions:
            sid, s = ses["id"], ses["id"].lower()
            kids = []
            for n, label in STEPS:
                st, files = self.step_state(sid, n)
                ref, sub = None, None
                meta = {"todo": "not started", "legacy": "built before the page-list method"}.get(st, "")
                if n == 8:
                    ref = f"bp:{sid}"
                    topics, prims = self.bp_session(sid)
                    meta = (meta + " · " if meta else "") + f"{len(topics)} topics, {len(prims)} primitive rows" if topics else meta
                elif n == 6:
                    ref = f"sum:s6:{sid}"
                elif len(files) == 1:
                    ref = f"file:{files[0]}"
                elif len(files) > 1:
                    sub = [node(f"d-{sid}-{n}-{i}", Path(f).stem, one_state(self, f), ref=f"file:{f}") for i, f in enumerate(files)]
                if n == 5 and files:
                    pg = self.pages(sid)
                    meta = f"{len(pg)} pages, {sum(int(float(p['min'])) for p in pg)} min" if pg else "no page list yet"
                nd = node(f"d-{sid}-{n}", f"{n}. {label}", st, ref=ref, meta=meta, children=sub,
                          comment={"level": "session", "target": sid})
                if sub is not None:
                    nd["state"], nd["w"] = st, W[st]
                kids.append(nd)
            pct, st = roll(kids)
            sn = node(f"d-{sid}", f"{sid} · {ses['title']}", children=kids, comment={"level": "session", "target": sid})
            sn["session"] = sid
            sess_nodes.append(sn)
            fmn, _ = self.fm(f"addie/02_narrative_{s}.md")
            if self.text(f"addie/02_narrative_{s}.md") is not None and fmn.get("status") != "approved" and self.pages(sid):
                discuss.append({"kind": "approval", "session": sid, "text": f"The page list for {ses['title']} waits for the owner's go.", "ref": f"file:addie/02_narrative_{s}.md"})
            if self.text(f"addie/02_narrative_{s}.md") is None:
                discuss.append({"kind": "gap", "session": sid, "text": f"{ses['title']} has no concept map, narrative or page list yet. Its blueprint rows come from the earlier method."})
            for fpath in (f"addie/02_concept_map_{s}.md", f"addie/02_sequencing_{s}.md", f"addie/02_angle_{s}.md",
                          f"addie/02_narrative_{s}.md", f"addie/02_visuals_{s}.md", f"kb/evidence_{s}.md"):
                t = self.text(fpath)
                for x in (open_points(t) if t else []):
                    discuss.append({"kind": "open_point", "session": sid, "text": x, "ref": f"file:{fpath}"})
            for x in self.lineage(sid)[0]:
                if "addie/02_" in x or "stale" in x.lower() and "screen" not in x.lower():
                    discuss.append({"kind": "lineage", "session": sid, "text": x})
        extra = []
        for rel, label in (("addie/02_design_options.md", "Design options and decisions"), ("addie/02_session_walkthrough.md", "Session walkthrough")):
            if self.text(rel) is not None:
                extra.append(node(f"d-x-{rel}", label, "info", ref=f"file:{rel}"))
        if (self.j / "kb" / "coverage.yaml").exists():
            extra.append(node("d-kbcov", "Knowledge base coverage and gaps", "info", ref="kbcov"))
        kbn = [node(f"d-kb-{p.name}", p.stem.replace("_", " "), "info", ref=f"file:kb/{p.name}") for p in sorted((self.j / "kb").glob("*.md"))]
        if kbn:
            extra.append(node("d-kbnotes", f"Knowledge base notes ({len(kbn)})", "info", children=kbn))
            extra[-1].pop("w", None)
            extra[-1].pop("pct", None)
            extra[-1]["state"] = "info"
        self.flag_comments(discuss, "design")
        cov = self.kb().get("coverage") or {}
        for g in cov.get("gaps", []) or []:
            if g.get("design_changing") and g.get("status") != "closed":
                discuss.append({"kind": "gap", "text": f"Knowledge gap that could change the design: {g.get('gap', '')}", "ref": "kbcov"})
        return self.phase("design", sess_nodes + extra, discuss)

    # --- phase: develop
    def develop(self):
        discuss, sess_nodes = [], []
        for ses in self.sessions:
            sid = ses["id"]
            pages, scr = self.pages(sid), self.screens(sid)
            tmap = {r.get("topic_id"): r.get("topic_name") for r in self.bp_session(sid)[0]}
            groups, order = {}, []
            if pages:
                for p in pages:
                    tid = ".".join(p["page"].split("-")[:2]) if p["page"].count("-") >= 2 else sid
                    if tid not in groups:
                        groups[tid] = []
                        order.append(tid)
                    s_ = scr.get(p["page"])
                    chips = [p["form"], f"{p['min']} min"]
                    if not s_:
                        st, ref, meta = "todo", f"sum:page:{sid}:{p['page']}", "screen not built"
                    else:
                        fm = s_["fm"]
                        st = st_from_status(fm.get("status"))
                        ok = True
                        if L:
                            try:
                                ok = fm.get("page_hash") == L.row_hash(p["title"], p["nav"], p["idea"], p["form"], p["min"])
                            except Exception:
                                ok = True
                        if not ok:
                            st = "stale"
                        ref, meta = f"file:{s_['rel']}", ("page line changed after this screen was written" if not ok else "")
                    groups[tid].append(node(f"v-{p['page']}", p["title"], st, ref=ref, meta=meta, chips=chips,
                                            comment={"level": "screen", "target": p["page"]}))
                for sidx, s_ in scr.items():
                    if sidx not in {p["page"] for p in pages}:
                        tid = ".".join(sidx.split("-")[:2])
                        groups.setdefault(tid, [])
                        if tid not in order:
                            order.append(tid)
                        groups[tid].append(node(f"v-{sidx}", s_["title"] or sidx, "stale", ref=f"file:{s_['rel']}", meta="not on the page list",
                                                comment={"level": "screen", "target": sidx}))
            else:
                for sidx, s_ in scr.items():
                    tid = str(s_["fm"].get("topic_id", "")).replace("-", ".") or sid
                    groups.setdefault(tid, [])
                    if tid not in order:
                        order.append(tid)
                    fm = s_["fm"]
                    groups[tid].append(node(f"v-{sidx}", s_["title"] or sidx, "legacy", ref=f"file:{s_['rel']}",
                                            chips=[str(fm.get("interaction_type", "")), f"{fm.get('screen_duration_min', '')} min"],
                                            comment={"level": "screen", "target": sidx}))
            tnodes = [node(f"v-{sid}-{tid}", tmap.get(tid) or tid, children=groups[tid], comment={"level": "topic", "target": tid}) for tid in sorted(order)]
            sn = node(f"v-{sid}", f"{sid} · {ses['title']}", children=tnodes, comment={"level": "session", "target": sid})
            sn["session"] = sid
            minutes = sum(int(float(p["min"])) for p in pages) if pages else 0
            if pages:
                sn["meta"] = f"{len(pages)} pages · {minutes} of {ses['budget']} min"
                n_wait = sum(1 for g in groups.values() for x in g if x["state"] in ("review", "draft"))
                if n_wait:
                    discuss.append({"kind": "approval", "session": sid, "text": f"{ses['title']}: {n_wait} screens wait for the owner's review.", "ref": f"sum:session:develop:{sid}"})
                if minutes != ses["budget"]:
                    discuss.append({"kind": "gap", "session": sid, "text": f"{ses['title']}: pages add up to {minutes} min, budget is {ses['budget']} min."})
            elif scr:
                sn["meta"] = f"{len(scr)} screens built before the page-list method"
                discuss.append({"kind": "gap", "session": sid, "text": f"{ses['title']}: {len(scr)} screens come from the earlier method. They are rebuilt once its page list is approved."})
            else:
                sn["meta"] = "no screens yet"
            for x in self.lineage(sid)[0]:
                discuss.append({"kind": "lineage", "session": sid, "text": x})
            sess_nodes.append(sn)
        self.flag_comments(discuss, "develop")
        return self.phase("develop", sess_nodes, discuss)

    # --- phase: implement
    def implement(self):
        base = PATHWAYS / self.slug
        discuss, sess_nodes = [], []
        for ses in self.sessions:
            sid = ses["id"]
            scr = self.screens(sid)
            nodes_dir = base / "nodes"
            pub = sorted(p for p in nodes_dir.glob(f"{sid}-*.html")) if nodes_dir.exists() else []
            kids = []
            for p in pub:
                s_ = scr.get(p.stem)
                approved = s_ and st_from_status(s_["fm"].get("status")) == "done"
                kids.append(node(f"i-{p.stem}", (s_ or {}).get("title") or p.stem, "done" if approved else "review",
                                 ref=f"app:nodes/{p.name}", meta="" if approved else "published, screen not approved",
                                 chips=["published"]))
            if scr and len(pub) < len(scr):
                missing = len(scr) - len(pub)
                kids.append(node(f"i-{sid}-missing", f"{missing} screens not published yet", "todo", meta="run the publisher for this session"))
            sn = node(f"i-{sid}", f"{sid} · {ses['title']}", children=kids if kids else [node(f"i-{sid}-none", "Nothing published", "todo")])
            sn["session"] = sid
            sn["meta"] = f"{len(pub)} of {len(scr)} screens published"
            sess_nodes.append(sn)
            unapproved = [k for k in kids if k["state"] == "review"]
            if unapproved:
                discuss.append({"kind": "approval", "session": sid, "text": f"{ses['title']}: {len(unapproved)} published screens are not approved yet.", "ref": f"sum:session:implement:{sid}"})
            if scr and not pub:
                discuss.append({"kind": "gap", "session": sid, "text": f"{ses['title']} is not published in the training app."})
        extra = []
        for rel, label in (("manifest.json", "Pathway manifest"), ("theme.json", "Theme")):
            if (base / rel).exists():
                extra.append(node(f"i-x-{rel}", label, "info", ref=f"app:{rel}"))
        for sub, label in (("graphics", "Graphics"), ("primitives", "Interactions")):
            d = base / sub
            if d.exists():
                files = sorted(d.glob("*.json"))
                kids = [node(f"i-{sub}-{f.stem}", f.stem, "info", ref=f"app:{sub}/{f.name}") for f in files]
                x = node(f"i-{sub}", f"{label} ({len(files)})", "info", children=kids)
                for k in ("w", "pct"):
                    x.pop(k, None)
                x["state"] = "info"
                extra.append(x)
        self.flag_comments(discuss, "implement")
        return self.phase("implement", sess_nodes + extra, discuss)

    # --- phase: evaluate
    def runs_by_session(self):
        runs = S.read_jsonl(self.j / "reviews" / "panel_runs.jsonl")
        out = {s["id"]: [] for s in self.sessions}
        for r in runs:
            blob = " ".join(str(r.get(k, "")) for k in ("session", "topic", "part"))
            m = re.search(r"\bS(\d+)\b", blob)
            sid = f"S{m.group(1)}" if m else None
            if not sid:
                for s in self.sessions:
                    if s["title"].lower() in blob.lower():
                        sid = s["id"]
                        break
            if sid in out:
                out[sid].append(r)
        return out

    def evaluate(self):
        runs = self.runs_by_session()
        real = [c for c in self.comments if c.get("level") == "evaluate" or c.get("format") == "eval_flag"]
        discuss, sess_nodes = [], []
        for ses in self.sessions:
            sid = ses["id"]
            rr = runs.get(sid, [])
            has_real = any(str(c.get("target_id", "")).startswith(sid) for c in real)
            st = "done" if has_real else ("draft" if rr else "todo")
            leaf = [node(f"e-{sid}-panel", "Learner panel runs (simulated)", "draft" if rr else "todo", ref=f"panel:{sid}" if rr else None,
                         meta=f"{len(rr)} entries" if rr else "no run yet"),
                    node(f"e-{sid}-real", "Real session evidence", "done" if has_real else "todo", meta="" if has_real else "no pilot or live session recorded")]
            sn = node(f"e-{sid}", f"{sid} · {ses['title']}", children=leaf)
            sn["session"] = sid
            sn["pct"] = 100 if has_real else (25 if rr else 0)
            sn["w"] = sn["pct"] / 100
            sn["state"] = st
            sess_nodes.append(sn)
        if not real:
            discuss.append({"kind": "gap", "text": "No pilot or live session has been run. Every score so far is simulated, so each one is a hypothesis."})
        rec = self.meta.get("recalibration")
        extra = []
        if rec:
            extra.append(node("e-thr", "Recalibration thresholds", "info", ref="sum:thresholds"))
        self.flag_comments(discuss, "evaluate")
        return self.phase("evaluate", sess_nodes + extra, discuss)

    # --- common
    def phase(self, key, tree, discuss):
        g = self.graph()
        els = [e for e in g.values() if e["id"].split(":")[0] == key]
        ok = ("validated", "approved")
        for e in els:
            self._els[e["id"]] = e
            nd = [n for n in self.needs_of(e["id"]) if n in g]
            e["needs"], e["blocked"] = nd, None
            if e["valid"] not in ok:
                for n in nd:
                    if g[n]["valid"] not in ok:
                        e["blocked"] = {"id": n, "label": g[n]["label"], "phase": n.split(":")[0], "session": g[n].get("session")}
                        break
        pub = [{k: v for k, v in e.items() if k != "text"} for e in els]
        pct = round(100 * sum(W[e["state"]] for e in els) / len(els)) if els else 0
        bys, counts = {}, {}
        for e in els:
            counts[e["valid"]] = counts.get(e["valid"], 0) + 1
            if e.get("blocked"):
                counts["waiting"] = counts.get("waiting", 0) + 1
            if e.get("session"):
                bys.setdefault(e["session"], []).append(W[e["state"]])
        sess = {k: round(100 * sum(v) / len(v)) for k, v in bys.items()}
        name, letter = next((p[1], p[2]) for p in PHASES if p[0] == key)
        stale = counts.get("changed", 0) + counts.get("out_of_date", 0)
        state = "todo" if pct == 0 else ("done" if pct >= 99 else "progress")
        return {"key": key, "name": name, "letter": letter, "pct": pct, "state": state, "stale": stale,
                "blurb": PHASE_BLURB[key], "discuss": discuss, "tree": tree, "elements": pub, "session_pct": sess, "counts": counts}

    def build(self, key):
        return {"analyze": self.analyze, "design": self.design, "develop": self.develop,
                "implement": self.implement, "evaluate": self.evaluate}[key]()

    def kb(self) -> dict:
        kb = self.j / "kb"
        out = {"coverage": None, "notes": sorted(p.name for p in kb.glob("*.md")) if kb.exists() else []}
        f = kb / "coverage.yaml"
        if f.exists():
            try:
                cov = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
                for sid, s in (cov.get("sessions") or {}).items():
                    vals = [SCORE[r.get(d, "missing")] for r in s.get("readiness", []) for d in KNOW_DIMS if r.get(d) in SCORE]
                    s["readiness_pct"] = round(100 * sum(vals) / len(vals)) if vals else None
                out["coverage"] = cov
            except Exception as e:
                out["error"] = str(e)
        return out

    def summary(self):
        phases = [self.build(k) for k, _, _ in PHASES]
        # per session percentage per phase (for the overview matrix)
        matrix = {}
        for ph in phases[1:]:
            for sid, pc in ph["session_pct"].items():
                matrix.setdefault(sid, {})[ph["key"]] = {"pct": pc, "state": "todo" if pc == 0 else ("done" if pc >= 99 else "progress")}
        return {
            "slug": self.slug, "title": self.meta.get("title", self.slug), "audience": self.meta.get("audience", ""),
            "overlay": self.meta.get("industry_overlay", ""), "updated": self.updated(),
            "sessions": [{"id": s["id"], "title": s["title"], "budget": s["budget"]} for s in self.sessions],
            "overall": round(sum(p["pct"] for p in phases) / len(phases)),
            "open_comments": len(self.open), "stale": sum(p["stale"] for p in phases),
            "phases": [{"key": p["key"], "name": p["name"], "letter": p["letter"], "pct": p["pct"], "state": p["state"],
                        "stale": p["stale"], "discuss": len(p["discuss"]), "total": len(p["elements"]),
                        "validated": p["counts"].get("validated", 0) + p["counts"].get("approved", 0),
                        "to_validate": p["counts"].get("to_validate", 0) + p["counts"].get("changed", 0),
                        "missing": p["counts"].get("missing", 0)} for p in phases],
            "matrix": matrix,
            "journey_comments": [{"id": c.get("id"), "body": c.get("body", ""), "target": c.get("target_id", "")}
                                 for c in self.comments_for({"journey"})],
        }

    # --- content for the viewer
    def view(self, ref: str) -> dict:
        kind, _, rest = ref.partition(":")
        if kind == "file":
            return self.view_file(rest)
        if kind == "app":
            return self.view_app(rest)
        if kind == "bp":
            return self.view_bp(rest)
        if kind == "panel":
            return self.view_panel(rest)
        if kind == "elem":
            return self.view_elem(rest)
        if kind == "kbcov":
            return {"title": "Knowledge base coverage and gaps", "kind": "kbcov"}
        if kind == "sum":
            return self.view_sum(rest)
        return {"error": "unknown reference"}

    def view_elem(self, vref: str) -> dict:
        if vref not in self._els:
            key = vref.split(":")[0]
            if key in {p[0] for p in PHASES}:
                self.build(key)
        e = self._els.get(vref)
        if not e:
            return {"error": "unknown element"}
        return {"title": e["label"], "kind": "element", "text": e.get("text", ""), "element": {k: v for k, v in e.items() if k != "text"}}

    def view_file(self, rest: str) -> dict:
        path, _, anchor = rest.partition("#")
        top = path.split("/")[0]
        p = (self.j / path).resolve()
        try:
            p.relative_to(self.j.resolve())
        except ValueError:
            return {"error": "outside the journey folder"}
        if (top not in ALLOWED_DIRS and path != "journey.yaml") or p.suffix not in ALLOWED_EXT or not p.is_file():
            return {"error": "not available"}
        text = p.read_text(encoding="utf-8")
        title = Path(path).stem.replace("_", " ")
        if p.suffix == ".md":
            fm, body = fm_split(text)
            if anchor:
                body = section_text(body, anchor)
                title = anchor
            else:
                h1 = re.search(r"^# (.+)$", body, re.M)
                if h1:
                    title = h1.group(1).strip()
            return {"title": title, "kind": "md", "text": body, "meta": fm, "path": path}
        return {"title": title, "kind": "md", "text": "```\n" + text[:60000] + "\n```", "path": path}

    def view_app(self, rest: str) -> dict:
        base = (PATHWAYS / self.slug).resolve()
        p = (base / rest).resolve()
        try:
            p.relative_to(base)
        except ValueError:
            return {"error": "outside the pathway folder"}
        if not p.is_file() or p.suffix not in (".html", ".json"):
            return {"error": "not available"}
        text = p.read_text(encoding="utf-8")
        if p.suffix == ".html":
            return {"title": p.stem, "kind": "html", "text": text, "path": f"published: {rest}"}
        try:
            text = json.dumps(json.loads(text), indent=2, ensure_ascii=False)
        except Exception:
            pass
        return {"title": p.stem, "kind": "md", "text": "```\n" + text[:60000] + "\n```", "path": f"published: {rest}"}

    def view_bp(self, sid: str) -> dict:
        topics, prims = self.bp_session(sid)
        if not topics:
            return {"title": f"Blueprint rows {sid}", "kind": "md", "text": "No blueprint rows for this session."}
        ses = next((s for s in self.sessions if s["id"] == sid), {"title": sid, "budget": ""})
        md = [f"# Blueprint rows: {ses['title']}", "", f"Session budget {ses['budget']} min.", "",
              "| Topic | Name | Min | Status | Core content |", "|---|---|---|---|---|"]
        for r in topics:
            md.append(f"| {md_cell(r.get('topic_id'))} | {md_cell(r.get('topic_name'))} | {md_cell(r.get('topic_duration_min'))} | {md_cell(r.get('status'))} | {md_cell(r.get('core_content'))} |")
        if prims:
            md += ["", "## Primitive rows (one per page)", "", "| Topic | Primitive | Mode | Min | Purpose |", "|---|---|---|---|---|"]
            for r in prims:
                md.append(f"| {md_cell(r.get('topic_id'))} | {md_cell(r.get('primitive'))} | {md_cell(r.get('primitive_mode'))} | {md_cell(r.get('primitive_duration_min'))} | {md_cell(r.get('primitive_purpose'))} |")
        return {"title": f"Blueprint rows {sid}", "kind": "md", "text": "\n".join(md)}

    def view_panel(self, sid: str) -> dict:
        rr = self.runs_by_session().get(sid, [])
        by = {}
        for r in rr:
            by.setdefault(str(r.get("run") or r.get("stage") or r.get("part") or r.get("draft") or "run"), []).append(r)
        md = [f"# Learner panel runs: {sid}", "", "All simulated. They are hypotheses to test with the starting poll and the pilot.", ""]
        for label, items in by.items():
            md += [f"## {label}", ""]
            flat = [r for r in items if "importance" in r or "median_importance" in r]
            if flat:
                md += ["| Topic | Importance | Satisfaction | Framing | Differs most | Remark or fix |", "|---|---|---|---|---|---|"]
                for r in flat:
                    md.append(f"| {md_cell(r.get('name') or r.get('topic'))} | {md_cell(r.get('importance', r.get('median_importance')))} | "
                              f"{md_cell(r.get('satisfaction', r.get('median_satisfaction')))} | {md_cell(r.get('framing'))} | {md_cell(r.get('differs_most'))} | {md_cell(r.get('remark') or r.get('fix'))} |")
                md.append("")
            for r in items:
                if r in flat:
                    continue
                tl = r.get("topics")
                if isinstance(tl, list):
                    md += ["| Topic | Median | Note |", "|---|---|---|"]
                    for t in tl:
                        md.append(f"| {md_cell(t.get('topic'))} | {md_cell(t.get('median'))} | {md_cell(t.get('note') or t.get('fix') or t.get('lost'))} |")
                    md.append("")
                rest = {k: v for k, v in r.items() if k not in ("topics",)}
                md += ["```", json.dumps(rest, indent=1, ensure_ascii=False)[:1500], "```", ""]
        return {"title": f"Learner panel {sid}", "kind": "md", "text": "\n".join(md)}

    def view_sum(self, rest: str) -> dict:
        parts = rest.split(":")
        if parts[0] == "thresholds":
            rec = self.meta.get("recalibration") or {}
            names = {"pulse_min_importance": "Pulse check: lowest acceptable importance (1 to 5)",
                     "pulse_min_satisfaction": "Pulse check: lowest acceptable satisfaction (1 to 5)",
                     "item_min_correct_pct": "Check question: lowest share answering correctly (%)",
                     "overrun_max_pct": "Timing: most a topic may overrun (%)",
                     "belief_still_held_max_pct": "Belief poll: most who may still hold the old belief after the topic (%)",
                     "panel_gap_max_points": "Panel: widest allowed gap between roles (points)"}
            md = ["# Recalibration thresholds", "", "A topic is flagged for rework when its live results fall past one of these lines.", "", "| Rule | Threshold |", "|---|---|"]
            md += [f"| {names.get(k, k)} | {v} |" for k, v in rec.items()]
            return {"title": "Recalibration thresholds", "kind": "md", "text": "\n".join(md)}
        if parts[0] == "s6":
            sid = parts[1]
            nr = f"addie/02_narrative_{sid.lower()}.md"
            fm, body = self.fm(nr)
            pages = self.pages(sid)
            md = [f"# Owner's opinion on the page list: {sid}", ""]
            if not pages:
                md.append("No page list exists yet, so there is nothing to give an opinion on.")
            else:
                md += [f"The page list has {len(pages)} pages and {sum(int(float(p['min'])) for p in pages)} minutes. Status of the narrative file: **{fm.get('status', 'draft')}**.", "",
                       "The owner approves the page list before any screen text is written. Approval is recorded by setting `status: approved` in the narrative file.", ""]
                pts = open_points(body)
                if pts:
                    md += ["## Open points for the owner", ""] + [f"{i + 1}. {x}" for i, x in enumerate(pts)] + [""]
                cs = self.comments_for({"design_option", "session", "topic", "design"})
                cs = [c for c in cs if sid in str(c.get("target_id", ""))]
                if cs:
                    md += ["## Open comments", ""] + [f"- ({c.get('level')}, {c.get('target_id')}) {c.get('body', '')[:300]}" for c in cs]
            return {"title": "Owner's opinion on the page list", "kind": "md", "text": "\n".join(md)}
        if parts[0] == "page":
            sid, pid = parts[1], parts[2]
            p = next((x for x in self.pages(sid) if x["page"] == pid), None)
            md = [f"# {p['title'] if p else pid}", "", "No screen file exists for this page yet.", ""]
            if p:
                md += ["| Field | Value |", "|---|---|"] + [f"| {k} | {md_cell(v)} |" for k, v in p.items()]
            return {"title": "Page not built", "kind": "md", "text": "\n".join(md)}
        if parts[0] == "session":
            phase, sid = parts[1], parts[2]
            ph = self.build(phase)
            n = next((x for x in ph["tree"] if x.get("session") == sid), None)
            md = [f"# {n['label'] if n else sid}", "", f"Completion {n.get('pct', 0)}% in this phase." if n else ""]
            for k in (n or {}).get("children", []):
                for kk in ([k] + k.get("children", [])):
                    if kk.get("state") in ("review", "draft", "stale", "todo") and not kk.get("children"):
                        md.append(f"- {kk['label']}: {kk['state']}")
            return {"title": "Session summary", "kind": "md", "text": "\n".join(md)}
        return {"error": "unknown summary"}


def one_state(m: Model, rel: str) -> str:
    fm, _ = m.fm(rel)
    return st_from_status(fm.get("status"))


def walk(nodes):
    for n in nodes:
        yield n
        yield from walk(n.get("children", []))


# ---------- http ----------

def list_projects():
    return sorted(p.parent for p in JOURNEYS.glob("*/journey.yaml"))


def make_handler(default: str, port: int):
    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def _send(self, code, body, ctype="application/json"):
            data = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode()
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(data)

        def _host_ok(self):
            return self.headers.get("Host", "") in (f"127.0.0.1:{port}", f"localhost:{port}")

        def _model(self, slug):
            if not re.fullmatch(r"[A-Za-z0-9_.-]+", slug or "") or not (JOURNEYS / slug / "journey.yaml").exists():
                return None
            return Model(JOURNEYS / slug)

        def do_GET(self):
            if not self._host_ok():
                return self._send(403, {"error": "bad host"})
            u = urlparse(self.path)
            q = {k: v[0] for k, v in parse_qs(u.query).items()}
            path = u.path
            if path in ("/", "/index.html"):
                return self._send(200, (HERE / "index.html").read_bytes(), "text/html; charset=utf-8")
            if path == "/api/projects":
                out = []
                for j in list_projects():
                    try:
                        out.append(Model(j).summary())
                    except Exception as e:
                        out.append({"slug": j.name, "title": j.name, "error": str(e), "phases": [], "sessions": [], "overall": 0})
                return self._send(200, {"default": default, "projects": out})
            m = re.fullmatch(r"/api/p/([^/]+)(?:/(phase|view|kb|comments)(?:/([a-z]+))?)?", path)
            if not m:
                return self._send(404, {"error": "not found"})
            model = self._model(unquote(m.group(1)))
            if not model:
                return self._send(404, {"error": "unknown project"})
            what, arg = m.group(2), m.group(3)
            if what is None:
                return self._send(200, model.summary())
            if what == "phase":
                if arg not in {p[0] for p in PHASES}:
                    return self._send(404, {"error": "unknown phase"})
                ph = model.build(arg)
                ph["comments"] = [{"id": c.get("id"), "level": c.get("level"), "target": c.get("target_id"), "body": c.get("body", ""),
                                   "late": c.get("timing") == "late_feedback", "format": c.get("format")}
                                  for c in model.comments_for(PHASE_LEVELS[arg] | {"journey"})]
                return self._send(200, ph)
            if what == "view":
                r = model.view(q.get("ref", ""))
                return self._send(404 if r.get("error") else 200, r)
            if what == "kb":
                return self._send(200, model.kb())
            return self._send(404, {"error": "not found"})

        def do_POST(self):
            if not self._host_ok():
                return self._send(403, {"error": "bad host"})
            n = int(self.headers.get("Content-Length", 0))
            if n > 100_000:
                return self._send(413, {"error": "too large"})
            try:
                body = json.loads(self.rfile.read(n) or b"{}")
            except ValueError:
                return self._send(400, {"error": "bad json"})
            model = self._model(str(body.get("slug", "")))
            if not model:
                return self._send(404, {"error": "unknown project"})
            j = model.j
            if self.path == "/api/comment":
                level, fmt = body.get("level", ""), body.get("format", "quick_note")
                tid, text = str(body.get("target_id", "")).strip(), str(body.get("body", "")).strip()
                if level not in LEVELS or fmt not in FORMATS or not tid or not text:
                    return self._send(400, {"error": "invalid comment"})
                c = S.add_comment(j, level=level, target_id=tid, body=text, fmt=fmt, author=str(body.get("author", "reviewer"))[:60],
                                  target_rev=str(body.get("target_rev", ""))[:20], late_feedback=bool(body.get("late")))
                return self._send(200, c)
            if self.path == "/api/validate":
                vref, hs = str(body.get("vref", "")), str(body.get("hash", ""))
                key = vref.split(":")[0]
                if key not in {p[0] for p in PHASES}:
                    return self._send(400, {"error": "unknown element"})
                model.build(key)
                e = model._els.get(vref)
                if not e or e["valid"] in ("missing", "draft", "legacy", "earlier_method", "out_of_date"):
                    return self._send(400, {"error": "this element cannot be validated yet"})
                if e.get("blocked"):
                    return self._send(400, {"error": "Waiting on \u201c" + e["blocked"]["label"] + "\u201d. Validate that first."})
                if e["hash"] != hs:
                    return self._send(409, {"error": "the content changed since it was shown; reload and read it again"})
                import datetime
                rec = {"ts": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), "vref": vref, "label": e["label"],
                       "hash": hs, "by": str(body.get("by", "owner"))[:60] or "owner", "note": str(body.get("note", ""))[:300]}
                f = j / "reviews" / "validations.jsonl"
                f.parent.mkdir(exist_ok=True)
                with f.open("a", encoding="utf-8") as fh:
                    fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
                return self._send(200, rec)
            if self.path == "/api/cascade":
                src = body.get("from", "")
                if src not in CASCADES:
                    return self._send(400, {"error": "invalid source"})
                return self._send(200, S.cascade_from(j, src, [str(t) for t in body.get("targets", [])]))
            self._send(404, {"error": "not found"})
    return H


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--journey", default=None, help="project opened first (default: the one holding this tracker, else the first)")
    ap.add_argument("--journeys", default=None, help="folder holding the projects (default: <repo>/journeys)")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--no-open", action="store_true")
    a = ap.parse_args()
    global JOURNEYS
    if a.journeys:
        JOURNEYS = Path(a.journeys).resolve()
    projects = list_projects()
    if not projects:
        sys.exit(f"error: no journey.yaml found under {JOURNEYS}")
    default = Path(a.journey).resolve().name if a.journey else (HERE.parent.name if (HERE.parent / "journey.yaml").exists() else projects[0].name)
    srv = ThreadingHTTPServer(("127.0.0.1", a.port), make_handler(default, a.port))
    url = f"http://127.0.0.1:{a.port}/"
    print(f"ADDIE tracker for {len(projects)} project(s): {url}  (Ctrl+C to stop)")
    if not a.no_open:
        webbrowser.open(url)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
