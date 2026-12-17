import { useEffect, useRef, useState } from "react";
import { createPortal } from "react-dom";
import { getGraphic, getNodeHtml, getPrimitive } from "../lib/pathway";
import { GraphicView } from "./Graphic";
import { Group, PrimitiveView } from "./Primitive";
import type { Tally } from "../lib/responses";

/** One screen as an attendee sees it: prose, live graphics, then the interaction widget. */
export function NodeView({ slug, nodeId, hasPrimitive, interactive = true, sessionId = null, tally }:
  { slug: string; nodeId: string; hasPrimitive: boolean; interactive?: boolean; sessionId?: string | null; tally?: Tally }) {
  const ref = useRef<HTMLDivElement>(null);
  const [slots, setSlots] = useState<HTMLElement[]>([]);
  const html = getNodeHtml(slug, nodeId);
  useEffect(() => { setSlots(ref.current ? Array.from(ref.current.querySelectorAll<HTMLElement>("[data-graphic]")) : []); }, [html]);
  const prim = hasPrimitive ? getPrimitive(slug, nodeId) : undefined;
  const pr = interactive ? prim : undefined;
  return (
    <div className="nodeview">
      <div ref={ref} className="prose" dangerouslySetInnerHTML={{ __html: html }} />
      {slots.map((el) => { const g = getGraphic(slug, el.dataset.graphic ?? ""); return g ? createPortal(<GraphicView graphic={g} />, el, g.id) : null; })}
      {!interactive && prim && tally && <section className="primitive"><Group p={prim} tally={tally} /></section>}
      {pr && <PrimitiveView key={nodeId} primitive={pr} slug={slug} nodeId={nodeId} sessionId={sessionId} tally={tally} />}
    </div>
  );
}
