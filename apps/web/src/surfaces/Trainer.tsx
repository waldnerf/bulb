import { useState } from "react";
import { BlockView } from "./BlockView";
import { useSession } from "./useSession";

/** Trainer surface: full controls, timings, private notes. Desktop/tablet first. */
export default function Trainer() {
  const session = useSession();
  const [i, setI] = useState(0);
  const [profile, setProfile] = useState("default");
  if (!session) return <p className="page">Session not found.</p>;
  const sec = session.sections[i];
  return (
    <main className="page">
      <h1>{session.title} · Trainer</h1>
      <label>Audience profile:{" "}
        <select value={profile} onChange={(e) => setProfile(e.target.value)}>
          <option value="default">Default</option>
          {session.profiles.map((p) => <option key={p.id} value={p.id}>{p.label}</option>)}
        </select>
      </label>
      <h2>{i + 1}/{session.sections.length} · {sec.title} {sec.durationMin && `(${sec.durationMin} min)`}</h2>
      {sec.trainerNotes && <aside className="notes"><strong>Notes:</strong> {sec.trainerNotes}</aside>}
      {sec.blocks.map((b, k) => <BlockView key={k} block={b} profile={profile} />)}
      <div className="row">
        <button disabled={i === 0} onClick={() => setI(i - 1)}>Prev</button>
        <button disabled={i === session.sections.length - 1} onClick={() => setI(i + 1)}>Next</button>
      </div>
    </main>
  );
}
