#!/usr/bin/env python3
"""Render sections 2 and 3 of kb/relevance_and_gaps.md from kb/coverage.yaml (the source of truth).

Usage: python3 scripts/render_kb_coverage.py --journey ./journeys/<slug>
Section 1 (relevance tables) and the intro stay as written; everything from '## 2.' onward is regenerated.
"""
import argparse, re
from pathlib import Path
import yaml

SYM = {"full": "●", "partial": "◐", "missing": "○", "na": "n/a"}
SCORE = {"full": 1.0, "partial": 0.5, "missing": 0.0}
KNOW = ("facts", "evidence", "currency", "company_fit")
DIMS = ("facts", "evidence", "examples", "currency", "company_fit", "assessment")


def pct(rows):
    v = [SCORE[r[d]] for r in rows for d in KNOW if r.get(d) in SCORE]
    return round(100 * sum(v) / len(v)) if v else None


def rrow(sid, r):
    return f"| {(sid + ' ') if sid else ''}{r['topic']} | " + " | ".join(SYM[r[d]] for d in DIMS) + f" | {r['gap']} |"


def render(cov):
    L = ["## 2. Gaps analysis of the knowledge base", "",
         "Generated from `coverage.yaml`. Readiness per topic on six dimensions: **Facts** (we know what to teach), **Evidence** (the claims we teach are substantiated), **Examples** (role-realistic material exists), **Currency** (stable over about a year), **Company fit** (matches the sponsor's policy and tools), **Assessment** (items to measure it). ● covered, ◐ partly, ○ missing. The readiness % per session uses facts, evidence, currency and company fit only; examples and assessment items are authored later.", "",
         "| Session | KB readiness | Topics rated |", "|---|---|---|"]
    for sid, s in cov["sessions"].items():
        L.append(f"| {sid} {s['title']} | {pct(s['readiness'])}% | {len(s['readiness'])} |")
    L += ["", "| Topic | Facts | Evidence | Examples | Currency | Company fit | Assessment | Main gap |", "|---|---|---|---|---|---|---|---|"]
    for sid, s in cov["sessions"].items():
        L += [rrow(sid, r) for r in s["readiness"]]
    L += [rrow("", r) for r in cov.get("cross_cutting_readiness", [])]
    L += ["", "### Gaps (status after the latest scan)", "", "| # | Gap | Status | Progress | How to close | Who |", "|---|---|---|---|---|---|"]
    for g in cov["gaps"]:
        L.append(f"| {g['id']} | {g['gap']} | {g.get('status', 'open')} | {g.get('progress', '')} | {g['close']} | {g['owner']} |")
    L += ["", "## 3. How confident are we that we have everything needed content-wise?", "", "| Question | Confidence | Basis |", "|---|---|---|"]
    for c in cov["confidence"]:
        L.append(f"| {c['question']} | **{c['level']}** | {c['basis']} |")
    if cov.get("summary"):
        L += ["", cov["summary"]]
    if cov.get("scan_log"):
        L += ["", "## Scan log", ""] + [f"- {x}" for x in cov["scan_log"]]
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--journey", required=True); a = ap.parse_args()
    kb = Path(a.journey) / "kb"
    cov = yaml.safe_load((kb / "coverage.yaml").read_text(encoding="utf-8"))
    f = kb / "relevance_and_gaps.md"; t = f.read_text(encoding="utf-8")
    head = t[:t.index("## 2.")]
    f.write_text(head + render(cov), encoding="utf-8")
    print({sid: pct(s["readiness"]) for sid, s in cov["sessions"].items()})


if __name__ == "__main__":
    main()
