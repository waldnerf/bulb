import { useParams } from "react-router-dom";
import { getLogo, useTheme } from "../lib/theme";
import { loadDeck, type Deck } from "../lib/deck";
import { useLive } from "../lib/session";
import { NodeView } from "./NodeView";

/** Projector view: the active screen at presentation size, read-only. */
export default function Display() {
  const { slug = "" } = useParams();
  const deck = loadDeck(slug);
  if (!deck) return <main className="page"><p>No published package for “{slug}”.</p></main>;
  return <DisplayView slug={slug} deck={deck} />;
}

function DisplayView({ slug, deck }: { slug: string; deck: Deck }) {
  const { p, all } = deck;
  const theme = useTheme(slug);
  const { state } = useLive(slug, all[0]?.id ?? "", "learner");
  const cur = all.find((n) => n.id === state.nodeId) ?? all[0];
  if (state.status !== "live") return <main className="display center"><h1>{p.title}</h1></main>;
  return <main className="display"><h1 className="sr">{cur.navLabel}</h1><NodeView key={cur.id} slug={slug} nodeId={cur.id} hasPrimitive={cur.hasPrimitive} interactive={false} tally={state.results[cur.id]} /></main>;
}
