#!/usr/bin/env python3
"""
Lightweight validator for ADDIE journey folders:
- Checks 4-tier presence (Analysis -> Design Blueprint -> Screen Plan -> Screen Content)
- Verifies topic_id references in screens against blueprint
- Reports per-session durations vs. session_budget_min and informational active ratio
"""

import argparse
import json
import re
from pathlib import Path
from sync_addie import (load_rows_from_sheet, read_jsonl, INTERACTIVE_TYPES, HANDS_ON_TYPES,
                        INTERACTIVE_PRIMITIVES, DEEP_DIVE_PRIMITIVES)


_QUOTED = re.compile(r"\"[^\"]*\"|(?<!\w)'[^']{3,}'(?!\w)|\u201c[^\u201d]*\u201d")
_DIRECT = re.compile(r"(?<![\w-])(you|your|yours|we|our|ours|let's)(?![\w-])", re.IGNORECASE)
_HYPE = re.compile(r"\b(revolutionary|game-changing|game changer|magic|magical|supercharge)\b", re.IGNORECASE)
_UNIT = re.compile(r"\(\d{1,2}\)\s")
VOICE_COLUMNS = ("session_goal", "new_skills", "learning_outcomes", "assessment_plan", "core_content", "primitive_purpose")
MIN_UNITS_PER_10 = 1.5


def _voice_density_gates(bp_rows, warnings):
    """Voice: no direct address or hype outside quoted text. Density: numbered teaching units per
    10 teaching minutes, each unit ends with a bracket tag such as [source; strength], [definition]
    or [constructed]."""
    units_by_session, minutes_by_session = {}, {}
    for r in bp_rows:
        where = str(r.get("topic_id", "")).strip() or str(r.get("session_id", "")).strip()
        for col in VOICE_COLUMNS:
            raw = str(r.get(col, "") or "")
            if raw in ("", "None"):
                continue
            text = _QUOTED.sub(" ", raw)
            for m in _DIRECT.finditer(text):
                warnings.append(f"Voice: {where} {col} uses direct address '{m.group(0)}' outside quotes.")
                break
            for m in _HYPE.finditer(text):
                warnings.append(f"Voice: {where} {col} uses hype word '{m.group(0)}' outside quotes.")
                break
        if str(r.get("row_type", "")).strip() == "primitive" and str(r.get("primitive_mode", "")).strip() != "hands_on":
            sid = str(r.get("session_id", "")).strip()
            text = str(r.get("primitive_purpose", "") or "")
            chunks = _UNIT.split(text)[1:]
            n_units, n_tagged = len(chunks), sum(1 for c in chunks if "[" in c and "]" in c)
            try: m = float(r.get("primitive_duration_min") or 0)
            except ValueError: m = 0
            units_by_session[sid] = units_by_session.get(sid, 0) + n_units
            minutes_by_session[sid] = minutes_by_session.get(sid, 0) + m
            if n_units == 0:
                warnings.append(f"Density: teaching segment {where} has no numbered units.")
            elif n_tagged < n_units:
                warnings.append(f"Density: teaching segment {where} has {n_units - n_tagged} unit(s) without a bracket tag (source, definition or constructed).")
    for sid, mins in minutes_by_session.items():
        if mins and 10 * units_by_session[sid] / mins < MIN_UNITS_PER_10:
            warnings.append(f"Density: session {sid} has {10 * units_by_session[sid] / mins:.1f} units per 10 teaching minutes; target is at least {MIN_UNITS_PER_10}.")


