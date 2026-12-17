import { useEffect } from "react";
import { DEFAULT_COLORS, ThemeSchema, type Theme } from "@bulb/content-schema";

const themeFiles = import.meta.glob("@content/*/theme.json", { eager: true, import: "default" });
const logoFiles = import.meta.glob("@content/*/*.{png,jpg,jpeg,webp}", { eager: true, query: "?url", import: "default" }) as Record<string, string>;

const FONTS: Record<string, string> = {
  geist: '"Geist Variable", "Geist", system-ui, -apple-system, "Segoe UI", sans-serif',
  system: 'system-ui, -apple-system, "Segoe UI", Roboto, sans-serif',
  serif: 'Georgia, "Times New Roman", serif',
};

export function getTheme(slug?: string): Theme {
  const raw = Object.entries(themeFiles).find(([k]) => k.includes(`/${slug}/`))?.[1];
  const r = ThemeSchema.safeParse(raw ?? {});
  return r.success ? r.data : {};   // an invalid theme never reaches here: the build rejects it
}

export const getLogo = (slug: string | undefined, theme: Theme) =>
  theme.brand?.logo ? Object.entries(logoFiles).find(([k]) => k.includes(`/${slug}/`) && k.endsWith(`/${theme.brand!.logo}`))?.[1] : undefined;

/** Sets the pathway's tokens on the page for as long as one of its screens is open. Missing tokens keep the default. */
export function useTheme(slug?: string): Theme {
  const theme = getTheme(slug);
  useEffect(() => {
    const root = document.documentElement;
    const c = { ...DEFAULT_COLORS, ...(theme.colors ?? {}) };
    const set: Record<string, string> = {
      "--primary": c.primary, "--accent": c.accent, "--bg": c.background, "--bg-subtle": c.surface, "--text": c.text,
      "--ok": c.success, "--warn": c.warning, "--bad": c.danger,
    };
    if (theme.font) set["--sans"] = FONTS[theme.font];
    if (theme.radius !== undefined) { set["--radius"] = `${theme.radius}px`; set["--radius-lg"] = `${theme.radius * 2}px`; }
    if (theme.scale) set["--scale"] = String(theme.scale);
    Object.entries(set).forEach(([k, v]) => root.style.setProperty(k, v));
    return () => Object.keys(set).forEach((k) => root.style.removeProperty(k));
  }, [slug, theme]);
  return theme;
}
