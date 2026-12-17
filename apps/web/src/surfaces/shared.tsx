import { useState } from "react";
import { useParams } from "react-router-dom";
import ReactMarkdown from "react-markdown";
import type { Journey, Screen, Session } from "@bulb/content-schema";
import { getJourney } from "../lib/journeys";

export const Md = ({ children }: { children: string }) => <ReactMarkdown>{children}</ReactMarkdown>;

/** Resolves the journey from the URL and tracks the current session/screen. */
export function useDeck(): { journey?: Journey; session?: Session; screen?: Screen; i: number; n: number;
  setI: (f: (n: number) => number) => void; sessionId: string; setSessionId: (s: string) => void } {
  const journey = getJourney(useParams().slug);
  const [sessionId, setSessionId] = useState(journey?.sessions[0]?.sessionId ?? "");
  const [i, setIState] = useState(0);
  const session = journey?.sessions.find((s) => s.sessionId === sessionId);
  const n = session?.screens.length ?? 0;
  const setI = (f: (n: number) => number) => setIState((c) => Math.max(0, Math.min(n - 1, f(c))));
  return { journey, session, screen: session?.screens[i], i, n, setI, sessionId,
    setSessionId: (s) => { setSessionId(s); setIState(0); } };
}
