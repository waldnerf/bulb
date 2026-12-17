import { useState } from "react";
import type { Primitive } from "@bulb/content-schema";

type P<T extends Primitive["type"]> = Extract<Primitive, { type: T }>;
const Why = ({ ok, children }: { ok?: boolean; children: React.ReactNode }) => (
  <p className={`fb ${ok === undefined ? "" : ok ? "good" : "bad"}`} role="status">{children}</p>
);
const Choices = ({ options, value, onPick, disabled, name }: { options: (string | number)[]; value?: string; onPick: (v: string) => void; disabled?: boolean; name: string }) => (
  <div className="choices" role="radiogroup" aria-label={name}>
    {options.map((o) => <button key={String(o)} type="button" role="radio" aria-checked={value === String(o)} disabled={disabled}
      className={value === String(o) ? "on" : ""} onClick={() => onPick(String(o))}>{String(o)}</button>)}
  </div>
);

function Poll({ p }: { p: P<"diagnostic_poll"> }) {
  const [a, setA] = useState<Record<string, string>>({});
  const [done, setDone] = useState(false);
  return (
    <div>
      {p.items.map((it) => {
        const opts = it.kind === "true_false" ? ["True", "False"] : it.options ?? [];
        const key = it.key === "none" || it.key == null ? null : String(it.key);
        return (
          <div key={it.id} className="item"><p>{it.text}</p>
            <Choices name={it.text} options={opts} value={a[it.id]} onPick={(v) => setA({ ...a, [it.id]: v })} disabled={done} />
            {done && key && <Why ok={a[it.id]?.toLowerCase() === key.toLowerCase()}>Answer: {key}. {it.why}</Why>}
            {done && !key && it.why && <Why>{it.why}</Why>}
          </div>
        );
      })}
      {!done ? <button type="button" className="primary" disabled={p.items.some((i) => !a[i.id])} onClick={() => setDone(true)}>Submit</button>
        : <Why>{p.after_submit_text ?? "Submitted."}</Why>}
    </div>
  );
}

function Flaw({ p }: { p: P<"spot_the_flaw"> }) {
  const [v, setV] = useState<Record<string, string>>({});
  const [c, setC] = useState<Record<string, string>>({});
  const [o, setO] = useState<Record<string, string>>({});
  const [done, setDone] = useState(false);
  const scale = p.confidence ? Array.from({ length: p.confidence.scale[1] - p.confidence.scale[0] + 1 }, (_, i) => p.confidence!.scale[0] + i) : null;
  return (
    <div>
      <blockquote className="artifact">{p.artifact}</blockquote>
      {p.statements.map((s) => (
        <div key={s.id} className="item"><p>{s.text}</p>
          <Choices name={s.text} options={["Supported", "Unsupported"]} value={v[s.id]} onPick={(x) => setV({ ...v, [s.id]: x })} disabled={done} />
          {scale && <label>Confidence <Choices name="confidence" options={scale} value={c[s.id]} onPick={(x) => setC({ ...c, [s.id]: x })} disabled={done} /></label>}
          {done && <Why ok={v[s.id]?.toLowerCase() === s.verdict}>{s.verdict === "supported" ? "Supported" : "Unsupported"}. {s.why}</Why>}
        </div>
      ))}
      {p.omissions?.map((m) => (
        <div key={m.id} className="item"><p>{m.prompt}</p>
          <textarea value={o[m.id] ?? ""} onChange={(e) => setO({ ...o, [m.id]: e.target.value })} disabled={done} />
          {done && <Why>{m.key}</Why>}
        </div>
      ))}
      {!done && <button type="button" className="primary" disabled={p.statements.some((s) => !v[s.id])} onClick={() => setDone(true)}>Check</button>}
    </div>
  );
}

function Rank({ p }: { p: P<"compare_and_rank"> }) {
  const options = Array.from(new Set(p.items.map((i) => String(i.key))));
  const [a, setA] = useState<Record<string, string>>({});
  const [done, setDone] = useState(false);
  return (
    <div><p className="constraint">{p.constraint}</p>
      {p.items.map((it) => (
        <div key={it.id} className="item"><p>{it.text}</p>
          <Choices name={it.text} options={options} value={a[it.id]} onPick={(v) => setA({ ...a, [it.id]: v })} disabled={done} />
          {done && <Why ok={a[it.id] === String(it.key)}>{String(it.key)}. {it.why}</Why>}
        </div>
      ))}
      {!done && <button type="button" className="primary" disabled={p.items.some((i) => !a[i.id])} onClick={() => setDone(true)}>Check</button>}
    </div>
  );
}

