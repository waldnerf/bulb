import { Link, Route, Routes } from "react-router-dom";
import { sessions } from "./lib/sessions";
import Trainer from "./surfaces/Trainer";
import Learner from "./surfaces/Learner";
import Display from "./surfaces/Display";

function Home() {
  return (
    <main className="page">
      <h1>Bulb</h1>
      <p>Pick a session and a surface.</p>
      {sessions.map((s) => (
        <section key={s.id} className="card">
          <h2>{s.title}</h2>
          <p>{s.summary}</p>
          <nav className="row">
            <Link to={`/trainer/${s.id}`}>Trainer</Link>
            <Link to={`/learner/${s.id}`}>Learner</Link>
            <Link to={`/display/${s.id}`}>Display</Link>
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
      <Route path="/trainer/:id" element={<Trainer />} />
      <Route path="/learner/:id" element={<Learner />} />
      <Route path="/display/:id" element={<Display />} />
    </Routes>
  );
}
