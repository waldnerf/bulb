import { useState } from "react";
import { BlockView } from "./BlockView";
import { useSession } from "./useSession";

/** Learner surface: mobile first, self-paced, interactive blocks. */
export default function Learner() {
  const session = useSession();
  const [profile, setProfile] = useState(session?.profiles[0]?.id ?? "default");
  if (!session) return <p className="page">Session not found.</p>;
  return (
    <main className="page narrow">
      <h1>{session.title}</h1>
      <label>I am a:{" "}
        <select value={profile} onChange={(e) => setProfile(e.target.value)}>
          {session.profiles.map((p) => <option key={p.id} value={p.id}>{p.label}</option>)}
        </select>
      </label>
      {session.sections.map((s) => (
        <section key={s.id}>
          <h2>{s.title}</h2>
          {s.blocks.map((b, k) => <BlockView key={k} block={b} profile={profile} />)}
        </section>
      ))}
    </main>
  );
}
