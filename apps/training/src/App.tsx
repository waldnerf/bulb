import { Link, Route, Routes } from "react-router-dom";
import { journeys } from "./lib/journeys";
import Trainer from "./surfaces/Trainer";
import Learner from "./surfaces/Learner";
import Display from "./surfaces/Display";
import NodePreview from "./surfaces/NodePreview";

function Home() {
  return (
    <main className="page">
      <h1>Bulb</h1>
      {journeys.length === 0 && <p>No journeys yet. Run <code>npm run export:content</code>.</p>}
      {journeys.map((j) => (
        <section key={j.slug} className="card">
          <h2>{j.title}</h2>
          <p>{j.audience}</p>
          <nav className="row">
            <Link to={`/trainer/${j.slug}`}>Trainer</Link>
            <Link to={`/learner/${j.slug}`}>Learner</Link>
            <Link to={`/display/${j.slug}`}>Display</Link>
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
