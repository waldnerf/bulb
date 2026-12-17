import { useEffect, useMemo, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { getLogo, useTheme } from "../lib/theme";
import { loadDeck, type Deck } from "../lib/deck";
import { getPrimitive } from "../lib/pathway";
import { fetchTrainerHtml, fetchTrainerInfo } from "../lib/privateStore";
import { tallyNode, useResponses } from "../lib/responses";
import { actions, elapsedMs, mmss, useLive, useNow, usePresence } from "../lib/session";
import { parseCues, splitTrainer } from "../lib/trainerPanes";
import { NavPanel } from "./NavPanel";
import { NodeView } from "./NodeView";
import { Group } from "./Primitive";

const TABS = [["script", "Script"], ["engagement kpis", "Engagement KPIs"], ["deep dive", "Deep dive"], ["trainer screen", "Trainer screen"], ["facilitation cue", "Facilitation cue"], ["sources and checks", "Sources"]] as const;

/** Trainer cockpit: navigation panel, timer, stage preview with controls, script, KPIs, deep dive. */
export default function Trainer() {
  const { slug = "" } = useParams();
  const deck = loadDeck(slug);
  if (!deck) return <main className="page"><p>No published package for “{slug}”.</p></main>;
  return <TrainerView slug={slug} deck={deck} />;
}

function TrainerView({ slug, deck }: { slug: string; deck: Deck }) {
  const { p, all } = deck;
  const theme = useTheme(slug);
  const first = all[0]?.id ?? "";
  const { state, commit, sessionId } = useLive(slug, first, "trainer");
  const connected = usePresence(slug, "trainer", sessionId);
  const now = useNow(state.running);
  const [tab, setTab] = useState<(typeof TABS)[number][0]>("script");
  const idx = Math.max(0, all.findIndex((n) => n.id === state.nodeId));
  const cur = all[idx];
  const [notes, setNotes] = useState("");
  const [info, setInfo] = useState<{ senses?: string; trainer_use?: string } | null>(null);
  useEffect(() => { setNotes(""); setInfo(null); void fetchTrainerHtml(slug, cur.id).then(setNotes); if (cur.hasPrimitive) void fetchTrainerInfo(slug, cur.id).then(setInfo); }, [slug, cur.id, cur.hasPrimitive]);
  const panes = useMemo(() => splitTrainer(notes), [notes]);
  const resps = useResponses(slug, sessionId);
  const tally = useMemo(() => tallyNode(resps, cur.id), [resps, cur.id]);
  const prim = cur.hasPrimitive ? getPrimitive(slug, cur.id) : undefined;
  const cues = useMemo(() => parseCues(panes["script"] ?? ""), [panes]);
  const el = elapsedMs(state, now);
  const sec = el / 1000;
  const activeCue = cues.reduce((a, c, k) => (c.at <= sec ? k : a), -1);
  const live = state.status === "live";
  const go = (k: number) => commit(actions.goto(all[Math.max(0, Math.min(all.length - 1, k))].id));
  const over = el / 60000 > cur.durationMin;

  return (
    <div className="cockpit">
      <NavPanel p={p} curId={cur.id} onSelect={(id) => commit(actions.goto(id))} spent={{ ...state.spent, [cur.id]: (state.spent[cur.id] ?? 0) + el }} />
      <main className="cstage">
        <h1 className="sr">Trainer cockpit: {p.title}</h1>
        <div className="bar">
          <strong>{state.status === "idle" ? "Not started" : state.status === "live" ? "Live" : "Ended"}</strong>
          <span>{connected} connected</span>
          <span className={over ? "over" : ""}>Screen {mmss(el)} / {cur.durationMin}:00</span>
          {state.status !== "live"
            ? <button type="button" className="primary" onClick={() => commit(actions.start)}>{state.status === "ended" ? "Restart" : "Start session"}</button>
            : <button type="button" onClick={() => commit(actions.end)}>End session</button>}
          {live && (state.running ? <button type="button" onClick={() => commit(actions.pause)}>Pause</button> : <button type="button" onClick={() => commit(actions.resume)}>Resume</button>)}
          {live && <button type="button" onClick={() => commit(actions.resetTimer)}>Reset timer</button>}
          <button type="button" onClick={() => commit(actions.reset(first))}>New session</button>
        </div>
        <div className="bar">
          <button type="button" disabled={idx === 0} onClick={() => go(idx - 1)}>Previous</button>
          <span>Screen {idx + 1} of {all.length}</span>
          <button type="button" disabled={idx === all.length - 1} onClick={() => go(idx + 1)}>Next</button>
          {cur.hasPrimitive && <button type="button" disabled={!live} onClick={() => commit(actions.reveal(cur.id, tally))}>{state.revealed.includes(cur.id) ? "Update shown results" : "Reveal results"}</button>}
          <span className="links"><Link to={`/display/${slug}`} target="_blank">Stage display</Link> · <Link to={`/learner/${slug}`} target="_blank">Learner screen</Link></span>
        </div>
        <section className="mirror" aria-label="Stage preview"><NodeView key={cur.id} slug={slug} nodeId={cur.id} hasPrimitive={cur.hasPrimitive} interactive={false} tally={state.results[cur.id]} /></section>
      </main>
      <aside className="cnotes">
        <div className="tabs" role="tablist">{TABS.map(([k, l]) => <button key={k} role="tab" aria-selected={tab === k} className={tab === k ? "on" : ""} onClick={() => setTab(k)}>{l}</button>)}</div>
        {tab === "script" && cues.length > 0
          ? <ol className="cues">{cues.map((c, k) => <li key={k} className={k === activeCue ? "now" : k < activeCue ? "done" : ""}><b>{mmss(c.at * 1000)}</b> {c.text}</li>)}</ol>
          : <div className="prose" dangerouslySetInnerHTML={{ __html: panes[tab] ?? "<p>Nothing written for this screen.</p>" }} />}
        {tab === "engagement kpis" && cur.hasPrimitive && (
          <div className="kpis">
            <p><b>{tally.n}</b> of <b>{connected}</b> connected have submitted{connected > 0 ? ` (${Math.round((tally.n / connected) * 100)}%)` : ""}.</p>
            {prim && <Group p={prim} tally={tally} />}
            {info?.senses && <p className="note"><b>Senses:</b> {info.senses}</p>}
            {info?.trainer_use && <p className="note"><b>Trainer use:</b> {info.trainer_use}</p>}
          </div>)}
      </aside>
    </div>
  );
}
