import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import path from "node:path";

export default defineConfig({
  plugins: [react()],
  resolve: { alias: { "@private": path.resolve(__dirname, process.env.BULB_PRIVATE_DIR ?? "./content-private"), "@content": path.resolve(__dirname, process.env.BULB_CONTENT_DIR ?? "./content/pathways") } },
  server: { fs: { allow: ["../.."] } },
});
