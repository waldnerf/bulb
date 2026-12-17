import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import { fetchTrainerHtml } from "../lib/privateStore";
import { useTheme } from "../lib/theme";
import { loadDeck } from "../lib/deck";
import { NavPanel } from "./NavPanel";
import { NodeView } from "./NodeView";

/** Authoring preview: any screen of a package, attendee or trainer view, no session needed. */
export default function NodePreview() {
  const { slug = "", node } = useParams();
  const deck = loadDeck(slug);
  useTheme(slug);
  const [trainer, setTrainer] = useState(false);
  const [notes, setNotes] = useState("");
  const nid = deck?.all.find((n) => n.id === node)?.id ?? deck?.all[0]?.id;
  useEffect(() => { if (trainer && nid) void fetchTrainerHtml(slug, nid).then(setNotes); }, [trainer, nid, slug]);
  if (!deck) return <main className="page"><p>No published package. Run <code>python3 scripts/publish_journey.py</code>.</p></main>;
  const cur = deck.all.find((n) => n.id === node) ?? deck.all[0];
  return (
    <div className="preview">
      <NavPanel p={deck.p} curId={cur.id} href={(id) => `/preview/${slug}/${id}`} />
      <main className="stage">
        <h1 className="sr">{cur.navLabel}</h1>
        <button type="button" onClick={() => setTrainer(!trainer)}>{trainer ? "Show attendee view" : "Show trainer view"}</button>
        {trainer
          ? <div className="prose" dangerouslySetInnerHTML={{ __html: notes || "<p>No trainer notes found. Run the publisher to create them.</p>" }} />
          : <NodeView key={cur.id} slug={slug} nodeId={cur.id} hasPrimitive={cur.hasPrimitive} />}
      </main>
    </div>
  );
}
