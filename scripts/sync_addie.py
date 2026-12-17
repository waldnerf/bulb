#!/usr/bin/env python3
"""
Local-first ADDIE workspace helper for Claude skills:
- Initializes/updates 02_blueprint.xlsx and 03_screen_plan.xlsx (with openpyxl if available, else CSV fallback)
- Manages version snapshots under history/ and logs to versions.jsonl
- Adds multi-format comments across any ADDIE level (including late_feedback & target_rev)
- Cascades stale_upstream / rework_late flags down the 4-tier hierarchy without losing history
"""

import argparse
import csv
import hashlib
import json
import re
import shutil
from datetime import datetime, timezone
from pathlib import Path

try:
    import openpyxl
    from openpyxl.styles import Font, PatternFill, Alignment
    HAS_OPENPYXL = True
except ImportError:
    HAS_OPENPYXL = False


INTERACTIVE_TYPES = {
    "poll", "quiz", "scenario", "decision_scenario", "sandbox",
    "llm_sandbox", "exercise", "lab", "activity", "roleplay",
    "interactive", "commitment", "reflection", "diagnostic_poll",
    "spot_the_flaw", "compare_and_rank", "before_after_rewrite",
    "tradeoff_slider_or_toggles", "copy_prompt_sandbox", "live_prompt_chat",
    "commitment_card",
}


# Suggested hands-on types for Tier 2 (blueprint). Informational: unknown values only warn.
HANDS_ON_TYPES = {
    "live_prompt_chat", "copy_prompt_sandbox", "decision_scenario", "spot_the_flaw",
    "before_after_rewrite", "compare_and_rank", "tradeoff_slider_or_toggles",
    "diagnostic_poll", "commitment_card", "none",
}


# Primitives from style/interactions-primitives.md. Interactive ones are "hands on", deep-dive ones "hands off".
INTERACTIVE_PRIMITIVES = {
    "diagnostic_poll", "decision_scenario", "spot_the_flaw", "compare_and_rank", "before_after_rewrite",
    "tradeoff_slider_or_toggles", "copy_prompt_sandbox", "live_prompt_chat", "commitment_card",
}
DEEP_DIVE_PRIMITIVES = {
    "story_beat", "anatomy_breakdown", "mental_model_explainer", "failure_mode_case",
    "side_by_side_contrast", "guided_walkthrough", "faq_or_objection_drill", "debrief_and_synthesis",
}


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()[:12]


def read_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            rows.append(json.loads(line))
    return rows


