#!/usr/bin/env python3
"""Scaffold a self-contained web UI inside a journey: journeys/<slug>/ui/

Copies the app template from ./apps/training and the content schema from
../packages/content-schema, and points the UI at the journey's own export
(journeys/<slug>/dist/web/, written by `export_web.py --journey ...`).

Usage: python3 scripts/init_ui.py --journey ./journeys/<slug> [--force]
"""
import argparse, json, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APP, SCHEMA = ROOT / "apps" / "training", ROOT / "packages" / "content-schema" / "src" / "index.ts"
SKIP = shutil.ignore_patterns("node_modules", "dist", "package.json", "tsconfig.json", "vite.config.ts")

VITE = '''import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import path from "node:path";

// Content comes from this journey's own export: ../dist/web (run export_web.py --journey ...).
export default defineConfig({
  plugins: [react()],
  resolve: { alias: {
    "@content": path.resolve(__dirname, "../dist/web"),
    "@bulb/content-schema": path.resolve(__dirname, "src/schema/index.ts"),
  } },
  server: { fs: { allow: [path.resolve(__dirname, "..")] } },
});
'''


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--journey", required=True)
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    j = Path(a.journey)
    if not (j / "journey.yaml").exists():
        print(f"error: {j}/journey.yaml not found", file=sys.stderr); return 1
    if not APP.exists() or not SCHEMA.exists():
        print(f"error: UI template not found under {ROOT} (need apps/training and packages/content-schema)", file=sys.stderr); return 1
    ui = j / "ui"
    if ui.exists() and not a.force:
        print(f"ui/ already exists in {j}; use --force to overwrite"); return 0
    if ui.exists():
        shutil.rmtree(ui)
    shutil.copytree(APP, ui, ignore=SKIP)
    (ui / "src" / "schema").mkdir(parents=True, exist_ok=True)
    shutil.copy2(SCHEMA, ui / "src" / "schema" / "index.ts")

    pkg = json.loads((APP / "package.json").read_text())
    pkg["name"] = f"{j.resolve().name}-ui"
    pkg["dependencies"].pop("@bulb/content-schema", None)
    pkg["dependencies"]["zod"] = "^3.23.8"
    (ui / "package.json").write_text(json.dumps(pkg, indent=2) + "\n")
    ts = json.loads((APP / "tsconfig.json").read_text())
    ts["compilerOptions"]["baseUrl"] = "."
    ts["compilerOptions"]["paths"] = {"@bulb/content-schema": ["src/schema/index.ts"]}
    (ui / "tsconfig.json").write_text(json.dumps(ts, indent=2) + "\n")
    (ui / "vite.config.ts").write_text(VITE)
    (ui / "README.md").write_text(
        "# Journey UI\n\nSelf-contained copy of the Bulb web app for this journey.\n\n"
        "    python3 ../../../scripts/export_web.py --journey ..   # refresh content\n"
        "    npm install && npm run dev\n")
    print(f"created {ui}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
