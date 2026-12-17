import { useState } from "react";
import type { Graphic } from "@bulb/content-schema";

type Of<K extends Graphic["kind"]> = Extract<Graphic, { kind: K }>;

/** Diagram: nodes are buttons. Selecting one shows its detail and dims everything it is not connected to. */
function Diagram({ g }: { g: Of<"diagram"> }) {
  const [sel, setSel] = useState<string | null>(null);
  const linked = new Set<string>(sel ? [sel] : []);
  g.edges.forEach((e) => { if (e.from === sel) linked.add(e.to); if (e.to === sel) linked.add(e.from); });
  const byGroup = (gid: string | null) => g.nodes.filter((n) => n.group === gid);
  const cell = (n: Of<"diagram">["nodes"][number]) => (
    <button key={n.id} type="button" className={`gnode${sel === n.id ? " on" : ""}${sel && !linked.has(n.id) ? " dim" : ""}`}
      aria-pressed={sel === n.id} onClick={() => setSel(sel === n.id ? null : n.id)}>
      <strong>{n.label}</strong>
    </button>
  );
  const arrows = (from: string) => g.edges.filter((e) => e.from === from);
  const picked = g.nodes.find((n) => n.id === sel);
  return (
    <div className={`gdiagram ${g.direction === "TB" ? "tb" : "lr"}`}>
      {g.groups.length === 0 ? (
        <div className="grow">
          {g.nodes.map((n) => (
            <span key={n.id} className="gstep">{cell(n)}
              {arrows(n.id).map((e) => <span key={e.to} className={`garrow${e.label ? " back" : ""}`}>{e.label ? `↩ ${e.label}` : "→"}</span>)}
            </span>
          ))}
        </div>
      ) : (
        <div className="ggroups">{g.groups.map((gr) => (
          <fieldset key={gr.id}><legend>{gr.label}</legend>{byGroup(gr.id).map(cell)}</fieldset>
        ))}</div>
      )}
      <p className="gdetail" aria-live="polite">{picked ? (picked.detail ?? (g.edges.filter((e) => e.from === picked.id).map((e) => `${e.label ?? "Leads to"}: ${g.nodes.find((n) => n.id === e.to)?.label}`).join(". ") || picked.label)) : "Select a part to see its role."}</p>
    </div>
  );
}

/** Mock conversation: callout targets are highlighted; each can be toggled to show its note. */
function Mock({ g }: { g: Of<"mock"> }) {
  const [open, setOpen] = useState<Record<string, boolean>>({});
  const mark = (text: string) => {
    let parts: (string | JSX.Element)[] = [text];
    g.callouts.forEach((c) => {
      parts = parts.flatMap((p) => typeof p !== "string" ? [p] : p.split(c.target).flatMap((s, i, a) =>
        i < a.length - 1 ? [s, <button key={c.target + i} type="button" className="gcall" aria-expanded={!!open[c.target]}
          onClick={() => setOpen({ ...open, [c.target]: !open[c.target] })}>{c.target}</button>] : [s]));
    });
    return parts;
  };
  return (
    <div className="gmock">
      {g.tag && <span className="gtag">{g.tag}</span>}
      {g.rows.map((r) => <div key={r.label} className="grow2"><b>{r.label}</b><span>{mark(r.text)}</span></div>)}
      {g.callouts.filter((c) => open[c.target]).map((c) => <p key={c.target} className="gnote"><b>{c.target}:</b> {c.note}</p>)}
    </div>
  );
}

/** Figure cards: tap or focus a card to reveal where the figure comes from. */
function Cards({ g }: { g: Of<"figure_cards"> }) {
  const [sel, setSel] = useState<number | null>(null);
  const [head, ...rest] = g.columns;
  return (
    <div className="gcards">
      {g.cards.map((c, i) => (
        <button key={i} type="button" className={`gcard${sel === i ? " on" : ""}`} aria-expanded={sel === i} onClick={() => setSel(sel === i ? null : i)}>
          <span className="gbig">{c[head]}</span>
          <span>{c[rest[0]]}</span>
          {sel === i && rest.slice(1).map((k) => <em key={k}>{k}: {c[k]}</em>)}
        </button>
      ))}
    </div>
  );
}

export function GraphicView({ graphic }: { graphic: Graphic }) {
  switch (graphic.kind) {
    case "diagram": return <Diagram g={graphic} />;
    case "mock": return <Mock g={graphic} />;
    case "figure_cards": return <Cards g={graphic} />;
  }
}
