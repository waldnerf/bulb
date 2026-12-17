#!/usr/bin/env python3
"""Export ADDIE journeys to the web-app contract: apps/training/content/pathways/<slug>.json (legacy demo format).

Usage: python3 scripts/export_web.py [--journey ./journeys/<slug>]   (one journey -> its dist/web/)
       python3 scripts/export_web.py [--journeys ./journeys] [--out ./apps/training/content/pathways]   (all -> shared app)
Contract is defined in packages/content-schema (JourneySchema).
"""
import argparse, json, re
from pathlib import Path
import yaml

SECTIONS = {
    "Attendee View": "attendeeView",
    "Displayed Elements": "displayedElements",
    "Trainer Notes": "trainerNotes",
    "Facilitation Cue": "facilitationCue",
}


def parse_screen(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.DOTALL)
    meta, body = (yaml.safe_load(m.group(1)) or {}, m.group(2)) if m else ({}, text)
    out = {
        "screenId": str(meta.get("screen_id", path.stem)),
        "sessionId": str(meta.get("session_id", "")),
        "topicId": str(meta.get("topic_id", "")),
        "interactionType": str(meta.get("interaction_type", "presentation")),
        "durationMin": float(meta.get("screen_duration_min") or 0),
        "status": str(meta.get("status", "draft")),
        "rev": str(meta.get("content_rev", "v1")),
        **{v: "" for v in SECTIONS.values()},
    }
    for head, content in re.findall(r"^## (.+?)\n(.*?)(?=^## |\Z)", body, re.DOTALL | re.MULTILINE):
        if head.strip() in SECTIONS:
            out[SECTIONS[head.strip()]] = content.strip()
    return out


def export(journey: Path) -> dict:
    meta = yaml.safe_load((journey / "journey.yaml").read_text(encoding="utf-8"))
    sessions = []
    for s in meta.get("sessions", []):
        sid = str(s["session_id"])
        screens = [parse_screen(p) for p in sorted((journey / "modules" / sid / "screens").glob("*.md"))]
        sessions.append({
            "sessionId": sid,
            "title": str(s.get("title", sid)),
            "budgetMin": float(s.get("session_budget_min") or 0),
            "suggestedBreakMin": s.get("suggested_break_min") if isinstance(s.get("suggested_break_min"), (int, float)) else None,
            "screens": screens,
        })
    return {
        "schemaVersion": 1,
        "slug": str(meta["slug"]),
        "title": str(meta["title"]),
        "audience": str(meta.get("audience", "")),
        "sessions": sessions,
    }


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--journeys", default="./journeys")
    ap.add_argument("--out", default="./apps/training/content/pathways")
    ap.add_argument("--journey", help="Export one journey dir to <journey>/dist/web/ (feeds its own ui/)")
    a = ap.parse_args()
    if a.journey:
        jdirs, out = [Path(a.journey)], Path(a.journey) / "dist" / "web"
    else:
        jdirs = sorted(p for p in Path(a.journeys).iterdir() if (p / "journey.yaml").exists())
        out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    for j in jdirs:
        data = export(j)
        (out / f"{data['slug']}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"exported {data['slug']}: {sum(len(s['screens']) for s in data['sessions'])} screens")
