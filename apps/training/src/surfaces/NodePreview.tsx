import { useState } from "react";
import { useParams } from "react-router-dom";
import { getTrainerHtml } from "../lib/pathway";
import { loadDeck } from "../lib/deck";
import { NavPanel } from "./NavPanel";
import { NodeView } from "./NodeView";

/** Authoring preview: any screen of a package, attendee or trainer view, no session needed. */
export default function NodePreview() {
  const { slug = "", node } = useParams();
  const deck = loadDeck(slug);
  const [trainer, setTrainer] = useState(false);
  if (!deck) return <main className="page"><p>No published package. Run <code>python3 scripts/publish_journey.py</code>.</p></main>;
  const cur = deck.all.find((n) => n.id === node) ?? deck.all[0];
  return (
    <div className="preview">
      <NavPanel p={deck.p} curId={cur.id} href={(id) => `/preview/${slug}/${id}`} />
      <main className="stage">
        <button type="button" onClick={() => setTrainer(!trainer)}>{trainer ? "Show attendee view" : "Show trainer view"}</button>
        {trainer
          ? <div className="prose" dangerouslySetInnerHTML={{ __html: getTrainerHtml(slug, cur.id) }} />
          : <NodeView key={cur.id} slug={slug} nodeId={cur.id} hasPrimitive={cur.hasPrimitive} />}
      </main>
    </div>
  );
}