def validate(journey_dir: Path, max_tier: int = 4) -> dict:
    issues = []
    warnings = []

    if max_tier >= 1 and not (journey_dir / "addie" / "01_analysis.md").exists():
        issues.append("Missing Tier 1 file: addie/01_analysis.md")

    _, bp_rows = load_rows_from_sheet(
        journey_dir / "addie" / "02_blueprint.xlsx",
        journey_dir / "addie" / "02_blueprint.csv",
        "Blueprint",
    )
    valid_topics = {str(r.get("topic_id", "")).strip() for r in bp_rows if str(r.get("topic_id", "")).strip()}

    if max_tier >= 2 and not bp_rows:
        warnings.append("Tier 2 blueprint has no topic rows yet.")
    if max_tier >= 2:
        prim_sum, topic_dur, parents = {}, {}, set()
        for r in bp_rows:
            tid = str(r.get("topic_id", "")).strip()
            if str(r.get("row_type", "")).strip() == "primitive":
                p = str(r.get("primitive", "")).strip()
                par = str(r.get("parent_topic_id", "")).strip()
                mode = str(r.get("primitive_mode", "")).strip()
                if p not in INTERACTIVE_PRIMITIVES | DEEP_DIVE_PRIMITIVES:
                    issues.append(f"Primitive row {tid} uses unknown primitive '{p}' (see style/interactions-primitives.md).")
                elif mode != ("hands_on" if p in INTERACTIVE_PRIMITIVES else "hands_off"):
                    warnings.append(f"Primitive row {tid}: mode '{mode}' does not match primitive '{p}'.")
                parents.add(par)
                try: prim_sum[par] = prim_sum.get(par, 0) + float(r.get("primitive_duration_min") or 0)
                except ValueError: pass
                continue
            if tid:
                try: topic_dur[tid] = float(r.get("topic_duration_min") or 0)
                except ValueError: pass
        for par in parents:
            if par not in topic_dur:
                issues.append(f"Primitive rows reference unknown parent topic '{par}'.")
            elif abs(prim_sum.get(par, 0) - topic_dur[par]) > 0.01:
                warnings.append(f"Topic {par}: primitive minutes ({prim_sum.get(par, 0):g}) differ from topic_duration_min ({topic_dur[par]:g}).")
        # Delivery style: content-led by default (style/learning_principles.md, section 5).
        style = "content_led"
        jy = journey_dir / "journey.yaml"
        if jy.exists():
            try:
                import yaml as _yaml
                style = str((_yaml.safe_load(jy.read_text(encoding="utf-8")) or {}).get("delivery_style", "content_led"))
            except Exception:
                pass
        if style != "exercise_led":
            sess_on, sess_all, topic_on = {}, {}, {}
            for r in bp_rows:
                if str(r.get("row_type", "")).strip() != "primitive":
                    continue
                sid = str(r.get("session_id", "")).strip()
                par = str(r.get("parent_topic_id", "")).strip()
                try: m = float(r.get("primitive_duration_min") or 0)
                except ValueError: m = 0
                sess_all[sid] = sess_all.get(sid, 0) + m
                if str(r.get("primitive_mode", "")).strip() == "hands_on":
                    sess_on[sid] = sess_on.get(sid, 0) + m
                    topic_on[par] = topic_on.get(par, 0) + 1
            for par, n in topic_on.items():
                if n > 1:
                    warnings.append(f"Topic {par} has {n} interactions; content-led journeys use at most one per topic.")
            for sid, tot in sess_all.items():
                if tot and 100 * sess_on.get(sid, 0) / tot > 20:
                    warnings.append(f"Session {sid}: interactions use {100 * sess_on.get(sid, 0) / tot:.0f}% of minutes; content-led ceiling is about 20%.")
            all_min = sum(sess_all.values())
            if all_min and 100 * sum(sess_on.values()) / all_min > 25:
                warnings.append(f"Journey: interactions use {100 * sum(sess_on.values()) / all_min:.0f}% of minutes; content-led ceiling is about 25% (set delivery_style: exercise_led only if the owner states it).")
        # Content gates from style/topic_crafting.md: voice and density (warnings only).
        _voice_density_gates(bp_rows, warnings)
        for r in bp_rows:
            if str(r.get("row_type", "")).strip() == "primitive":
                continue
            h = str(r.get("hands_on_type", "")).strip()
            if str(r.get("topic_id", "")).strip() and not h:
                warnings.append(f"Topic {r.get('topic_id')} has no hands_on_type (use 'none' if intentional).")
            elif h and h not in HANDS_ON_TYPES:
                warnings.append(f"Topic {r.get('topic_id')} uses non-standard hands_on_type '{h}'.")

    _, sp_rows = load_rows_from_sheet(
        journey_dir / "addie" / "03_screen_plan.xlsx",
        journey_dir / "addie" / "03_screen_plan.csv",
        "Screen_Plan",
    )

    if max_tier >= 3:
        for r in sp_rows:
            tid = str(r.get("topic_id", "")).strip()
            sid = str(r.get("screen_id", "")).strip()
            if valid_topics and tid and tid not in valid_topics:
                issues.append(f"Screen {sid} references unknown topic_id '{tid}' not in blueprint.")
            if str(r.get("upstream_state", "")).strip() == "stale_upstream":
                warnings.append(f"Screen {sid} is marked stale_upstream and needs review after parent change.")

    if max_tier >= 4:
        for md_path in sorted((journey_dir / "modules").glob("**/screens/*.md")):
            txt = md_path.read_text(encoding="utf-8")
            for heading in ("## Attendee View", "## Displayed Elements", "## Trainer Notes", "## Facilitation Cue"):
                if heading not in txt:
                    warnings.append(f"{md_path.name} missing section '{heading}'.")
            sub_needed = ["### Layout", "### Graphics", "### Script", "### Trainer screen", "### Engagement KPIs", "### Deep dive"]
            if not re.search(r"^nav_label:\s*\S", txt, re.MULTILINE):
                warnings.append(f"{md_path.name} lacks nav_label in frontmatter.")
            mt = re.search(r"^interaction_type:\s*([a-z_]+)", txt, re.MULTILINE)
            if mt and mt.group(1) in INTERACTIVE_PRIMITIVES:
                sub_needed.append("### Interaction")
            for gm in re.finditer(r"```graphic\n(.*?)```", txt, re.DOTALL):
                if not re.search(r"^alt:\s*\S", gm.group(1), re.MULTILINE):
                    warnings.append(f"{md_path.name} has a graphic block without alt text.")
            if mt and mt.group(1) in INTERACTIVE_PRIMITIVES:
                im = re.search(r"```interaction\n(.*?)```", txt, re.DOTALL)
                if not im:
                    warnings.append(f"{md_path.name} is interactive but has no fenced interaction block.")
                elif not re.search(r"^type:\s*" + mt.group(1) + r"\s*$", im.group(1), re.MULTILINE):
                    warnings.append(f"{md_path.name} interaction block type does not match interaction_type.")
            for sub in sub_needed:
                if sub not in txt:
                    warnings.append(f"{md_path.name} lacks subsection '{sub}' (word-for-word standard, see addie-develop/references/screen_templates.md).")
            m = re.search(r"^status:\s*[\"']?([a-zA-Z0-9_\-]+)", txt, re.MULTILINE)
            if m and m.group(1) in ("stale_upstream", "rework_late"):
                warnings.append(f"{md_path.name} is in {m.group(1)} state.")

    comments = read_jsonl(journey_dir / "reviews" / "comments.jsonl")
    open_comments = [c for c in comments if str(c.get("status", "open")).lower() == "open"]

    interactive_screens = sum(
        1 for r in sp_rows if str(r.get("interaction_type", "")).strip().lower() in INTERACTIVE_TYPES
    )
    reported_active_pct = round((interactive_screens / len(sp_rows)) * 100, 1) if sp_rows else 0.0

    if max_tier >= 3 and (journey_dir / "modules").exists():
        try:
            import check_lineage
            for sd in sorted((journey_dir / "modules").glob("S*")):
                li, lw = check_lineage.check(journey_dir, sd.name)
                issues.extend(li)
                warnings.extend(lw)
        except ImportError:
            warnings.append("Lineage: scripts/check_lineage.py not found.")
    return {
        "valid": len(issues) == 0,
        "issues": issues,
        "warnings": warnings,
        "open_comments": len(open_comments),
        "reported_active_ratio_pct_informational": reported_active_pct,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate ADDIE workspace")
    parser.add_argument("--journey", required=True)
    parser.add_argument("--tier", type=int, default=4)
    args = parser.parse_args()
    result = validate(Path(args.journey), args.tier)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if not result["valid"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
