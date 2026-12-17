import { downloadMarkdown, padMarkdown, setPadBody, usePad } from "../lib/pad";

/** The learner's notes and commitments: autosaved, exported as Markdown, printable to PDF. */
export function Scratchpad({ title, slug, onClose }: { title: string; slug: string; onClose?: () => void }) {
  const pad = usePad();
  return (
    <aside className="drawer" aria-label="My notes">
      <div className="drawerhead"><h3>My notes</h3>{onClose && <button type="button" onClick={onClose}>Close</button>}</div>
      <textarea aria-label="Notes" placeholder="Write what you want to keep. It saves as you type." value={pad.body} onChange={(e) => setPadBody(e.target.value)} />
      {pad.commitments.length > 0 && (
        <div><h4>My commitments</h4>
          <ol>{pad.commitments.map((c) => <li key={c.at}><b>{c.habit}</b><br /><small>When: {c.trigger}</small></li>)}</ol></div>
      )}
      <div className="row">
        <button type="button" className="primary" onClick={() => downloadMarkdown(`${slug}-notes`, padMarkdown(title, pad))}>Download as Markdown</button>
        <button type="button" onClick={() => window.print()}>Print or save as PDF</button>
      </div>
      <div className="printable">
        <h1>{title}: my notes</h1>
        <pre>{pad.body}</pre>
        {pad.commitments.length > 0 && <><h2>My commitments</h2><ol>{pad.commitments.map((c) => <li key={c.at}><b>{c.habit}</b> (when: {c.trigger})</li>)}</ol></>}
      </div>
    </aside>
  );
}
