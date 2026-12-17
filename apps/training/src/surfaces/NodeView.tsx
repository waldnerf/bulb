import { useEffect, useRef, useState } from "react";
import { createPortal } from "react-dom";
import { getGraphic, getNodeHtml, getPrimitive } from "../lib/pathway";
import { GraphicView } from "./Graphic";
import { PrimitiveView } from "./Primitive";

/** One screen as an attendee sees it: prose, live graphics, then the interaction widget. */
export function NodeView({ slug, nodeId, hasPrimitive, interactive = true }:
  { slug: string; nodeId: string; hasPrimitive: boolean; interactive?: boolean }) {
  const ref = useRef<HTMLDivElement>(null);
  const [slots, setSlots] = useState<HTMLElement[]>([]);
  const html = getNodeHtml(slug, nodeId);
  useEffect(() => { setSlots(ref.current ? Array.from(ref.current.querySelectorAll<HTMLElement>("[data-graphic]")) : []); }, [html]);
  const pr = hasPrimitive && interactive ? getPrimitive(slug, nodeId) : undefined;
  return (
    <div className="nodeview">
      <div ref={ref} className="prose" dangerouslySetInnerHTML={{ __html: html }} />
      {slots.map((el) => { const g = getGraphic(slug, el.dataset.graphic ?? ""); return g ? createPortal(<GraphicView graphic={g} />, el, g.id) : null; })}
      {pr && <PrimitiveView key={nodeId} primitive={pr} />}
    </div>
  );
}
