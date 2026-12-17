#!/usr/bin/env python3
"""Publish a developed ADDIE journey to the training app's content package.

Usage:
  python3 scripts/publish_journey.py --journey ./journeys/<slug> [--session S1 ...] [--include-unapproved]

Reads  journeys/<slug>/ (journey.yaml, 02_blueprint.xlsx, modules/<S>/screens/*.md).
Writes apps/training/content/pathways/<slug>/:
  manifest.json                 sessions, topics, node list (the navigation panel is built from this)
  nodes/<id>.html               attendee view (prose HTML, no scripts)
  primitives/<id>.json          the public part of the interaction: prompt, items, options (no keys, no feedback)
  graphics/<id>.json            interactive graphic specs (rendered by the app, never SVG)
Writes apps/training/content-private/<slug>/ (git-ignored, never deployed with the learner bundle):
  <id>.trainer.html             trainer notes and facilitation cue
  <id>.key.json                 answer keys, per-item feedback and model answers (released to a learner after answering)
  <id>.trainer.json             what the interaction senses and what the trainer does with it (trainer only)
  --emit-sql FILE writes the same private content as SQL for the content_private table.
Contract: docs/prd/training-app.md sections 5 and 12, packages/content-schema.
Never edits the journey. Fails loudly, naming the screen and field.
"""
import argparse, json, re, shutil, sys
from pathlib import Path
import yaml, markdown, openpyxl

SECTIONS = ("Attendee View", "Displayed Elements", "Trainer Notes", "Facilitation Cue")
INTERACTIVE = {"diagnostic_poll", "decision_scenario", "spot_the_flaw", "compare_and_rank", "before_after_rewrite",
               "tradeoff_slider_or_toggles", "copy_prompt_sandbox", "live_prompt_chat", "commitment_card"}
DEEP_DIVE = {"story_beat", "anatomy_breakdown", "mental_model_explainer", "failure_mode_case",
             "side_by_side_contrast", "guided_walkthrough", "faq_or_objection_drill", "debrief_and_synthesis"}
PUBLISHABLE = {"approved", "in_review"}
UNSAFE = re.compile(r"<\s*(script|iframe|object|embed|svg)\b|\son\w+\s*=|javascript:", re.I)


class PublishError(Exception):
    pass


def load_yaml(text: str, where: str):
    """Strict YAML first; then quote plain values that hold ': ' or ' #' (authors write prose, not YAML)."""
    try:
        return yaml.safe_load(text)
    except yaml.YAMLError:
        pass
    def q(m):
        v = m.group(3)
        if not v or v[0] in "\"'|>[{&*!" or (": " not in v and " #" not in v):
            return m.group(0)
        return f'{m.group(1)}{m.group(2)}: "' + v.replace("\\", "\\\\").replace('"', '\\"') + '"'
    fixed = re.sub(r"^(\s*(?:- )?)([\w-]+):[ ]+(.*)$", q, text, flags=re.M)
    try:
        return yaml.safe_load(fixed)
    except yaml.YAMLError as e:
        raise PublishError(f"{where}: block is not valid YAML ({str(e).splitlines()[0]})")


_LIST = re.compile(r"^\s*([-*]|\d+[.)])\s+")


def md(text: str) -> str:
    """Markdown to HTML. A list straight after a paragraph line gets its blank line, as authors write it."""
    out, fence = [], False
    for ln in text.strip().split("\n"):
        if ln.lstrip().startswith("```"):
            fence = not fence
        if not fence and out and _LIST.match(ln) and out[-1].strip() and not _LIST.match(out[-1]) and not out[-1].startswith((" ", "\t", "|", ">")):
            out.append("")
        elif not fence and out and ln.strip() and not _LIST.match(ln) and _LIST.match(out[-1]) and not ln.startswith((" ", "\t", "|", ">")):
            out.append("")
        out.append(ln)
    return markdown.markdown("\n".join(out), extensions=["tables", "sane_lists"])


