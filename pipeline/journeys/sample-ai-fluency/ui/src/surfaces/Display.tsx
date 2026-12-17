import { useEffect } from "react";
import { Md, useDeck } from "./shared";

/** Display surface: projector. Displayed elements only; arrow keys navigate. */
export default function Display() {
  const { screen, setI } = useDeck();
  useEffect(() => {
    const h = (e: KeyboardEvent) => {
      if (e.key === "ArrowRight") setI((c) => c + 1);
      if (e.key === "ArrowLeft") setI((c) => c - 1);
    };
    window.addEventListener("keydown", h);
    return () => window.removeEventListener("keydown", h);
  });
  return <main className="display">{screen ? <Md>{screen.displayedElements}</Md> : <p>No screens yet.</p>}</main>;
}
