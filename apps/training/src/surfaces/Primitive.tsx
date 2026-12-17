import { useEffect, useState } from "react";
import type { Primitive } from "@bulb/content-schema";
import { mergeKey, type Key } from "../lib/keys";
import { fetchKey } from "../lib/privateStore";
import { recordResponse, type Tally } from "../lib/responses";
import { useAuth } from "../lib/auth";
import { addCommitment } from "../lib/pad";

type Submit = (payload: Record<string, unknown>) => void;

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

function Poll({ p, onSubmit }: { p: P<"diagnostic_poll">; onSubmit: Submit }) {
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
      {!done ? <button type="button" className="primary" disabled={p.items.some((i) => !a[i.id])} onClick={() => { setDone(true); onSubmit({ answers: a }); }}>Submit</button>
        : <Why>{p.after_submit_text ?? "Submitted."}</Why>}
    </div>
  );
}

function Flaw({ p, onSubmit }: { p: P<"spot_the_flaw">; onSubmit: Submit }) {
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
      {!done && <button type="button" className="primary" disabled={p.statements.some((s) => !v[s.id])} onClick={() => { setDone(true); onSubmit({ answers: v, confidence: c, omissions: o }); }}>Check</button>}
    </div>
  );
}

function Rank({ p, onSubmit }: { p: P<"compare_and_rank">; onSubmit: Submit }) {
  const options = p.choices ?? Array.from(new Set(p.items.map((i) => String(i.key))));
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
      {!done && <button type="button" className="primary" disabled={p.items.some((i) => !a[i.id])} onClick={() => { setDone(true); onSubmit({ answers: a }); }}>Check</button>}
    </div>
  );
}

function Rewrite({ p, onSubmit }: { p: P<"before_after_rewrite">; onSubmit: Submit }) {
  const [text, setText] = useState("");
  const [shown, setShown] = useState(false);
  const [tick, setTick] = useState<Record<string, boolean>>({});
  return (
    <div><p className="draft"><b>Rough draft:</b> {p.rough_draft}</p>
      <textarea aria-label="Your rewrite" rows={6} value={text} onChange={(e) => setText(e.target.value)} />
      {!shown ? <button type="button" className="primary" disabled={!text.trim()} onClick={() => { setShown(true); onSubmit({ text }); }}>Compare with the model rewrite</button> : (
        <div><pre className="model">{p.model_rewrite}</pre>
          <ul className="checklist">{p.checklist.map((c) => (
            <li key={c.id}><label><input type="checkbox" checked={!!tick[c.id]} onChange={() => setTick({ ...tick, [c.id]: !tick[c.id] })} /> {c.text}</label>
              <small> {c.why}</small></li>))}</ul></div>
      )}
    </div>
  );
}

function Decision({ p, onSubmit }: { p: P<"decision_scenario">; onSubmit: Submit }) {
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
      {!done && <button type="button" className="primary" disabled={p.items ? items.some((i) => !a[i.id]) : !a.pick} onClick={() => { setDone(true); onSubmit({ answers: a }); }}>Decide</button>}
    </div>
  );
}

function Commit({ p, onSubmit }: { p: P<"commitment_card">; onSubmit: Submit }) {
  const [h, setH] = useState(""); const [t, setT] = useState(""); const [done, setDone] = useState(false);
  return (
    <div className="card"><p><em>Example: {p.example}</em></p>
      <label>{p.habit_prompt}<input value={h} onChange={(e) => setH(e.target.value)} disabled={done} /></label>
      <label>{p.trigger_prompt}<input value={t} onChange={(e) => setT(e.target.value)} disabled={done} /></label>
      {!done ? <button type="button" className="primary" disabled={!h.trim() || !t.trim()} onClick={() => { setDone(true); onSubmit({ habit: h, trigger: t }); addCommitment(h, t); }}>Save my commitment</button> : <Why>{p.after_submit_text ?? "Saved."}</Why>}
    </div>
  );
}

export function Group({ p, tally }: { p: Primitive; tally: Tally }) {
  const rows: { id: string; text: string }[] = ("items" in p && p.items ? p.items : "statements" in p ? p.statements : []) as { id: string; text: string }[];
  if (!tally.n || !rows.length) return null;
  return (
    <div className="group" aria-label="Group result">
      <h3>Group result <small>{tally.n} answered</small></h3>
      {rows.map((r) => {
        const c = tally.items[r.id] ?? {};
        return (
          <div key={r.id} className="item"><p>{r.text}</p>
            {Object.entries(c).sort((x, y) => y[1] - x[1]).map(([k, n]) => (
              <div key={k} className="bar2"><span>{k}</span><i style={{ width: `${Math.round((n / tally.n) * 100)}%` }} /><b>{Math.round((n / tally.n) * 100)}%</b></div>))}
          </div>
        );
      })}
    </div>
  );
}

export function PrimitiveView({ primitive, slug, nodeId, sessionId = null, tally }:
  { primitive: Primitive; slug: string; nodeId: string; sessionId?: string | null; tally?: Tally }) {
  const { userId } = useAuth();
  const [key, setKey] = useState<Key | null>(null);
  const [sent, setSent] = useState(false);
  const p = mergeKey(primitive, key);
  const onSubmit: Submit = (payload) => {
    setSent(true);
    void recordResponse(slug, sessionId, userId, nodeId, "submitted", payload).then(() => fetchKey(slug, nodeId, sessionId)).then(setKey);
  };
  // a reveal by the trainer releases the key to learners who have not answered yet
  useEffect(() => { if (tally && !sent) void fetchKey(slug, nodeId, sessionId).then(setKey); }, [tally, sent, slug, nodeId, sessionId]);
  return (
    <section className="primitive" aria-label="Activity">
      {p.prompt && p.type !== "copy_prompt_sandbox" && <h2>{p.prompt}</h2>}
      {(() => {
        switch (p.type) {
          case "diagnostic_poll": return <Poll p={p} onSubmit={onSubmit} />;
          case "spot_the_flaw": return <Flaw p={p} onSubmit={onSubmit} />;
          case "compare_and_rank": return <Rank p={p} onSubmit={onSubmit} />;
          case "before_after_rewrite": return <Rewrite p={p} onSubmit={onSubmit} />;
          case "decision_scenario": return <Decision p={p} onSubmit={onSubmit} />;
          case "commitment_card": return <Commit p={p} onSubmit={onSubmit} />;
          default: return <p>This activity type is not available in the app yet.</p>;
        }
      })()}
      {tally && <Group p={p} tally={tally} />}
    </section>
  );
}