def parse_screen(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        raise PublishError(f"{path.name}: no frontmatter")
    meta, body = load_yaml(m.group(1), path.name) or {}, m.group(2)
    secs = {h.strip(): c for h, c in re.findall(r"^## (.+?)\n(.*?)(?=^## |\Z)", body, re.S | re.M)}
    for s in SECTIONS:
        if s not in secs:
            raise PublishError(f"{path.name}: missing section '{s}'")
    return {"meta": meta, "sec": secs, "file": path.name}


def subsections(text: str) -> dict:
    return {h.strip(): c.strip() for h, c in re.findall(r"^### (.+?)\n(.*?)(?=^### |\Z)", text, re.S | re.M)}


# ---------- graphics ----------
def parse_table(src: str):
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in src.strip().splitlines() if l.strip().startswith("|")]
    if len(rows) < 2:
        raise PublishError("table source has no rows")
    return rows[0], [r for r in rows[2:]]


def parse_mermaid_flow(src: str, gid: str) -> dict:
    nodes, edges, group, groups, order = {}, [], None, [], []
    node_re = r'([A-Za-z_]\w*)\["([^"]*)"\]'
    def add(i, label):
        parts = [p.strip() for p in re.split(r"<br\s*/?>", label)]
        n = nodes.setdefault(i, {"id": i, "label": parts[0], "detail": " ".join(parts[1:]) or None, "group": group})
        if i not in order:
            order.append(i)
        return n
    direction = "LR"
    for raw in src.strip().splitlines():
        l = raw.strip()
        if not l:
            continue
        m = re.match(r"flowchart\s+(LR|TB|TD|RL|BT)", l)
        if m:
            direction = "TB" if m.group(1) in ("TB", "TD") else "LR"
            continue
        m = re.match(r'subgraph\s+(\w+)\["([^"]*)"\]', l)
        if m:
            group = m.group(1); groups.append({"id": group, "label": m.group(2)}); continue
        if l == "end":
            group = None; continue
        ids = [(mm.group(1), mm.group(2)) for mm in re.finditer(node_re, l)]
        for i, lab in ids:
            add(i, lab)
        if "-->" in l:
            pat = re.compile(r'([A-Za-z_]\w*)(?:\["[^"]*"\])?|--\s*"([^"]*)"\s*-->|-->')
            prev, pending = None, None
            for mm in pat.finditer(l):
                if mm.group(1):
                    if prev and pending is not None:
                        if mm.group(1) not in nodes or prev not in nodes:
                            raise PublishError(f"graphic {gid}: edge uses undefined node in line: {l}")
                        edges.append({"from": prev, "to": mm.group(1), "label": pending or None}); pending = None
                    prev = mm.group(1)
                elif mm.group(2) is not None:
                    pending = mm.group(2)
                else:
                    pending = ""
    if not nodes:
        raise PublishError(f"graphic {gid}: no nodes parsed from mermaid source")
    return {"kind": "diagram", "direction": direction, "groups": groups, "nodes": [nodes[i] for i in order], "edges": edges}


def parse_mock(src: str, labels: list) -> dict:
    rows, callouts = [], []
    for l in src.strip().splitlines():
        if l.startswith("Callouts:"):
            callouts = [{"target": t, "note": n.strip().rstrip(";").strip()} for t, n in re.findall(r"\[([^\]]+)\]\s*([^\[]*)", l[len("Callouts:"):])]
        else:
            k, _, v = l.partition(":")
            rows.append({"label": k.strip(), "text": v.strip().strip('"')})
    tag = next((x for x in labels if x.lower().startswith("constructed")), None)
    return {"kind": "mock", "tag": tag, "rows": rows, "callouts": callouts}


