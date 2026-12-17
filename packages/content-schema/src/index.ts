import { z } from "zod";

/**
 * Contract between the ADDIE pipeline (producer: scripts/export_web.py)
 * and the web app (consumer). Section fields are Markdown strings.
 */
export const ScreenSchema = z.object({
  screenId: z.string(),
  sessionId: z.string(),
  topicId: z.string(),
  interactionType: z.string(), // presentation, quiz, poll, scenario, ...
  durationMin: z.number(),
  status: z.string(), // draft | in_review | approved | rework_late | stale_upstream ...
  rev: z.string(),
  attendeeView: z.string(), // learner surface
  displayedElements: z.string(), // projector surface
  trainerNotes: z.string(), // trainer surface only
  facilitationCue: z.string(), // trainer surface only
});

export const SessionSchema = z.object({
  sessionId: z.string(),
  title: z.string(),
  budgetMin: z.number(),
  suggestedBreakMin: z.number().nullable(),
  screens: z.array(ScreenSchema),
});

export const JourneySchema = z.object({
  schemaVersion: z.literal(1),
  slug: z.string(),
  title: z.string(),
  audience: z.string(),
  sessions: z.array(SessionSchema),
});

export type Screen = z.infer<typeof ScreenSchema>;
export type Session = z.infer<typeof SessionSchema>;
export type Journey = z.infer<typeof JourneySchema>;

// ---------------------------------------------------------------------------
// Content package v2 (produced by scripts/publish_journey.py)
// apps/training/content/pathways/<slug>/{manifest.json,nodes,primitives,graphics}
// ---------------------------------------------------------------------------

const Id = z.string().min(1);

/** Interactive graphics. Rendered by the app as live components, never as SVG. */
const GraphicUnion = z.discriminatedUnion("kind", [
  z.object({
    kind: z.literal("diagram"),
    id: Id,
    alt: z.string().min(1),
    direction: z.enum(["LR", "TB"]),
    groups: z.array(z.object({ id: Id, label: z.string() })),
    nodes: z.array(z.object({ id: Id, label: z.string(), detail: z.string().nullable(), group: z.string().nullable() })).min(1),
    edges: z.array(z.object({ from: Id, to: Id, label: z.string().nullable() })),
  }),
  z.object({
    kind: z.literal("mock"),
    id: Id,
    alt: z.string().min(1),
    tag: z.string().nullable(),
    rows: z.array(z.object({ label: z.string(), text: z.string() })).min(1),
    callouts: z.array(z.object({ target: z.string(), note: z.string() })),
  }),
  z.object({
    kind: z.literal("bar_chart"),
    id: Id,
    alt: z.string().min(1),
    title: z.string(),
    x: z.array(z.string()).min(1),
    yLabel: z.string(),
    yMin: z.number(),
    yMax: z.number(),
    values: z.array(z.number()).min(1),
    schematic: z.boolean(),
  }),
  z.object({
    // Interactive token view: the app cuts the text with OpenAI's public o200k_base tokenizer in the browser.
    kind: z.literal("token_view"),
    id: Id,
    alt: z.string().min(1),
    tokenizer: z.string().min(1),
    sample: z.string().min(1),
    editable: z.boolean(),
    caption: z.string().nullable(),
  }),
  z.object({
    // Context window: blocks share one window. Sizes are an illustration, never measured values.
    kind: z.literal("context_window"),
    id: Id,
    alt: z.string().min(1),
    windowLabel: z.string().min(1),
    windowSize: z.number().positive(),
    answerReserve: z.number().nonnegative(),
    blocks: z.array(z.object({ id: Id, label: z.string(), tokens: z.number().positive(), on: z.boolean(), optional: z.boolean() })).min(1),
    caption: z.string().nullable(),
  }),
  z.object({
    kind: z.literal("figure_cards"),
    id: Id,
    alt: z.string().min(1),
    columns: z.array(z.string()).min(2),
    cards: z.array(z.record(z.string())).min(1),
  }),
]);

export const GraphicSchema = GraphicUnion.refine(
  (g) => g.kind !== "bar_chart" || (g.x.length === g.values.length && g.yMax > g.yMin),
  "bar_chart needs one value per label and yMax above yMin",
);

const Feedback = z.object({ mode: z.literal("authored") }).passthrough();
// senses, trainer_use and feedback are trainer-only and live in the private part, so they are optional here
const base = { screenId: Id, prompt: z.string().optional(), senses: z.string().optional(), trainer_use: z.string().optional(), feedback: Feedback.optional() };

