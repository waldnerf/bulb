import { Link, Route, Routes } from "react-router-dom";
import { pathways } from "./lib/pathway";
import Trainer from "./surfaces/Trainer";
import Learner from "./surfaces/Learner";
import Display from "./surfaces/Display";
import NodePreview from "./surfaces/NodePreview";

function Home() {
  return (
    <main className="page">
      <h1>Bulb</h1>
      {pathways.length === 0 && <p>No pathways yet. Run <code>python3 scripts/publish_journey.py</code>.</p>}
      {pathways.map((p) => (
        <section key={p.slug} className="card">
          <h2>{p.title}</h2>
          <p>{p.audience}</p>
          <nav className="row">
            <Link to={`/trainer/${p.slug}`}>Trainer</Link>
            <Link to={`/learner/${p.slug}`}>Learner</Link>
            <Link to={`/display/${p.slug}`}>Stage display</Link>
            <Link to={`/preview/${p.slug}`}>Preview</Link>
          </nav>
        </section>
      ))}
    </main>
  );
}

export default function App() {
  return (
    <Routes>
      <Route path="/" element={<Home />} />
      <Route path="/trainer/:slug" element={<Trainer />} />
      <Route path="/learner/:slug" element={<Learner />} />
      <Route path="/display/:slug" element={<Display />} />
      <Route path="/preview/:slug/:node?" element={<NodePreview />} />
    </Routes>
  );
}
