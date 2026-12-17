import { useEffect, useRef, useState } from "react";
import { createPortal } from "react-dom";
import { Link, useParams } from "react-router-dom";
import { getGraphic, getNodeHtml, getPathway, getPrimitive, getTrainerHtml } from "../lib/pathway";
import { PrimitiveView } from "./Primitive";
import { GraphicView } from "./Graphic";

/** Reads the published package: navigation panel built from the manifest, graphics hydrated as live components. */
export default function NodePreview() {
  const { slug, node } = useParams();
  const p = getPathway(slug);
  const ref = useRef<HTMLDivElement>(null);
  const [slots, setSlots] = useState<HTMLElement[]>([]);
  const [trainer, setTrainer] = useState(false);
  const all = p?.sessions.flatMap((s) => s.nodes) ?? [];
  const cur = all.find((n) => n.id === node) ?? all[0];
  const html = p && cur ? (trainer ? getTrainerHtml(p.slug, cur.id) : getNodeHtml(p.slug, cur.id)) : "";
  useEffect(() => { setSlots(ref.current ? Array.from(ref.current.querySelectorAll<HTMLElement>("[data-graphic]")) : []); }, [html]);
  if (!p || !cur) return <main className="page"><p>No published package. Run <code>python3 scripts/publish_journey.py</code>.</p></main>;
  return (
    <div className="preview">
      <nav className="navpanel" aria-label="Pathway">
        {p.sessions.map((s) => (
          <section key={s.id}><h3>{s.title}</h3>
            {s.topics.map((t) => (
              <div key={t.id}><h4>{t.title} <small>{t.minutes} min</small></h4>
                <ol>{s.nodes.filter((n) => n.topicId === t.id).map((n) => (
                  <li key={n.id}><Link className={n.id === cur.id ? "on" : ""} to={`/preview/${p.slug}/${n.id}`}>{n.navLabel} <small>{n.durationMin}m{n.interactive ? " · interactive" : ""}</small></Link></li>
                ))}</ol>
              </div>
            ))}
          </section>
        ))}
      </nav>
      <main className="stage">
        <button type="button" onClick={() => setTrainer(!trainer)}>{trainer ? "Show attendee view" : "Show trainer view"}</button>
        <div ref={ref} className="prose" dangerouslySetInnerHTML={{ __html: html }} />
        {!trainer && cur.hasPrimitive && (() => { const pr = getPrimitive(p.slug, cur.id); return pr ? <PrimitiveView key={cur.id} primitive={pr} /> : null; })()}
        {slots.map((el) => { const g = getGraphic(p.slug, el.dataset.graphic ?? ""); return g ? createPortal(<GraphicView graphic={g} />, el, g.id) : null; })}
      </main>
    </div>
  );
}
