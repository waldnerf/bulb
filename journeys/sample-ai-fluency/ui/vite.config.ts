import { defineConfig } from "vite";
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