function Rewrite({ p }: { p: P<"before_after_rewrite"> }) {
  const [text, setText] = useState("");
  const [shown, setShown] = useState(false);
  const [tick, setTick] = useState<Record<string, boolean>>({});
  return (
    <div><p className="draft"><b>Rough draft:</b> {p.rough_draft}</p>
      <textarea aria-label="Your rewrite" rows={6} value={text} onChange={(e) => setText(e.target.value)} />
      {!shown ? <button type="button" className="primary" disabled={!text.trim()} onClick={() => setShown(true)}>Compare with the model rewrite</button> : (
        <div><pre className="model">{p.model_rewrite}</pre>
          <ul className="checklist">{p.checklist.map((c) => (
            <li key={c.id}><label><input type="checkbox" checked={!!tick[c.id]} onChange={() => setTick({ ...tick, [c.id]: !tick[c.id] })} /> {c.text}</label>
              <small> {c.why}</small></li>))}</ul></div>
      )}
    </div>
  );
}

function Decision({ p }: { p: P<"decision_scenario"> }) {
  const [a, setA] = useState<Record<string, string>>({});
  const [done, setDone] = useState(false);
  const items = p.items ?? (p.options ?? []).map((o) => ({ id: o.id, text: o.text, choices: ["Choose"], key: null, consequence: o.consequence }));
  return (
    <div><p className="artifact">{p.situation}</p>
      {p.items ? items.map((it) => (
        <div key={it.id} className="item"><p>{it.text}</p>
          <Choices name={it.text} options={it.choices} value={a[it.id]} onPick={(v) => setA({ ...a, [it.id]: v })} disabled={done} />
          {done && <Why ok={it.key == null ? undefined : a[it.id] === String(it.key)}>{it.key != null && `Suggested: ${String(it.key)}. `}{it.consequence}</Why>}
        </div>
      )) : (
        <div className="item"><Choices name="decision" options={(p.options ?? []).map((o) => o.text)} value={a.pick} onPick={(v) => setA({ pick: v })} disabled={done} />
          {done && <Why>{p.options?.find((o) => o.text === a.pick)?.consequence}</Why>}</div>
      )}
      {!done && <button type="button" className="primary" disabled={p.items ? items.some((i) => !a[i.id]) : !a.pick} onClick={() => setDone(true)}>Decide</button>}
    </div>
  );
}

function Commit({ p }: { p: P<"commitment_card"> }) {
  const [h, setH] = useState(""); const [t, setT] = useState(""); const [done, setDone] = useState(false);
  return (
    <div className="card"><p><em>Example: {p.example}</em></p>
      <label>{p.habit_prompt}<input value={h} onChange={(e) => setH(e.target.value)} disabled={done} /></label>
      <label>{p.trigger_prompt}<input value={t} onChange={(e) => setT(e.target.value)} disabled={done} /></label>
      {!done ? <button type="button" className="primary" disabled={!h.trim() || !t.trim()} onClick={() => setDone(true)}>Save my commitment</button> : <Why>{p.after_submit_text ?? "Saved."}</Why>}
    </div>
  );
}

export function PrimitiveView({ primitive }: { primitive: Primitive }) {
  return (
    <section className="primitive" aria-label="Activity">
      {primitive.prompt && primitive.type !== "copy_prompt_sandbox" && <h3>{primitive.prompt}</h3>}
      {(() => {
        switch (primitive.type) {
          case "diagnostic_poll": return <Poll p={primitive} />;
          case "spot_the_flaw": return <Flaw p={primitive} />;
          case "compare_and_rank": return <Rank p={primitive} />;
          case "before_after_rewrite": return <Rewrite p={primitive} />;
          case "decision_scenario": return <Decision p={primitive} />;
          case "commitment_card": return <Commit p={primitive} />;
          default: return <p>This activity type is not available in the app yet.</p>;
        }
      })()}
    </section>
  );
}
