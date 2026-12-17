import { Md, useDeck } from "./shared";

/** Learner surface: attendee view only, mobile-first, self-paced. */
export default function Learner() {
  const { journey, session, screen, i, n, setI } = useDeck();
  if (!journey || !session) return <p className="page">Journey not found.</p>;
  return (
    <main className="page narrow">
      <h1>{session.title}</h1>
      {screen ? <div className="card"><Md>{screen.attendeeView}</Md></div> : <p>No screens yet.</p>}
      <div className="row">
        <button disabled={i === 0} onClick={() => setI((c) => c - 1)}>Back</button>
        <span>{i + 1}/{n}</span>
        <button disabled={i >= n - 1} onClick={() => setI((c) => c + 1)}>Next</button>
      </div>
    </main>
  );
}
