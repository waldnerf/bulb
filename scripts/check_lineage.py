#!/usr/bin/env python3
"""Lineage checks: each generation step is tied to the one before it.

concept map idea -> narrative page list line -> screen file -> blueprint primitive row

What it checks for a session that has a page list in addie/02_narrative_<s>.md:
  1. Every idea in the concept map sits on a page, or is listed under "Ideas not on a page".
  2. Every page has one screen file, with the exact title as its heading, the same nav label,
     minutes and form (interaction type). No screen exists that is not on the page list.
  3. Each screen records page_hash, the hash of its page-list line. If the line changed after the
     screen was written, the screen is stale.
  4. The blueprint has one primitive row per page, in the same order and with the same minutes.
  5. Step files that declare `lineage:` in their front matter are stale when an upstream file changed.

Usage:
  python3 scripts/check_lineage.py --journey journeys/<slug> [--session S1]
  python3 scripts/check_lineage.py --journey journeys/<slug> --stamp addie/02_narrative_s1.md
"""
import argparse, hashlib, re, sys
from pathlib import Path
import yaml

HEAD = re.compile(r"^\|\s*Page\s*\|\s*Exact title\s*\|", re.I)


def row_hash(title, nav, idea, form, minutes):
    s = "|".join(str(x).strip() for x in (title, nav, idea, form, int(float(minutes))))
    return hashlib.sha256(s.encode()).hexdigest()[:10]


