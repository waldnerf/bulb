import { useCallback, useEffect, useRef, useState } from "react";
import { useAuth } from "./auth";
import { hasBackend, supabase } from "./supabase";
import type { Tally } from "./responses";

/** Live session state shared by the trainer, learner and display windows (one browser, phase 1; Supabase Realtime replaces the transport in phase 2). */
export type SessionState = {
  status: "idle" | "live" | "ended";
  nodeId: string;
  running: boolean;
  baseMs: number;          // elapsed on the current node before the timer last started
  since: number | null;    // timestamp the timer last started
  spent: Record<string, number>;
  revealed: string[];
  results: Record<string, Tally>;   // group tallies the trainer published with a reveal
};

export const initialState = (first: string): SessionState =>
  ({ status: "idle", nodeId: first, running: false, baseMs: 0, since: null, spent: {}, revealed: [], results: {} });

export const elapsedMs = (s: SessionState, now = Date.now()) => s.baseMs + (s.running && s.since ? now - s.since : 0);

const key = (slug: string) => `bulb:live:${slug}`;

export type Role = "trainer" | "learner";
type Live = { state: SessionState; commit: (f: (s: SessionState) => SessionState) => void; sessionId: string | null };

/** Same state, two transports: one browser without a backend, Supabase (session rows plus Realtime) with one. */
export function useLive(slug: string, first: string, role: Role = "learner"): Live {
  return hasBackend ? useRemoteLive(slug, first, role) : useLocalLive(slug, first);
}

function useLocalLive(slug: string, first: string): Live {
  const [state, setState] = useState<SessionState>(() => {
    try { const raw = localStorage.getItem(key(slug)); if (raw) return JSON.parse(raw) as SessionState; } catch { /* use initial */ }
    return initialState(first);
  });
  const ref = useRef(state);
  const bc = useRef<BroadcastChannel | null>(null);

  useEffect(() => {
    const ch = new BroadcastChannel(key(slug));
    bc.current = ch;
    ch.onmessage = (e) => { ref.current = e.data; setState(e.data); };
    const onStorage = (e: StorageEvent) => {
      if (e.key === key(slug) && e.newValue) { const n = JSON.parse(e.newValue) as SessionState; ref.current = n; setState(n); }
    };
    window.addEventListener("storage", onStorage);
    return () => { ch.close(); window.removeEventListener("storage", onStorage); };
  }, [slug]);

  /** Trainer only: apply a change, persist it for late joiners, push it to every window. */
  const commit = useCallback((f: (s: SessionState) => SessionState) => {
    const n = f(ref.current);
    ref.current = n;
    setState(n);
    localStorage.setItem(key(slug), JSON.stringify(n));
    bc.current?.postMessage(n);
  }, [slug]);

  return { state, commit, sessionId: null };
}

const leave = (s: SessionState): Record<string, number> => ({ ...s.spent, [s.nodeId]: (s.spent[s.nodeId] ?? 0) + elapsedMs(s) });

export const actions = {
  start: (s: SessionState): SessionState => ({ ...s, status: "live", running: true, since: Date.now(), baseMs: 0 }),
  end: (s: SessionState): SessionState => ({ ...s, status: "ended", spent: leave(s), running: false, since: null, baseMs: 0 }),
  reset: (first: string) => (): SessionState => initialState(first),
  goto: (id: string) => (s: SessionState): SessionState => id === s.nodeId ? s
    : ({ ...s, nodeId: id, spent: leave(s), baseMs: 0, since: s.running ? Date.now() : null }),
  pause: (s: SessionState): SessionState => s.running ? ({ ...s, running: false, baseMs: elapsedMs(s), since: null }) : s,
  resume: (s: SessionState): SessionState => s.running ? s : ({ ...s, running: true, since: Date.now() }),
  resetTimer: (s: SessionState): SessionState => ({ ...s, baseMs: 0, since: s.running ? Date.now() : null }),
  reveal: (id: string, tally: Tally) => (s: SessionState): SessionState =>
    ({ ...s, revealed: s.revealed.includes(id) ? s.revealed : [...s.revealed, id], results: { ...s.results, [id]: tally } }),
};

const fromRow = (r: Record<string, unknown>, status: SessionState["status"]): SessionState => ({
  status, nodeId: String(r.active_node_id), running: !!r.running, baseMs: Number(r.base_ms ?? 0),
  since: r.since ? Date.parse(String(r.since)) : null, spent: (r.spent as Record<string, number>) ?? {}, revealed: (r.revealed as string[]) ?? [], results: (r.results as Record<string, Tally>) ?? {},
});
const toRow = (s: SessionState) => ({
  active_node_id: s.nodeId, running: s.running, base_ms: Math.round(s.baseMs), since: s.since ? new Date(s.since).toISOString() : null,
  spent: s.spent, revealed: s.revealed, results: s.results, updated_at: new Date().toISOString(),
});

