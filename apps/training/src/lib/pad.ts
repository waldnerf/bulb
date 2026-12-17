import { useSyncExternalStore } from "react";
import { supabase } from "./supabase";

export type Commitment = { habit: string; trigger: string; at: number };
export type Pad = { body: string; commitments: Commitment[] };

let ctx = { slug: "", sid: null as string | null, uid: null as string | null };
let pad: Pad = { body: "", commitments: [] };
let timer: ReturnType<typeof setTimeout> | undefined;
const subs = new Set<() => void>();
const emit = () => subs.forEach((f) => f());
const lsKey = () => `bulb:pad:${ctx.slug}:${ctx.sid ?? "local"}`;
const store = (p: Pad) => { try { localStorage.setItem(lsKey(), JSON.stringify(p)); } catch { /* storage full or blocked */ } };

/** Point the scratchpad at one learner in one session; loads what is saved locally, then what is saved in the account. */
export function bindPad(slug: string, sid: string | null, uid: string | null) {
  if (ctx.slug === slug && ctx.sid === sid && ctx.uid === uid) return;
  ctx = { slug, sid, uid };
  try { pad = JSON.parse(localStorage.getItem(lsKey()) ?? "") as Pad; } catch { pad = { body: "", commitments: [] }; }
  emit();
  if (supabase && sid && uid) {
    const at = { ...ctx };
    void supabase.from("scratchpads").select("body,commitments").eq("session_id", sid).eq("user_id", uid).maybeSingle().then(({ data }) => {
      if (data && at.sid === ctx.sid && !pad.body && pad.commitments.length === 0) { pad = { body: data.body, commitments: (data.commitments as Commitment[]) ?? [] }; store(pad); emit(); }
    });
  }
}

function save() {
  store(pad);
  clearTimeout(timer);
  timer = setTimeout(() => {
    if (supabase && ctx.sid && ctx.uid)
      void supabase.from("scratchpads").upsert({ session_id: ctx.sid, user_id: ctx.uid, body: pad.body, commitments: pad.commitments, updated_at: new Date().toISOString() });
  }, 800);
}

export const setPadBody = (body: string) => { pad = { ...pad, body }; save(); emit(); };
export const addCommitment = (habit: string, trigger: string) => { pad = { ...pad, commitments: [...pad.commitments, { habit, trigger, at: Date.now() }] }; save(); emit(); };
export const usePad = (): Pad => useSyncExternalStore((f) => { subs.add(f); return () => { subs.delete(f); }; }, () => pad);

export function padMarkdown(title: string, p: Pad, when = new Date()): string {
  const lines = [`# ${title}: my notes`, "", `Date: ${when.toISOString().slice(0, 10)}`, "", "## Notes", "", p.body.trim() || "(none)", ""];
  if (p.commitments.length) {
    lines.push("## My commitments", "");
    p.commitments.forEach((c, i) => lines.push(`${i + 1}. **Habit:** ${c.habit}  `, `   **Trigger:** ${c.trigger}`));
    lines.push("");
  }
  return lines.join("\n");
}

export function downloadMarkdown(name: string, text: string) {
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([text], { type: "text/markdown" }));
  a.download = `${name}.md`;
  a.click();
  URL.revokeObjectURL(a.href);
}