def file_hash(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()[:12]


def front(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    return (yaml.safe_load(m.group(1)) or {}, text[m.end():]) if m else ({}, text)


def parse_pages(narr: Path):
    pages = []
    lines = narr.read_text(encoding="utf-8").splitlines()
    i = 0
    while i < len(lines):
        if HEAD.match(lines[i]):
            i += 2
            while i < len(lines) and lines[i].startswith("|"):
                c = [x.strip() for x in lines[i].strip().strip("|").split("|")]
                if len(c) >= 8:
                    pages.append(dict(page=c[0], title=c[1], nav=c[2], idea=c[3], form=c[4], min=c[5], sources=c[6], ideas=c[7]))
                i += 1
        else:
            i += 1
    return pages


def parse_left_out(narr: Path):
    t = narr.read_text(encoding="utf-8")
    m = re.search(r"## Ideas not on a page\n(.*?)(\n## |\Z)", t, re.S)
    out = set()
    if m:
        for ln in m.group(1).splitlines():
            if ln.startswith("|") and not ln.startswith("|---") and not ln.lower().startswith("| idea"):
                out.add(ln.strip().strip("|").split("|")[0].strip())
    return out


def map_ideas(cm: Path):
    t = cm.read_text(encoding="utf-8")
    m = re.search(r"\| Idea \| Plain definition.*?\n\|---.*?\n(.*?)\n\n", t, re.S)
    names = []
    for ln in (m.group(1).splitlines() if m else []):
        c = [x.strip() for x in ln.strip().strip("|").split("|")]
        if c and c[0]:
            names.append(c[0])
    return names


def check(journey: Path, session: str):
    s = session.lower()
    issues, warns = [], []
    narr = journey / "addie" / f"02_narrative_{s}.md"
    if not narr.exists():
        return issues, [f"Lineage: {session} has no narrative file yet."]
    pages = parse_pages(narr)
    if not pages:
        return issues, [f"Lineage: {session} narrative has no page list (step 5 format). Screens cannot be checked against a plan."]
    # 1. concept map coverage
    cm = journey / "addie" / f"02_concept_map_{s}.md"
    if cm.exists():
        on_pages = set()
        for p in pages:
            for x in p["ideas"].split(";"):
                on_pages.add(x.strip())
        left = parse_left_out(narr)
        for idea in map_ideas(cm):
            if idea not in on_pages and idea not in left:
                issues.append(f"Lineage: concept-map idea '{idea}' is on no page and not listed under 'Ideas not on a page'.")
        known = set(map_ideas(cm))
        for x in on_pages:
            if x and not x.lower().startswith("none") and x not in known:
                warns.append(f"Lineage: page list names idea '{x}' that is not in the concept map.")
    # 2. screens
    sdir = journey / "modules" / session / "screens"
    files = {f.stem: f for f in sdir.glob("*.md")} if sdir.exists() else {}
    ids = [p["page"] for p in pages]
    for p in pages:
        f = files.get(p["page"])
        if not f:
            issues.append(f"Lineage: page {p['page']} '{p['title']}' has no screen file.")
            continue
        meta, body = front(f.read_text(encoding="utf-8"))
        h1 = re.search(r"^# (.+)$", body, re.M)
        if not h1 or h1.group(1).strip() != p["title"]:
            issues.append(f"Lineage: {p['page']} heading '{h1.group(1).strip() if h1 else None}' differs from the page-list title '{p['title']}'.")
        if str(meta.get("nav_label", "")).strip() != p["nav"]:
            issues.append(f"Lineage: {p['page']} nav_label differs from the page list.")
        if int(float(meta.get("screen_duration_min", -1))) != int(float(p["min"])):
            issues.append(f"Lineage: {p['page']} minutes differ from the page list.")
        form = p["form"]
        if form in ("diagnostic_poll", "spot_the_flaw", "compare_and_rank", "decision_scenario", "before_after_rewrite", "commitment_card") and str(meta.get("interaction_type")) != form:
            issues.append(f"Lineage: {p['page']} form '{form}' but interaction_type is '{meta.get('interaction_type')}'.")
        want = row_hash(p["title"], p["nav"], p["idea"], p["form"], p["min"])
        if str(meta.get("page_hash", "")) != want:
            issues.append(f"Lineage: {p['page']} is stale or unstamped: its page_hash does not match the page-list line.")
    for stem in files:
        if stem.startswith(session + "-") and stem not in ids:
            issues.append(f"Lineage: screen {stem} is not on the page list.")
    # 4. blueprint
    try:
        import openpyxl
        ws = openpyxl.load_workbook(journey / "addie" / "02_blueprint.xlsx")["Blueprint"]
        h = [c.value for c in ws[1]]
        prim = [dict(zip(h, r)) for r in ws.iter_rows(min_row=2, values_only=True)
                if r[0] == session and dict(zip(h, r)).get("row_type") == "primitive"]
        if len(prim) != len(pages):
            issues.append(f"Lineage: blueprint has {len(prim)} primitive rows for {session}, the page list has {len(pages)}.")
        else:
            for pr, p in zip(prim, pages):
                if int(float(pr["primitive_duration_min"])) != int(float(p["min"])) or not str(pr["primitive_purpose"]).startswith(p["title"]):
                    issues.append(f"Lineage: blueprint row {pr['topic_id']} does not match page '{p['title']}' (title or minutes).")
    except Exception as e:  # missing workbook is reported elsewhere
        warns.append(f"Lineage: blueprint not compared ({e}).")
    # 5. upstream hashes
    for f in sorted((journey / "addie").glob(f"02_*_{s}*.md")):
        meta, _ = front(f.read_text(encoding="utf-8"))
        for rel, rec in (meta.get("lineage") or {}).items():
            up = journey / rel
            if up.exists() and file_hash(up) != str(rec):
                issues.append(f"Lineage: {f.name} is stale. {rel} changed after it was written. Regenerate, then stamp.")
    return issues, warns


def stamp(journey: Path, rel: str):
    f = journey / rel
    text = f.read_text(encoding="utf-8")
    meta, body = front(text)
    ins = meta.get("inputs") or []
    lin = {}
    for x in ins:
        p = journey / str(x)
        if p.exists():
            lin[str(x)] = file_hash(p)
    block = "lineage:\n" + "".join(f"  {k}: {v}\n" for k, v in lin.items())
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    head = re.sub(r"\nlineage:\n(?:  .*\n?)*", "\n", m.group(1) + "\n").rstrip("\n")
    f.write_text("---\n" + head + "\n" + block + "---\n" + text[m.end():], encoding="utf-8")
    print(f"stamped {rel} with {len(lin)} upstream hashes")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--journey", required=True)
    ap.add_argument("--session")
    ap.add_argument("--stamp")
    a = ap.parse_args()
    J = Path(a.journey)
    if a.stamp:
        stamp(J, a.stamp); sys.exit(0)
    sessions = [a.session] if a.session else [d.name for d in sorted((J / "modules").glob("S*"))]
    bad = 0
    for sid in sessions:
        iss, wr = check(J, sid)
        for x in iss: print("ISSUE", x)
        for x in wr: print("warn ", x)
        bad += len(iss)
    print("lineage ok" if not bad else f"{bad} lineage issue(s)")
    sys.exit(1 if bad else 0)
