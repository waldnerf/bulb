#!/usr/bin/env python3
"""Local ADDIE tracker server (stdlib only). Serves index.html and a small JSON API
over the journey folder. Binds to 127.0.0.1 only.

Usage: python3 journeys/<slug>/tracker/serve.py [--journey <dir>] [--port 8765]
"""
import argparse, json, re, sys, webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote

HERE = Path(__file__).resolve().parent


def find_scripts() -> Path:
    for p in [HERE, *HERE.parents]:
        if (p / "scripts" / "sync_addie.py").exists():
            return p / "scripts"
    sys.exit("error: scripts/sync_addie.py not found above the tracker folder")


sys.path.insert(0, str(find_scripts()))
import sync_addie as S  # noqa: E402

LEVELS = {"journey", "analysis", "design_option", "session", "topic", "screen_plan", "screen", "implement", "evaluate"}
FORMATS = {"quick_note", "excel_cell", "transcript_paste", "eval_flag", "persona_check", "freeform"}
CASCADES = {"analysis", "design", "topic", "screen_plan", "implement", "evaluate"}


def frontmatter(text: str) -> dict:
    m = re.match(r"^---\n(.*?)\n---", text, re.DOTALL)
    out = {}
    for line in (m.group(1).splitlines() if m else []):
        k, _, v = line.partition(":")
        if v.strip():
            out[k.strip()] = v.split("#")[0].strip().strip("\"'")
    return out


def build_state(j: Path) -> dict:
    addie = j / "addie"
    _, bp = S.load_rows_from_sheet(addie / "02_blueprint.xlsx", addie / "02_blueprint.csv", "Blueprint")
    _, sp = S.load_rows_from_sheet(addie / "03_screen_plan.xlsx", addie / "03_screen_plan.csv", "Screen_Plan")
    screens = {}
    for r in sp:
        sid = str(r.get("screen_id", "")).strip()
        if sid:
            screens[sid] = {"screen_id": sid, "session_id": str(r.get("session_id", "")), "topic_id": str(r.get("topic_id", "")),
                            "title": str(r.get("screen_title", "")), "interaction_type": str(r.get("interaction_type", "")),
                            "duration": r.get("screen_duration_min") or 0, "status": str(r.get("status", "draft")),
                            "upstream_state": str(r.get("upstream_state", ""))}
    for md in sorted((j / "modules").glob("**/screens/*.md")):
        fm = frontmatter(md.read_text(encoding="utf-8"))
        sid = fm.get("screen_id", md.stem)
        s = screens.setdefault(sid, {"screen_id": sid, "title": "", "upstream_state": ""})
        s.update({"session_id": fm.get("session_id", s.get("session_id", "")), "topic_id": fm.get("topic_id", s.get("topic_id", "")),
                  "interaction_type": fm.get("interaction_type", s.get("interaction_type", "")),
                  "duration": fm.get("screen_duration_min", s.get("duration", 0)), "status": fm.get("status", s.get("status", "draft")),
                  "rev": fm.get("content_rev", ""), "has_file": True})
        if fm.get("upstream_state"):
            s["upstream_state"] = fm["upstream_state"]
    topics, prims = {}, []
    for r in bp:
        tid = str(r.get("topic_id", "")).strip()
        if str(r.get("row_type", "")).strip() == "primitive" and tid:
            prims.append({"id": tid, "parent": str(r.get("parent_topic_id", "")), "primitive": str(r.get("primitive", "")),
                          "mode": str(r.get("primitive_mode", "")), "duration": r.get("primitive_duration_min") or 0,
                          "purpose": str(r.get("primitive_purpose", ""))})
            continue
        if tid:
            topics[tid] = {"topic_id": tid, "session_id": str(r.get("session_id", "")), "name": str(r.get("topic_name", "")),
                           "duration": r.get("topic_duration_min") or 0, "hands_on_type": str(r.get("hands_on_type", "")),
                           "status": str(r.get("status", "draft"))}
    for p in prims:
        if p["parent"] in topics:
            topics[p["parent"]].setdefault("primitives", []).append(p)
    for s in screens.values():
        if s.get("topic_id"):
            topics.setdefault(s["topic_id"], {"topic_id": s["topic_id"], "session_id": s.get("session_id", ""), "name": "", "duration": 0, "status": ""})
    meta = {}
    try:
        import yaml
        meta = yaml.safe_load((j / "journey.yaml").read_text(encoding="utf-8")) or {}
    except Exception:
        pass
    sessions = []
    for s in meta.get("sessions", []):
        sid = str(s["session_id"])
        sessions.append({"session_id": sid, "title": s.get("title", sid), "budget": s.get("session_budget_min", 0),
                         "break": s.get("suggested_break_min"),
                         "topics": [t for t in topics.values() if t["session_id"] == sid],
                         "screens": [x for x in screens.values() if x.get("session_id") == sid]})
    stale = [x["screen_id"] for x in screens.values() if x.get("status") in ("stale_upstream", "rework_late") or x.get("upstream_state") == "stale_upstream"]
    return {"title": meta.get("title", j.name), "slug": meta.get("slug", j.name), "owner": meta.get("owner", ""),
            "has_analysis": (addie / "01_analysis.md").exists(), "sessions": sessions, "stale": stale,
            "stats": S.compute_stats(j), "comments": S.read_jsonl(j / "reviews" / "comments.jsonl"),
            "versions": len(S.read_jsonl(j / "versions.jsonl")), "kb": build_kb(j)}


