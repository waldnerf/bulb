import { loadPrivate } from "./pathway";
import { supabase } from "./supabase";
import type { Key } from "./keys";

async function row(slug: string, nodeId: string, kind: string): Promise<unknown> {
  const { data } = await supabase!.from("content_private").select("body").eq("pathway_slug", slug).eq("node_id", nodeId).eq("kind", kind).maybeSingle();
  return data?.body ?? null;
}
const parse = (s: string | null) => (s ? (JSON.parse(s) as Key) : null);

/** Trainer notes (HTML). Trainers and admins only. */
export async function fetchTrainerHtml(slug: string, nodeId: string): Promise<string> {
  if (supabase) { const b = await row(slug, nodeId, "trainer_html"); return typeof b === "string" ? b : ""; }
  return (await loadPrivate(slug, `${nodeId}.trainer.html`)) ?? "";
}

/** What an interaction senses and what the trainer does with it. Trainers and admins only. */
export async function fetchTrainerInfo(slug: string, nodeId: string): Promise<{ senses?: string; trainer_use?: string } | null> {
  if (supabase) return (await row(slug, nodeId, "primitive_trainer")) as { senses?: string; trainer_use?: string } | null;
  return parse(await loadPrivate(slug, `${nodeId}.trainer.json`));
}

/** Answer key and feedback for one interaction. With a backend the database releases it only after the learner submitted or the trainer revealed. */
export async function fetchKey(slug: string, nodeId: string, sessionId: string | null): Promise<Key | null> {
  if (supabase) {
    if (!sessionId) return null;
    const { data } = await supabase.rpc("reveal_feedback", { sid: sessionId, nid: nodeId });
    return (data as Key | null) ?? null;
  }
  return parse(await loadPrivate(slug, `${nodeId}.key.json`));
}