def parse_xychart(src: str, gid: str) -> dict:
    """mermaid xychart-beta with one bar series."""
    if re.search(r"^\s*line\s*\[", src, re.M):
        raise PublishError(f"chart {gid}: line series are not supported, use bar")
    title = re.search(r'title\s+"([^"]+)"', src)
    xs = re.search(r"x-axis\s*\[(.*?)\]", src, re.S)
    y = re.search(r'y-axis\s*"([^"]+)"\s*(-?\d+(?:\.\d+)?)\s*-->\s*(-?\d+(?:\.\d+)?)', src)
    bars = re.findall(r"^\s*bar\s*\[(.*?)\]", src, re.M)
    if not (xs and y and len(bars) == 1):
        raise PublishError(f"chart {gid}: expected x-axis [..], y-axis \"label\" min --> max and one bar [..]")
    x = [(q or u).strip() for q, u in re.findall(r'\s*(?:"([^"]*)"|([^,]+?))\s*(?:,|$)', xs.group(1)) if (q or u).strip()]
    vals = [float(v) for v in bars[0].split(",") if v.strip()]
    if len(x) != len(vals):
        raise PublishError(f"chart {gid}: {len(x)} x labels but {len(vals)} bar values")
    ttl = title.group(1) if title else ""
    return {"kind": "bar_chart", "title": ttl, "x": x, "yLabel": y.group(1), "yMin": float(y.group(2)), "yMax": float(y.group(3)),
            "values": vals, "schematic": "schematic" in ttl.lower()}


def build_graphic(g: dict, screen: str) -> tuple:
    """Return (spec_or_None, inline_html_or_None)."""
    for k in ("id", "kind", "alt", "source"):
        if not g.get(k):
            raise PublishError(f"{screen}: graphic missing '{k}'")
    gid, kind, alt, src = g["id"], g["kind"], g["alt"].strip(), str(g["source"])
    if kind == "table":
        return None, f'<figure class="graphic table" aria-label="{alt}">{md(src)}</figure>'
    if kind == "diagram":
        if "flowchart" not in src:
            raise PublishError(f"{screen}: diagram {gid}: only mermaid flowchart sources are supported")
        spec = parse_mermaid_flow(src, gid)
    elif kind == "screenshot-mock":
        spec = parse_mock(src, g.get("labels") or [])
    elif kind == "token-view":
        d = load_yaml(src, f"{screen} token-view {gid}") or {}
        for k in ("tokenizer", "sample"):
            if not d.get(k):
                raise PublishError(f"{screen}: token-view {gid}: missing '{k}'")
        spec = {"kind": "token_view", "tokenizer": str(d["tokenizer"]), "sample": str(d["sample"]),
                "editable": bool(d.get("editable", True)), "caption": d.get("caption")}
    elif kind == "context-window":
        d = load_yaml(src, f"{screen} context-window {gid}") or {}
        if not d.get("blocks") or not d.get("windowSize"):
            raise PublishError(f"{screen}: context-window {gid}: needs windowSize and blocks")
        spec = {"kind": "context_window", "windowLabel": str(d.get("windowLabel", "Context window")),
                "windowSize": d["windowSize"], "answerReserve": d.get("answerReserve", 0),
                "blocks": [{"id": str(b["id"]), "label": str(b["label"]), "tokens": b["tokens"],
                            "on": bool(b.get("on", True)), "optional": bool(b.get("optional", False))} for b in d["blocks"]],
                "caption": d.get("caption")}
    elif kind == "chart":
        if src.lstrip().startswith("|"):
            head, rows = parse_table(src)
            spec = {"kind": "figure_cards", "columns": head, "cards": [dict(zip(head, r)) for r in rows]}
        elif src.lstrip().startswith("xychart"):
            spec = parse_xychart(src, gid)
        else:
            raise PublishError(f"{screen}: chart {gid}: unsupported source (use a markdown table for figure cards or a mermaid xychart-beta bar chart)")
    else:
        raise PublishError(f"{screen}: graphic {gid}: unsupported kind '{kind}'")
    spec.update({"id": gid, "alt": alt})
    return spec, f'<div class="graphic" data-graphic="{gid}" role="group" aria-label="{alt}"></div>'


# ---------- one screen ----------
CONTROL_PREFIXES = ("button:", "after submitting", "after comparing", "after checking", "after the reveal",
                    "after reveal", "each statement has", "each item has", "items: (1)", "checks:",
                    "write the rewrite in the box")