SCORE = {"full": 1.0, "partial": 0.5, "missing": 0.0}
KNOW_DIMS = ("facts", "evidence", "currency", "company_fit")


def build_kb(j: Path) -> dict:
    """KB coverage for the UI: kb/coverage.yaml plus the list of readable kb notes. Absent file -> empty."""
    kb = j / "kb"
    out = {"coverage": None, "notes": sorted(p.name for p in kb.glob("*.md")) if kb.exists() else []}
    f = kb / "coverage.yaml"
    if f.exists():
        try:
            import yaml
            cov = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
            for sid, s in (cov.get("sessions") or {}).items():
                vals = [SCORE[r.get(d, "missing")] for r in s.get("readiness", []) for d in KNOW_DIMS if r.get(d) in SCORE]
                s["readiness_pct"] = round(100 * sum(vals) / len(vals)) if vals else None
            out["coverage"] = cov
        except Exception as e:
            out["error"] = str(e)
    return out


def make_handler(j: Path, port: int):
    class H(BaseHTTPRequestHandler):
        def log_message(self, *a): pass

        def _send(self, code, body, ctype="application/json"):
            data = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode()
            self.send_response(code); self.send_header("Content-Type", ctype); self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store"); self.end_headers(); self.wfile.write(data)

        def _host_ok(self):
            return self.headers.get("Host", "") in (f"127.0.0.1:{port}", f"localhost:{port}")

        def do_GET(self):
            if not self._host_ok(): return self._send(403, {"error": "bad host"})
            if self.path in ("/", "/index.html"):
                return self._send(200, (HERE / "index.html").read_bytes(), "text/html; charset=utf-8")
            if self.path == "/api/state":
                return self._send(200, build_state(j))
            if self.path.startswith("/api/kb/"):
                name = unquote(self.path[len("/api/kb/"):].split("?")[0])
                if not re.fullmatch(r"[A-Za-z0-9_.-]+\.md", name) or ".." in name:
                    return self._send(400, {"error": "bad name"})
                f = j / "kb" / name
                if not f.is_file(): return self._send(404, {"error": "not found"})
                return self._send(200, {"name": name, "text": f.read_text(encoding="utf-8")})
            self._send(404, {"error": "not found"})

        def do_POST(self):
            if not self._host_ok(): return self._send(403, {"error": "bad host"})
            n = int(self.headers.get("Content-Length", 0))
            if n > 100_000: return self._send(413, {"error": "too large"})
            try: body = json.loads(self.rfile.read(n) or b"{}")
            except ValueError: return self._send(400, {"error": "bad json"})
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
                if src not in CASCADES: return self._send(400, {"error": "invalid source"})
                return self._send(200, S.cascade_from(j, src, [str(t) for t in body.get("targets", [])]))
            self._send(404, {"error": "not found"})
    return H


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--journey", default=str(HERE.parent))
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--no-open", action="store_true")
    a = ap.parse_args()
    j = Path(a.journey).resolve()
    if not (j / "journey.yaml").exists(): sys.exit(f"error: {j}/journey.yaml not found")
    srv = ThreadingHTTPServer(("127.0.0.1", a.port), make_handler(j, a.port))
    url = f"http://127.0.0.1:{a.port}/"
    print(f"Tracker for {j.name}: {url}  (Ctrl+C to stop)")
    if not a.no_open: webbrowser.open(url)
    try: srv.serve_forever()
    except KeyboardInterrupt: pass


if __name__ == "__main__":
    main()
