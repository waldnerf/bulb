import { Link } from "react-router-dom";
import type { Manifest } from "@bulb/content-schema";
import { mmss } from "../lib/session";

/** Generated from the manifest: sessions, topics with minutes, screens with duration. Never written by hand. */
export function NavPanel({ p, curId, href, onSelect, spent }:
  { p: Manifest; curId: string; href?: (id: string) => string; onSelect?: (id: string) => void; spent?: Record<string, number> }) {
  return (
    <nav className="navpanel" aria-label="Pathway">
      {p.sessions.map((s) => (
        <section key={s.id}><h3>{s.title}</h3>
          {s.topics.map((t) => {
            const nodes = s.nodes.filter((n) => n.topicId === t.id);
            const used = spent ? nodes.reduce((a, n) => a + (spent[n.id] ?? 0), 0) : undefined;
            return (
              <div key={t.id}>
                <h4>{t.title} <small>{used !== undefined ? `${mmss(used)} / ` : ""}{t.minutes} min</small></h4>
                <ol>{nodes.map((n) => {
                  const label = <>{n.navLabel} <small>{n.durationMin}m{n.interactive ? " · interactive" : ""}</small></>;
                  const cls = n.id === curId ? "on" : "";
                  return <li key={n.id}>{href
                    ? <Link className={cls} to={href(n.id)}>{label}</Link>
                    : <button type="button" className={`navbtn ${cls}`} onClick={() => onSelect?.(n.id)}>{label}</button>}</li>;
                })}</ol>
              </div>
            );
          })}
        </section>
      ))}
    </nav>
  );
}