function useRemoteLive(slug: string, first: string, role: Role): Live {
  const { userId } = useAuth();
  const [state, setState] = useState<SessionState>(initialState(first));
  const [sessionId, setSessionId] = useState<string | null>(null);
  const ref = useRef(state);
  const sid = useRef<string | null>(null);
  const apply = (n: SessionState) => { ref.current = n; setState(n); };

  // Find the live session for this pathway (the trainer's own, or the one the learner is assigned to) and keep following it.
  useEffect(() => {
    if (!supabase || !userId) return;
    let stop = false;
    const find = async () => {
      let q = supabase!.from("sessions").select("id").eq("pathway_slug", slug).eq("status", "live").order("started_at", { ascending: false }).limit(1);
      if (role === "trainer") q = q.eq("trainer_id", userId);
      const { data } = await q.maybeSingle();
      if (stop) return;
      if (!data) {
        if (sid.current) { apply({ ...ref.current, status: "ended", running: false }); sid.current = null; setSessionId(null); }
        return;
      }
      if (data.id !== sid.current) { sid.current = data.id; setSessionId(data.id); }
      const { data: row } = await supabase!.from("session_state").select("*").eq("session_id", data.id).maybeSingle();
      if (row && !stop) apply(fromRow(row, "live"));
    };
    void find();
    const poll = setInterval(find, 4000);   // discovery and reconnect safety net
    return () => { stop = true; clearInterval(poll); };
  }, [slug, role, userId]);

  useEffect(() => {
    if (!supabase || !sessionId) return;
    const ch = supabase.channel(`state:${sessionId}`)
      .on("postgres_changes", { event: "*", schema: "public", table: "session_state", filter: `session_id=eq.${sessionId}` },
        (p) => { if (p.new && "active_node_id" in p.new) apply(fromRow(p.new as Record<string, unknown>, ref.current.status === "ended" ? "ended" : "live")); })
      .subscribe();
    return () => { void supabase!.removeChannel(ch); };
  }, [sessionId]);

  const commit = useCallback((f: (s: SessionState) => SessionState) => {
    if (!supabase || !userId) return;
    const old = ref.current, n = f(old);
    apply(n);
    void (async () => {
      if (old.status !== "live" && n.status === "live") {
        const { data } = await supabase!.from("sessions").insert({ pathway_slug: slug, trainer_id: userId }).select("id").single();
        if (!data) return;
        sid.current = data.id; setSessionId(data.id);
        await supabase!.from("session_state").insert({ session_id: data.id, ...toRow(n) });
      } else if (sid.current) {
        if (old.status === "live" && n.status !== "live") {
          await supabase!.from("sessions").update({ status: "ended", ended_at: new Date().toISOString() }).eq("id", sid.current);
        }
        await supabase!.from("session_state").update(toRow(n)).eq("session_id", sid.current);
        if (n.status === "idle") { sid.current = null; setSessionId(null); }
      }
    })();
  }, [slug, userId]);

  return { state, commit, sessionId };
}

/** Learners announce themselves so the trainer sees a connected count. */
export function usePresence(slug: string, role: "learner" | "trainer", sessionId: string | null = null): number {
  const [count, setCount] = useState(0);
  useEffect(() => {
    if (hasBackend) {
      if (!supabase || !sessionId) { setCount(0); return; }
      const ch = supabase.channel(`presence:${sessionId}`, { config: { presence: { key: Math.random().toString(36).slice(2) } } });
      ch.on("presence", { event: "sync" }, () => {
        const st = ch.presenceState() as Record<string, { role?: string }[]>;
        setCount(Object.values(st).filter((m) => m.some((x) => x.role === "learner")).length);
      }).subscribe(async (s) => { if (s === "SUBSCRIBED") await ch.track({ role }); });
      return () => { void supabase!.removeChannel(ch); };
    }
    const ch = new BroadcastChannel(`bulb:presence:${slug}`);
    const me = Math.random().toString(36).slice(2);
    const seen = new Map<string, number>();
    ch.onmessage = (e) => { seen.set(e.data, Date.now()); };
    const beat = () => { if (role === "learner") ch.postMessage(me); };
    const tick = () => {
      const cut = Date.now() - 12000;
      for (const [k, t] of seen) if (t < cut) seen.delete(k);
      setCount(seen.size);
    };
    beat();
    const a = setInterval(beat, 4000), b = setInterval(tick, 2000);
    return () => { clearInterval(a); clearInterval(b); ch.close(); };
  }, [slug, role, sessionId]);
  return count;
}

export const mmss = (ms: number) => {
  const t = Math.max(0, Math.floor(ms / 1000));
  return `${Math.floor(t / 60)}:${String(t % 60).padStart(2, "0")}`;
};

/** Re-render every second while the timer runs. */
export function useNow(active: boolean): number {
  const [now, setNow] = useState(Date.now());
  useEffect(() => { if (!active) return; const i = setInterval(() => setNow(Date.now()), 1000); return () => clearInterval(i); }, [active]);
  return now;
}