STRIPPED: list[tuple[str, str]] = []
PRIVATE_ROWS: list[tuple[str, str, object]] = []


def _norm(s: str) -> str:
    return re.sub(r"[\s.;:,]+$", "", re.sub(r"\s+", " ", s.strip().lower()))


def _texts(node, pool: set) -> None:
    if isinstance(node, dict):
        for k, v in node.items():
            if k == "text" and isinstance(v, str):
                pool.add(_norm(v))
            else:
                _texts(v, pool)
    elif isinstance(node, list):
        for v in node:
            _texts(v, pool)


def strip_controls(sid: str, av: str, prim: dict) -> str:
    """Interactive screens: the widget supplies the statements, options and buttons, so drop prose that repeats them."""
    pool: set = set()
    _texts(prim, pool)
    keep = []
    for line in av.split("\n"):
        raw = line.strip()
        low = raw.lower()
        raw = re.sub(r"\s*Button:\s*\*\*[^*]+\*\*\.?", "", raw) if not low.startswith("button:") else raw
        low = raw.lower()
        body = re.sub(r"^(\d+[.)]|\(\d+\)|[-*])\s+", "", raw)
        if raw and _norm(raw.strip("*")) == _norm(str(prim.get("prompt", "")).strip("*")) and prim.get("prompt"):
            STRIPPED.append((sid, raw)); continue
        if raw and low.startswith(CONTROL_PREFIXES):
            STRIPPED.append((sid, raw)); continue
        if raw and body != raw and _norm(body) in pool:
            STRIPPED.append((sid, raw)); continue
        keep.append(raw if raw != line.strip() else line)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(keep)).strip()


TRAINER_ONLY = ("senses", "trainer_use", "feedback")   # never reaches a learner, even after answering
PRIVATE_TOP = ("model_rewrite",)                        # released to a learner after answering or after the reveal
PRIVATE_LISTS = {"items": ("key", "why", "consequence"), "options": ("consequence",), "statements": ("verdict", "why"),
                 "omissions": ("key",), "checklist": ("why",)}


def split_primitive(prim: dict) -> tuple[dict, dict, dict]:
    """Public part (what a learner sees before answering), key part (released after answering) and trainer part (trainer only)."""
    pub = json.loads(json.dumps(prim))
    priv: dict = {}
    trainer = {k: pub.pop(k) for k in TRAINER_ONLY if k in pub}
    for k in PRIVATE_TOP:
        if k in pub:
            priv[k] = pub.pop(k)
    for lst, fields in PRIVATE_LISTS.items():
        for it in pub.get(lst) or []:
            moved = {f: it.pop(f) for f in fields if f in it}
            if moved:
                priv.setdefault(lst, {})[str(it["id"])] = moved
    if pub.get("type") == "compare_and_rank":
        # the choices a learner picks from are public; which choice fits which item is not
        keys = [str(v["key"]) for v in (priv.get("items") or {}).values() if "key" in v]
        pub["choices"] = list(dict.fromkeys(keys))
    return pub, priv, trainer


