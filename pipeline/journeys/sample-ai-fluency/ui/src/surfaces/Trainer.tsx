import { Md, useDeck } from "./shared";

/** Trainer surface: everything, including private notes and facilitation cues. */
export default function Trainer() {
  const { journey, session, screen, i, n, setI, sessionId, setSessionId } = useDeck();
  if (!journey || !session) return <p className="page">Journey not found.</p>;
  const total = session.screens.reduce((a, s) => a + s.durationMin, 0);
  return (
    <main className="page">
      <h1>{journey.title} · Trainer</h1>
      <select value={sessionId} onChange={(e) => setSessionId(e.target.value)}>
        {journey.sessions.map((s) => <option key={s.sessionId} value={s.sessionId}>{s.sessionId} – {s.title}</option>)}
      </select>
      <p>Planned {total} / {session.budgetMin} min{session.suggestedBreakMin ? ` · suggested break ${session.suggestedBreakMin} min` : ""}</p>
      {screen ? (
        <>
          <h2>{screen.screenId} ({i + 1}/{n}) · {screen.interactionType} · {screen.durationMin} min · <em>{screen.status}</em></h2>
          <div className="card"><h3>Attendee view</h3><Md>{screen.attendeeView}</Md></div>
          <div className="card"><h3>Displayed elements</h3><Md>{screen.displayedElements}</Md></div>
          <aside className="notes"><h3>Trainer notes</h3><Md>{screen.trainerNotes}</Md></aside>
          <aside className="notes"><h3>Facilitation cue</h3><Md>{screen.facilitationCue}</Md></aside>
        </>
      ) : <p>No screens yet.</p>}
      <div className="row">
        <button disabled={i === 0} onClick={() => setI((c) => c - 1)}>Prev</button>
        <button disabled={i >= n - 1} onClick={() => setI((c) => c + 1)}>Next</button>
      </div>
    </main>
  );
}
