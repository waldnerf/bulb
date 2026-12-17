import { useParams } from "react-router-dom";
import { loadDeck, type Deck } from "../lib/deck";
import { useLive, usePresence } from "../lib/session";
import { NodeView } from "./NodeView";

/** Attendee screen: follows the trainer's active screen. */
export default function Learner() {
  const { slug = "" } = useParams();
  const deck = loadDeck(slug);
  if (!deck) return <main className="page"><p>No published package for “{slug}”.</p></main>;
  return <LearnerView slug={slug} deck={deck} />;
}

function LearnerView({ slug, deck }: { slug: string; deck: Deck }) {
  const { p, all, sessionOf, topicOf } = deck;
  const { state, sessionId } = useLive(slug, all[0]?.id ?? "", "learner");
  usePresence(slug, "learner", sessionId);
  const cur = all.find((n) => n.id === state.nodeId) ?? all[0];
  if (state.status === "idle") return <main className="page narrow center"><h1>{p.title}</h1><p>Waiting for the trainer to start the session.</p></main>;
  if (state.status === "ended") return <main className="page narrow center"><h1>Session ended</h1><p>Thank you for taking part.</p></main>;
  const i = all.indexOf(cur) + 1;
  return (
    <div className="learner">
      <header className="lhead"><span>{p.title} › {sessionOf(cur.id)} › {topicOf(cur.id)}</span><span>Screen {i} of {all.length} · {cur.durationMin} min</span></header>
      <main className="lbody"><NodeView key={cur.id} slug={slug} nodeId={cur.id} hasPrimitive={cur.hasPrimitive} sessionId={sessionId} tally={state.results[cur.id]} /></main>
      <footer className="lfoot"><span>Connected to the trainer (this browser)</span></footer>
    </div>
  );
}
