import { useEffect, useState } from "react";
import { BlockView } from "./BlockView";
import { useSession } from "./useSession";

/** Display surface: projector/big-screen, large type, arrow-key navigation, no trainer notes. */
export default function Display() {
  const session = useSession();
  const [i, setI] = useState(0);
  useEffect(() => {
    const h = (e: KeyboardEvent) => {
      if (!session) return;
      if (e.key === "ArrowRight") setI((n) => Math.min(n + 1, session.sections.length - 1));
      if (e.key === "ArrowLeft") setI((n) => Math.max(n - 1, 0));
    };
    window.addEventListener("keydown", h);
    return () => window.removeEventListener("keydown", h);
  }, [session]);
  if (!session) return <p className="page">Session not found.</p>;
  const sec = session.sections[i];
  return (
    <main className="display">
      <h1>{sec.title}</h1>
      {sec.blocks.map((b, k) => <BlockView key={k} block={b} profile="default" />)}
    </main>
  );
}
