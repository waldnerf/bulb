import { useState } from "react";
import type { Block } from "@bulb/content-schema";

export function BlockView({ block, profile }: { block: Block; profile: string }) {
  const [picked, setPicked] = useState<number | null>(null);
  switch (block.type) {
    case "text":
      return <p>{block.markdown[profile] ?? block.markdown.default}</p>;
    case "image":
      return <img src={block.src} alt={block.alt} style={{ maxWidth: "100%" }} />;
    case "exercise":
      return <div className="card"><strong>Exercise:</strong> {block.prompt[profile] ?? block.prompt.default}</div>;
    case "discussion":
      return <div className="card"><strong>Discuss:</strong> {block.prompt}</div>;
    case "quiz":
      return (
        <div className="card">
          <strong>{block.question}</strong>
          {block.options.map((o, i) => (
            <button key={i} className="opt" onClick={() => setPicked(i)}>{o}</button>
          ))}
          {picked !== null && (
            <p>{picked === block.answerIndex ? "Correct." : "Not quite."} {block.explanation}</p>
          )}
        </div>
      );
  }
}
