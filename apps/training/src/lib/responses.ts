import { useEffect, useState } from "react";
import { useAuth } from "./auth";
import { supabase } from "./supabase";

export type Resp = { who: string; nodeId: string; event: string; payload: Record<string, unknown>; at: number };
export type Tally = { n: number; items: Record<string, Record<string, number>> };

const me = (() => { try { let v = sessionStorage.getItem("bulb:who"); if (!v) { v = Math.random().toString(36).slice(2); sessionStorage.setItem("bulb:who", v); } return v; } catch { return "anon"; } })();

/** Learner side: store one interaction event. Local mode tells the trainer window; with a backend it is a row in `responses`. */
export async function recordResponse(slug: string, sessionId: string | null, userId: string | null, nodeId: string, event: string, payload: Record<string, unknown>) {
  if (supabase) {
    if (!sessionId || !userId) return;
    await supabase.from("responses").insert({ session_id: sessionId, user_id: userId, node_id: nodeId, primitive_id: nodeId, event, payload });
    return;
  }
  const ch = new BroadcastChannel(`bulb:resp:${slug}`);
  ch.postMessage({ who: me, nodeId, event, payload, at: Date.now() } satisfies Resp);
  ch.close();
}

/** Trainer side: every response of the session, live. */
export function useResponses(slug: string, sessionId: string | null): Resp[] {
  const [all, setAll] = useState<Resp[]>([]);
  useEffect(() => {
    if (supabase) {
      if (!sessionId) { setAll([]); return; }
      let stop = false;
      void supabase.from("responses").select("user_id,node_id,event,payload,created_at").eq("session_id", sessionId).then(({ data }) => {
        if (!stop) setAll((data ?? []).map((r) => ({ who: r.user_id, nodeId: r.node_id, event: r.event, payload: r.payload, at: Date.parse(r.created_at) })));
      });
      const ch = supabase.channel(`resp:${sessionId}`).on("postgres_changes", { event: "INSERT", schema: "public", table: "responses", filter: `session_id=eq.${sessionId}` },
        (p) => { const r = p.new as Record<string, string>; setAll((a) => [...a, { who: r.user_id, nodeId: r.node_id, event: r.event, payload: r.payload as unknown as Record<string, unknown>, at: Date.parse(r.created_at) }]); }).subscribe();
      return () => { stop = true; void supabase!.removeChannel(ch); };
    }
    const ch = new BroadcastChannel(`bulb:resp:${slug}`);
    ch.onmessage = (e) => setAll((a) => [...a, e.data as Resp]);
    return () => ch.close();
  }, [slug, sessionId]);
  return all;
}

/** Group tally of the submitted answers on one node: share per option for every item. Latest submission per person counts. */
export function tallyNode(resps: Resp[], nodeId: string): Tally {
  const last = new Map<string, Resp>();
  for (const r of resps) if (r.nodeId === nodeId && r.event === "submitted") last.set(r.who, r);
  const items: Tally["items"] = {};
  for (const r of last.values()) {
    const ans = (r.payload.answers ?? {}) as Record<string, string>;
    for (const [id, v] of Object.entries(ans)) { const k = String(v); (items[id] ??= {})[k] = (items[id][k] ?? 0) + 1; }
  }
  return { n: last.size, items };
}

export const useUserId = () => useAuth().userId;
