import { useCallback, useEffect, useRef, useState } from "react";

/** Live session state shared by the trainer, learner and display windows (one browser, phase 1; Supabase Realtime replaces the transport in phase 2). */
export type SessionState = {
  status: "idle" | "live" | "ended";
  nodeId: string;
  running: boolean;
  baseMs: number;          // elapsed on the current node before the timer last started
  since: number | null;    // timestamp the timer last started
  spent: Record<string, number>;
  revealed: string[];
};

export const initialState = (first: string): SessionState =>
  ({ status: "idle", nodeId: first, running: false, baseMs: 0, since: null, spent: {}, revealed: [] });

export const elapsedMs = (s: SessionState, now = Date.now()) => s.baseMs + (s.running && s.since ? now - s.since : 0);

const key = (slug: string) => `bulb:live:${slug}`;

export function useLive(slug: string, first: string) {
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

  return { state, commit };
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
  reveal: (id: string) => (s: SessionState): SessionState => s.revealed.includes(id) ? s : ({ ...s, revealed: [...s.revealed, id] }),
};

/** Learners announce themselves so the trainer sees a connected count. */
export function usePresence(slug: string, role: "learner" | "trainer"): number {
  const [count, setCount] = useState(0);
  useEffect(() => {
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
  }, [slug, role]);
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