const PrimitiveUnion = z.discriminatedUnion("type", [
  z.object({
    ...base, type: z.literal("diagnostic_poll"),
    items: z.array(z.object({ id: Id, text: z.string(), kind: z.enum(["rating", "true_false", "choice"]), options: z.array(z.union([z.string(), z.number()])).optional(), key: z.unknown(), why: z.string().optional() })).min(1),
    reveal: z.string(), anonymous: z.boolean(), after_submit_text: z.string().optional(),
  }).passthrough(),
  z.object({
    ...base, type: z.literal("decision_scenario"),
    situation: z.string(), rationale_prompt: z.string().optional(),
    options: z.array(z.object({ id: Id, text: z.string(), consequence: z.string().optional() })).optional(),
    items: z.array(z.object({ id: Id, text: z.string(), choices: z.array(z.string()).min(2), key: z.unknown(), consequence: z.string().optional() })).optional(),
  }).passthrough(),
  z.object({
    ...base, type: z.literal("spot_the_flaw"),
    artifact: z.string(),
    statements: z.array(z.object({ id: Id, text: z.string(), verdict: z.enum(["supported", "unsupported"]).optional(), why: z.string().optional() })).min(1),
    confidence: z.object({ scale: z.tuple([z.number(), z.number()]) }).optional(),
    omissions: z.array(z.object({ id: Id, prompt: z.string(), key: z.string().optional() })).optional(),
  }).passthrough(),
  z.object({
    ...base, type: z.literal("compare_and_rank"),
    constraint: z.string(), choices: z.array(z.string()).optional(),
    items: z.array(z.object({ id: Id, text: z.string(), key: z.unknown(), why: z.string().optional() })).min(2),
  }).passthrough(),
  z.object({
    ...base, type: z.literal("before_after_rewrite"),
    rough_draft: z.string(), model_rewrite: z.string().optional(),
    checklist: z.array(z.object({ id: Id, text: z.string(), why: z.string().optional() })).min(1),
  }).passthrough(),
  z.object({
    ...base, type: z.literal("commitment_card"),
    habit_prompt: z.string(), trigger_prompt: z.string(), example: z.string(), after_submit_text: z.string().optional(),
  }).passthrough(),
  z.object({
    ...base, type: z.literal("tradeoff_slider_or_toggles"),
    controls: z.array(z.object({ id: Id, label: z.string(), values: z.array(z.string()).min(2) })).min(1),
    outcomes: z.array(z.unknown()).min(1),
  }).passthrough(),
  z.object({
    ...base, type: z.literal("copy_prompt_sandbox"),
    prompt: z.string(), report_back: z.string(),
  }).passthrough(),
]);

export const PrimitiveSchema = PrimitiveUnion.refine(
  (p) => p.type !== "decision_scenario" || !!p.options?.length || !!p.items?.length,
  "decision_scenario needs options or items",
);

export const NodeSchema = z.object({
  id: Id, topicId: Id, navLabel: z.string().max(40), interactionType: z.string(), interactive: z.boolean(),
  durationMin: z.number().positive(), rev: z.string(), status: z.string(), layout: z.string(),
  graphics: z.array(Id), hasPrimitive: z.boolean(),
});

export const ManifestSchema = z.object({
  schemaVersion: z.literal(2), slug: Id, title: z.string(), audience: z.string(),
  sessions: z.array(z.object({
    id: Id, title: z.string(), budgetMin: z.number(),
    topics: z.array(z.object({ id: Id, title: z.string(), minutes: z.number() })),
    nodes: z.array(NodeSchema).min(1),
  })).min(1),
});

export type Graphic = z.infer<typeof GraphicSchema>;
export type Primitive = z.infer<typeof PrimitiveSchema>;
export type Manifest = z.infer<typeof ManifestSchema>;

// ---- Per-pathway theme tokens (PRD section 10): tokens only, never behaviour or layout ----
const Hex = z.string().regex(/^#[0-9a-fA-F]{6}$/, "use a 6-digit hex colour such as #0070f3");
export const FONT_FAMILIES = ["geist", "system", "serif"] as const;

export const ThemeSchema = z.object({
  colors: z.object({
    primary: Hex, accent: Hex, background: Hex, surface: Hex, text: Hex, success: Hex, warning: Hex, danger: Hex,
  }).partial().strict().optional(),
  font: z.enum(FONT_FAMILIES).optional(),
  scale: z.number().min(0.875).max(1.25).optional(),       // base text size multiplier
  radius: z.number().min(0).max(16).optional(),            // px, corner radius of controls; panels use twice this
  brand: z.object({ displayName: z.string().max(60).optional(), logo: z.string().regex(/^[\w.-]+\.(png|jpe?g|webp)$/).optional() }).strict().optional(),
}).strict();
export type Theme = z.infer<typeof ThemeSchema>;

export const DEFAULT_COLORS = {
  primary: "#171717", accent: "#0070f3", background: "#ffffff", surface: "#fafafa", text: "#171717",
  success: "#107d32", warning: "#9a6700", danger: "#d92d20",
};

const lum = (hex: string) => {
  const c = [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16) / 255).map((v) => (v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4));
  return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2];
};
export const contrast = (a: string, b: string) => { const [x, y] = [lum(a), lum(b)].sort((m, n) => n - m); return (x + 0.05) / (y + 0.05); };

/** Contrast problems of a theme (WCAG AA, 4.5 for text). A theme with any problem is rejected at build. */
export function themeProblems(theme: Theme): string[] {
  const c = { ...DEFAULT_COLORS, ...(theme.colors ?? {}) };
  const pairs: [string, string, string, number][] = [
    ["text", c.text, c.background, 4.5], ["text on surface", c.text, c.surface, 4.5],
    ["primary button text (white)", "#ffffff", c.primary, 4.5], ["accent on background", c.accent, c.background, 4.5],
    ["success on background", c.success, c.background, 4.5], ["warning on background", c.warning, c.background, 4.5],
    ["danger on background", c.danger, c.background, 4.5],
  ];
  return pairs.filter(([, f, b, min]) => contrast(f, b) < min).map(([n, f, b, min]) => `${n}: contrast ${contrast(f, b).toFixed(2)} is below ${min}`);
}
