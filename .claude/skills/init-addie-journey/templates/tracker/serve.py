#!/usr/bin/env python3
"""ADDIE tracker server (stdlib plus the repo's own scripts). Binds to 127.0.0.1 only.

Shows every journey under journeys/ : an overview of all projects, then one page per project with
the five ADDIE phases (Analyze, Design, Develop, Implement, Evaluate), then a deep dive per phase
down to the content itself. Reads the files; writes only comments and cascades through
scripts/sync_addie.py.

Usage: python3 journeys/<slug>/tracker/serve.py [--journey <dir>] [--journeys <folder>] [--port 8765]
"""
import argparse, json, re, sys, webbrowser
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
    "analyze": "Who the learners are, what they need, and which hypotheses the course rests on. Counted by the nine sections of the analysis file.",
    "design": "Eight steps per session: concept map, benchmark, evidence, sequencing and angle, narrative with page list, the owner's opinion on the page list, visuals, blueprint rows.",
    "develop": "One screen file per page of the approved page list: word for word attendee text, speaker notes, interaction and graphic.",
    "implement": "The screens as published content in the training app, ready to run in a live session.",
    "evaluate": "Learner panel runs (simulated) and real session evidence. Real evidence counts fully; simulated runs count a quarter.",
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


# ---------- the model of one journey ----------

class Model:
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
        counted = [n for n in tree if n.get("w") is not None]
        pct = round(100 * sum(n["w"] for n in counted) / len(counted)) if counted else 0
        stale = sum(1 for n in walk(tree) if n.get("state") == "stale" and not n.get("children"))
        name, letter = next((p[1], p[2]) for p in PHASES if p[0] == key)
        state = "todo" if pct == 0 else ("done" if pct >= 99 and not stale else "progress")
        return {"key": key, "name": name, "letter": letter, "pct": pct, "state": state, "stale": stale,
                "blurb": PHASE_BLURB[key], "discuss": discuss, "tree": tree}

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
            for n in ph["tree"]:
                if n.get("session"):
                    matrix.setdefault(n["session"], {})[ph["key"]] = {"pct": n.get("pct", 0), "state": n.get("state", "todo")}
        return {
            "slug": self.slug, "title": self.meta.get("title", self.slug), "audience": self.meta.get("audience", ""),
            "overlay": self.meta.get("industry_overlay", ""), "updated": self.updated(),
            "sessions": [{"id": s["id"], "title": s["title"], "budget": s["budget"]} for s in self.sessions],
            "overall": round(sum(p["pct"] for p in phases) / len(phases)),
            "open_comments": len(self.open), "stale": sum(p["stale"] for p in phases),
            "phases": [{"key": p["key"], "name": p["name"], "letter": p["letter"], "pct": p["pct"], "state": p["state"],
                        "stale": p["stale"], "discuss": len(p["discuss"])} for p in phases],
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
        if kind == "kbcov":
            return {"title": "Knowledge base coverage and gaps", "kind": "kbcov"}
        if kind == "sum":
            return self.view_sum(rest)
        return {"error": "unknown reference"}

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