def publish_screen(sc: dict, out: Path, priv_out: Path) -> dict:
    meta, sec, f = sc["meta"], sc["sec"], sc["file"]
    sid = str(meta["screen_id"])
    ity = str(meta.get("interaction_type", ""))
    if ity not in INTERACTIVE | DEEP_DIVE:
        raise PublishError(f"{sid}: unknown interaction_type '{ity}'")
    de = subsections(sec["Displayed Elements"])
    graphics, inline = {}, {}
    gtext = de.get("Graphics", "")
    for blk in re.findall(r"```graphic\n(.*?)```", gtext, re.S):
        g = load_yaml(blk, sid + " graphic")
        spec, html = build_graphic(g, sid)
        inline[g["id"]] = html
        if spec:
            graphics[g["id"]] = spec
    av = sec["Attendee View"].strip()
    refs = re.findall(r"\{\{fig:([\w-]+)\}\}", av)
    for r in refs:
        if r not in inline:
            raise PublishError(f"{sid}: {{{{fig:{r}}}}} has no graphic block")
    for g in inline:
        if g not in refs:
            raise PublishError(f"{sid}: graphic '{g}' is never referenced in the Attendee View")
    # interaction
    inter = de.get("Interaction", "")
    prim = None
    blk = re.search(r"```interaction\n(.*?)```", inter, re.S)
    if ity in INTERACTIVE:
        if not blk:
            raise PublishError(f"{sid}: interactive screen has no interaction block")
        prim = load_yaml(blk.group(1), sid + " interaction")
        if prim.get("type") != ity:
            raise PublishError(f"{sid}: interaction type '{prim.get('type')}' != interaction_type '{ity}'")
    elif blk:
        raise PublishError(f"{sid}: hands-off screen carries an interaction block")
    if prim is not None:
        av = strip_controls(sid, av, prim)
    html = md(re.sub(r"\{\{fig:([\w-]+)\}\}", lambda m: f"\n\nFIGMARK{m.group(1)}\n\n", av))
    for gid, frag in inline.items():
        html = re.sub(rf"<p>FIGMARK{re.escape(gid)}</p>", lambda _: frag, html)
    if "FIGMARK" in html:
        raise PublishError(f"{sid}: figure marker not resolved")
    trainer = md("## Trainer notes\n\n" + re.sub(r"^### ", "### ", sec["Trainer Notes"].strip(), flags=re.M)
                 + "\n\n## Facilitation cue\n\n" + sec["Facilitation Cue"].strip())
    for label, h in (("attendee html", html), ("trainer html", trainer)):
        if UNSAFE.search(h):
            raise PublishError(f"{sid}: unsafe markup in {label}")
    (out / "nodes").mkdir(parents=True, exist_ok=True)
    (out / "nodes" / f"{sid}.html").write_text(html + "\n", encoding="utf-8")
    priv_out.mkdir(parents=True, exist_ok=True)
    (priv_out / f"{sid}.trainer.html").write_text(trainer + "\n", encoding="utf-8")
    PRIVATE_ROWS.append((sid, "trainer_html", trainer))
    if prim is not None:
        (out / "primitives").mkdir(exist_ok=True)
        pub, key, tr = split_primitive({"screenId": sid, **prim})
        (out / "primitives" / f"{sid}.json").write_text(json.dumps(pub, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        (priv_out / f"{sid}.key.json").write_text(json.dumps(key, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        (priv_out / f"{sid}.trainer.json").write_text(json.dumps(tr, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        PRIVATE_ROWS.append((sid, "primitive_key", key))
        PRIVATE_ROWS.append((sid, "primitive_trainer", tr))
    for gid, spec in graphics.items():
        (out / "graphics").mkdir(exist_ok=True)
        (out / "graphics" / f"{gid}.json").write_text(json.dumps(spec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    layout = de.get("Layout", "").strip()
    return {"id": sid, "topicId": str(meta["topic_id"]), "navLabel": str(meta["nav_label"]),
            "interactionType": ity, "interactive": ity in INTERACTIVE, "durationMin": float(meta["screen_duration_min"]),
            "rev": str(meta.get("content_rev", "v1")), "status": str(meta.get("status", "draft")),
            "layout": layout, "graphics": list(inline), "hasPrimitive": prim is not None}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--journey", required=True)
    ap.add_argument("--session", action="append", help="session id to publish; repeat; default all")
    ap.add_argument("--include-unapproved", action="store_true")
    ap.add_argument("--out", default="./apps/training/content/pathways")
    ap.add_argument("--private-out", default="./apps/training/content-private")
    ap.add_argument("--emit-sql", help="also write the private content as SQL for the content_private table")
    a = ap.parse_args()
    J = Path(a.journey)
    jy = yaml.safe_load((J / "journey.yaml").read_text(encoding="utf-8"))
    slug = str(jy["slug"])
    out = Path(a.out) / slug
    priv_out = Path(a.private_out) / slug
    ws = openpyxl.load_workbook(J / "addie" / "02_blueprint.xlsx")["Blueprint"]
    h = [c.value for c in ws[1]]
    topics = {}
    for r in ws.iter_rows(min_row=2, values_only=True):
        d = dict(zip(h, r))
        if d.get("row_type") in (None, "", "topic") and d.get("topic_id") and d.get("topic_duration_min") is not None and d.get("topic_name"):
            topics[str(d["topic_id"])] = {"title": str(d["topic_name"]), "minutes": float(d["topic_duration_min"]), "sessionId": str(d["session_id"])}
    if out.exists():
        for sub in ("nodes", "primitives", "graphics"):
            shutil.rmtree(out / sub, ignore_errors=True)
    shutil.rmtree(priv_out, ignore_errors=True)
    out.mkdir(parents=True, exist_ok=True)
    sessions, skipped, errors = [], [], []
    for s in jy["sessions"]:
        sid = str(s["session_id"])
        if a.session and sid not in a.session:
            continue
        nodes = []
        for p in sorted((J / "modules" / sid / "screens").glob("*.md")):
            try:
                sc = parse_screen(p)
                st = str(sc["meta"].get("status", "draft"))
                if st not in PUBLISHABLE and not a.include_unapproved:
                    skipped.append((p.stem, st)); continue
                nodes.append(publish_screen(sc, out, priv_out))
            except PublishError as e:
                errors.append(str(e))
        tids = []
        for n in nodes:
            if n["topicId"] not in tids:
                tids.append(n["topicId"])
        tl = []
        for t in tids:
            mins = sum(n["durationMin"] for n in nodes if n["topicId"] == t)
            if t not in topics:
                errors.append(f"topic {t}: not in blueprint")
            elif abs(topics[t]["minutes"] - mins) > 0.01:
                errors.append(f"topic {t}: screens sum to {mins} min, blueprint says {topics[t]['minutes']}")
            tl.append({"id": t, "title": topics.get(t, {}).get("title", t), "minutes": mins})
        sessions.append({"id": sid, "title": str(s["title"]), "budgetMin": float(s["session_budget_min"]),
                         "topics": tl, "nodes": nodes})
    if errors:
        print("PUBLISH FAILED:"); [print(" -", e) for e in errors]; sys.exit(1)
    man = {"schemaVersion": 2, "slug": slug, "title": str(jy["title"]), "audience": str(jy.get("audience", "")),
           "sessions": sessions}
    (out / "manifest.json").write_text(json.dumps(man, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    th = J / "theme.json"
    (out / "theme.json").write_text(th.read_text(encoding="utf-8") if th.exists() else "{}\n", encoding="utf-8")
    n = sum(len(s["nodes"]) for s in sessions)
    print(f"published {slug}: {n} nodes, {len(list((out/'primitives').glob('*.json'))) if (out/'primitives').exists() else 0} primitives, "
          f"{len(list((out/'graphics').glob('*.json'))) if (out/'graphics').exists() else 0} graphics; skipped {len(skipped)}")
    for sid, st in skipped[:5]:
        print(f"  skipped {sid} ({st})")
    if a.emit_sql:
        def lit(v):
            return "$bulb$" + json.dumps(v, ensure_ascii=False) + "$bulb$::jsonb"
        lines = ["-- Generated by scripts/publish_journey.py. Contains trainer notes and answer keys: do not commit.", f"insert into pathways (slug, title) values ('{slug}', $bulb${jy.get('title', slug)}$bulb$) on conflict do nothing;"]
        for nid, kind, body in PRIVATE_ROWS:
            lines.append(f"insert into content_private (pathway_slug, node_id, kind, body) values ('{slug}', '{nid}', '{kind}', {lit(body)}) on conflict (pathway_slug, node_id, kind) do update set body = excluded.body;")
        Path(a.emit_sql).write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"  wrote {len(PRIVATE_ROWS)} private rows to {a.emit_sql}")
    if STRIPPED:
        print(f"  dropped {len(STRIPPED)} control lines the widget replaces (widget shows them):")
        for sid, ln in STRIPPED:
            print(f"    {sid}: {ln[:90]}")


if __name__ == "__main__":
    main()