def append_jsonl(path: Path, row: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")


def snapshot_file(journey_dir: Path, src_file: Path, entity_id: str, history_sub: str, reason: str = "update") -> str:
    if not src_file.exists():
        return "v1"
    versions_path = journey_dir / "versions.jsonl"
    versions = read_jsonl(versions_path)
    existing_revs = []
    for v in versions:
        if v.get("entity_id") == entity_id:
            m = re.match(r"^v(\d+)$", str(v.get("rev", "")))
            if m:
                existing_revs.append(int(m.group(1)))
    # The file being snapshotted is the revision after the last one recorded (v1 when none is).
    current_num = (max(existing_revs) + 1) if existing_revs else 1
    current_rev = f"v{current_num}"
    snap_dir = journey_dir / "history" / history_sub
    snap_dir.mkdir(parents=True, exist_ok=True)
    snap_name = f"{entity_id}_{current_rev}{src_file.suffix}"
    snap_path = snap_dir / snap_name
    raw = src_file.read_bytes()
    shutil.copy2(src_file, snap_path)
    append_jsonl(versions_path, {
        "timestamp": now_iso(),
        "entity_id": entity_id,
        "rev": current_rev,
        "sha256": sha256_bytes(raw),
        "snapshot_path": str(snap_path.relative_to(journey_dir)),
        "reason": reason,
    })
    return f"v{current_num + 1}"


def style_sheet(ws, headers: list[str]) -> None:
    ws.append(headers)
    header_fill = PatternFill(start_color="1F2937", end_color="1F2937", fill_type="solid")
    header_font = Font(color="FFFFFF", bold=True, size=10)
    for col_idx in range(1, len(headers) + 1):
        cell = ws.cell(row=1, column=col_idx)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(vertical="center", wrap_text=True)
        ws.column_dimensions[openpyxl.utils.get_column_letter(col_idx)].width = 22
    ws.freeze_panes = "A2"


def ensure_workbooks(journey_dir: Path) -> None:
    addie_dir = journey_dir / "addie"
    addie_dir.mkdir(parents=True, exist_ok=True)

    bp_headers = [
        "session_id", "session_title", "session_format", "session_goal", "session_budget_min",
        "suggested_break_min", "session_rev", "new_skills", "learning_outcomes", "assessment_plan",
        "topic_id", "topic_name", "core_content", "hands_on_type", "media", "topic_duration_min",
        "topic_rev", "status", "reviewer_notes",
        "row_type", "parent_topic_id", "primitive", "primitive_mode", "primitive_duration_min", "primitive_purpose"
    ]
    sp_headers = [
        "screen_id", "session_id", "topic_id", "screen_title", "interaction_type",
        "what_it_is_about", "displayed_elements", "screen_duration_min",
        "content_rev", "status", "upstream_state", "reviewer_notes"
    ]

    bp_xlsx = addie_dir / "02_blueprint.xlsx"
    sp_xlsx = addie_dir / "03_screen_plan.xlsx"

    # Migrate older blueprints that predate new columns (e.g. hands_on_type).
    old_h, old_rows = load_rows_from_sheet(bp_xlsx, addie_dir / "02_blueprint.csv", "Blueprint")
    if old_h and any(h not in old_h for h in bp_headers):
        merged = bp_headers + [h for h in old_h if h not in bp_headers]
        save_rows_to_sheet(bp_xlsx, addie_dir / "02_blueprint.csv", "Blueprint", merged, old_rows)

    if HAS_OPENPYXL:
        if not bp_xlsx.exists():
            wb = openpyxl.Workbook()
            ws = wb.active
            ws.title = "Blueprint"
            style_sheet(ws, bp_headers)
            ws_summary = wb.create_sheet("Session_Budgets")
            style_sheet(ws_summary, [
                "session_id", "session_budget_min", "suggested_break_min",
                "topics_planned_min", "delta_vs_budget_min", "reported_active_ratio_pct"
            ])
            wb.save(bp_xlsx)

        if not sp_xlsx.exists():
            wb = openpyxl.Workbook()
            ws = wb.active
            ws.title = "Screen_Plan"
            style_sheet(ws, sp_headers)
            wb.save(sp_xlsx)
    else:
        bp_csv = addie_dir / "02_blueprint.csv"
        sp_csv = addie_dir / "03_screen_plan.csv"
        if not bp_csv.exists():
            with bp_csv.open("w", newline="", encoding="utf-8") as f:
                csv.writer(f).writerow(bp_headers)
        if not sp_csv.exists():
            with sp_csv.open("w", newline="", encoding="utf-8") as f:
                csv.writer(f).writerow(sp_headers)


def load_rows_from_sheet(xlsx_path: Path, csv_fallback: Path, sheet_name: str) -> tuple[list[str], list[dict]]:
    if HAS_OPENPYXL and xlsx_path.exists():
        wb = openpyxl.load_workbook(xlsx_path)
        ws = wb[sheet_name] if sheet_name in wb.sheetnames else wb.active
        rows = list(ws.iter_rows(values_only=True))
        if not rows:
            return [], []
        headers = [str(h or "").strip() for h in rows[0]]
        records = []
        for r in rows[1:]:
            if all(v is None or str(v).strip() == "" for v in r):
                continue
            records.append({headers[i]: (r[i] if i < len(r) and r[i] is not None else "") for i in range(len(headers))})
        return headers, records
    elif csv_fallback.exists():
        with csv_fallback.open("r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            return list(reader.fieldnames or []), list(reader)
    return [], []


def save_rows_to_sheet(xlsx_path: Path, csv_fallback: Path, sheet_name: str, headers: list[str], records: list[dict]) -> None:
    if HAS_OPENPYXL:
        # Keep the other sheets (for example Session_Budgets); replace only the named one.
        if xlsx_path.exists():
            wb = openpyxl.load_workbook(xlsx_path)
            if sheet_name in wb.sheetnames:
                del wb[sheet_name]
            ws = wb.create_sheet(sheet_name, 0)
        else:
            wb = openpyxl.Workbook()
            ws = wb.active
            ws.title = sheet_name
        style_sheet(ws, headers)
        for rec in records:
            ws.append([rec.get(h, "") for h in headers])
        wb.save(xlsx_path)
    else:
        with csv_fallback.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=headers)
            writer.writeheader()
            for rec in records:
                writer.writerow({h: rec.get(h, "") for h in headers})


def add_comment(
    journey_dir: Path,
    level: str,
    target_id: str,
    body: str,
    fmt: str = "quick_note",
    author: str = "reviewer",
    target_rev: str = "",
    late_feedback: bool = False,
) -> dict:
    comments_path = journey_dir / "reviews" / "comments.jsonl"
    existing = read_jsonl(comments_path)
    cid = f"cmt_{len(existing) + 1:03d}"
    entry = {
        "id": cid,
        "created_at": now_iso(),
        "level": level,
        "target_id": target_id,
        "target_rev": target_rev,
        "format": fmt,
        "timing": "late_feedback" if late_feedback else "on_time",
        "author": author,
        "body": body,
        "status": "open",
        "resolution_note": "",
    }
    append_jsonl(comments_path, entry)
    return entry


def cascade_from(journey_dir: Path, source_level: str, target_ids: list[str] | None = None) -> dict:
    """
    Cascades feedback/changes down the 4-tier hierarchy:
    Tier 1 (analysis) -> Tier 2 (blueprint topics/sessions) -> Tier 3 (screen_plan) -> Tier 4 (screen .md files)
    Marks affected items with upstream_state = 'stale_upstream' and status = 'rework_late' if previously approved.
    """
    addie_dir = journey_dir / "addie"
    bp_headers, bp_rows = load_rows_from_sheet(addie_dir / "02_blueprint.xlsx", addie_dir / "02_blueprint.csv", "Blueprint")
    sp_headers, sp_rows = load_rows_from_sheet(addie_dir / "03_screen_plan.xlsx", addie_dir / "03_screen_plan.csv", "Screen_Plan")

    stale_topics = set()
    stale_sessions = set()
    stale_screens = set()

    def _with_children():
        # Primitive rows follow their parent topic: if the parent is stale, so are they.
        for r in bp_rows:
            if str(r.get("parent_topic_id", "")).strip() in stale_topics and r.get("topic_id"):
                stale_topics.add(str(r["topic_id"]))

    targets = set(target_ids or [])

    if source_level in ("analysis", "journey"):
        for r in bp_rows:
            if str(r.get("status", "")).lower() in ("approved", "locked", "done"):
                r["status"] = "rework_late"
            if r.get("topic_id"):
                stale_topics.add(str(r["topic_id"]))
            if r.get("session_id"):
                stale_sessions.add(str(r["session_id"]))
    elif source_level in ("design", "session", "topic"):
        # Explicit targets cascade even if the blueprint has no row for them (e.g. S2.T1 or S2 named directly).
        stale_topics.update(targets)
        stale_sessions.update(targets)
        for r in bp_rows:
            tid = str(r.get("topic_id", ""))
            sid = str(r.get("session_id", ""))
            hit = (not targets) or (tid in targets) or (sid in targets) or str(r.get("status", "")).lower() in ("changes_needed", "rework_late")
            if hit and tid:
                stale_topics.add(tid)
                if str(r.get("status", "")).lower() == "approved":
                    r["status"] = "rework_late"
            if hit and sid:
                stale_sessions.add(sid)
    elif source_level in ("screen_plan", "implement", "evaluate"):
        for r in sp_rows:
            scid = str(r.get("screen_id", ""))
            tid = str(r.get("topic_id", ""))
            sid = str(r.get("session_id", ""))
            hit = (not targets) or (scid in targets) or (tid in targets) or (sid in targets)
            if hit and scid:
                stale_screens.add(scid)

    _with_children()
    for r in sp_rows:
        tid = str(r.get("topic_id", ""))
        sid = str(r.get("session_id", ""))
        scid = str(r.get("screen_id", ""))
        if tid in stale_topics or sid in stale_sessions:
            r["upstream_state"] = "stale_upstream"
            if str(r.get("status", "")).lower() == "approved":
                r["status"] = "rework_late"
            if scid:
                stale_screens.add(scid)

    updated_md = []
    for md_file in (journey_dir / "modules").glob("**/screens/*.md"):
        stem = md_file.stem
        text = md_file.read_text(encoding="utf-8")
        tid_match = re.search(r"^topic_id:\s*[\"']?([^\"'\n]+)[\"']?", text, re.MULTILINE)
        doc_tid = tid_match.group(1).strip() if tid_match else ""
        if stem in stale_screens or (doc_tid and doc_tid in stale_topics):
            snapshot_file(journey_dir, md_file, stem, f"screens/{stem}", reason="upstream_cascade")
            new_text = re.sub(
                r"^(status:\s*)[\"']?[a-zA-Z0-9_\-]+[\"']?",
                r"\1rework_late",
                text,
                count=1,
                flags=re.MULTILINE,
            )
            if "upstream_state:" in new_text:
                new_text = re.sub(
                    r"^(upstream_state:\s*)[\"']?[a-zA-Z0-9_\-]+[\"']?",
                    r"\1stale_upstream",
                    new_text,
                    count=1,
                    flags=re.MULTILINE,
                )
            elif new_text.startswith("---"):
                parts = new_text.split("---", 2)
                if len(parts) == 3:
                    new_text = f"---{parts[1].rstrip()}\nupstream_state: stale_upstream\n---{parts[2]}"
            md_file.write_text(new_text, encoding="utf-8")
            updated_md.append(stem)

    if bp_headers and bp_rows:
        save_rows_to_sheet(addie_dir / "02_blueprint.xlsx", addie_dir / "02_blueprint.csv", "Blueprint", bp_headers, bp_rows)
    if sp_headers and sp_rows:
        save_rows_to_sheet(addie_dir / "03_screen_plan.xlsx", addie_dir / "03_screen_plan.csv", "Screen_Plan", sp_headers, sp_rows)

    return {
        "stale_topics": sorted(stale_topics),
        "stale_sessions": sorted(stale_sessions),
        "stale_screens": sorted(stale_screens),
        "updated_screen_md": sorted(updated_md),
    }


def compute_stats(journey_dir: Path) -> dict:
    addie_dir = journey_dir / "addie"
    _, bp_rows = load_rows_from_sheet(addie_dir / "02_blueprint.xlsx", addie_dir / "02_blueprint.csv", "Blueprint")
    _, sp_rows = load_rows_from_sheet(addie_dir / "03_screen_plan.xlsx", addie_dir / "03_screen_plan.csv", "Screen_Plan")
    comments = read_jsonl(journey_dir / "reviews" / "comments.jsonl")

    topic_mins_by_session: dict[str, float] = {}
    session_budgets: dict[str, float] = {}
    for r in bp_rows:
        sid = str(r.get("session_id", "")).strip()
        if not sid:
            continue
        try:
            b = float(r.get("session_budget_min") or 0)
            if b > 0:
                session_budgets[sid] = b
        except ValueError:
            pass
        try:
            t = float(r.get("topic_duration_min") or 0)
            topic_mins_by_session[sid] = topic_mins_by_session.get(sid, 0.0) + t
        except ValueError:
            pass

    screen_mins_by_session: dict[str, float] = {}
    interactive_count = 0
    for r in sp_rows:
        sid = str(r.get("session_id", "")).strip()
        try:
            d = float(r.get("screen_duration_min") or 0)
            if sid:
                screen_mins_by_session[sid] = screen_mins_by_session.get(sid, 0.0) + d
        except ValueError:
            pass
        itype = str(r.get("interaction_type", "")).strip().lower()
        if itype in INTERACTIVE_TYPES:
            interactive_count += 1

    total_screens = len(sp_rows)
    reported_active_ratio_pct = round((interactive_count / total_screens) * 100, 1) if total_screens else 0.0

    open_comments = [c for c in comments if str(c.get("status", "open")).lower() == "open"]
    late_feedback_count = sum(1 for c in open_comments if c.get("timing") == "late_feedback")

    return {
        "session_budgets_min": session_budgets,
        "topic_planned_min_by_session": topic_mins_by_session,
        "screen_planned_min_by_session": screen_mins_by_session,
        "total_topics": len(bp_rows),
        "total_screens": total_screens,
        "reported_active_ratio_pct": reported_active_ratio_pct,
        "open_comments_count": len(open_comments),
        "late_feedback_open_count": late_feedback_count,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="ADDIE workspace sync, versioning, comments & cascade tool")
    parser.add_argument("--journey", required=True, help="Path to journey directory, e.g. ./journeys/ai-fluency")
    parser.add_argument("--init-sheets", action="store_true", help="Create empty blueprint and screen plan sheets")
    parser.add_argument("--sync", action="store_true", help="Compute and print current workspace stats")
    parser.add_argument("--cascade-from", default="", help="Cascade stale flags from tier/level (analysis, design, topic, screen_plan, implement, evaluate)")
    parser.add_argument("--targets", nargs="*", default=[], help="Optional target IDs to cascade from")
    parser.add_argument("--add-comment", action="store_true", help="Append a comment to reviews/comments.jsonl")
    parser.add_argument("--level", default="topic", help="Comment level")
    parser.add_argument("--target-id", default="", help="Target entity ID")
    parser.add_argument("--target-rev", default="", help="Target version (e.g. v1)")
    parser.add_argument("--format", dest="fmt", default="quick_note", help="Comment format")
    parser.add_argument("--author", default="reviewer", help="Comment author")
    parser.add_argument("--body", default="", help="Comment text")
    parser.add_argument("--late", action="store_true", help="Mark comment as late_feedback")
    args = parser.parse_args()

    jdir = Path(args.journey)
    jdir.mkdir(parents=True, exist_ok=True)

    if args.init_sheets:
        ensure_workbooks(jdir)

    if args.add_comment and args.target_id and args.body:
        c = add_comment(
            jdir,
            level=args.level,
            target_id=args.target_id,
            body=args.body,
            fmt=args.fmt,
            author=args.author,
            target_rev=args.target_rev,
            late_feedback=args.late,
        )
        print("Added comment:", json.dumps(c, ensure_ascii=False))

    if args.cascade_from:
        res = cascade_from(jdir, args.cascade_from, args.targets)
        print("Cascade result:", json.dumps(res, ensure_ascii=False))

    stats = compute_stats(jdir)
    print("Workspace stats:", json.dumps(stats, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
