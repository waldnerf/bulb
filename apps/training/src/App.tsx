import { Link, Route, Routes } from "react-router-dom";
import { useEffect, useState } from "react";
import { pathways } from "./lib/pathway";
import { AuthProvider, useAuth } from "./lib/auth";
import { supabase } from "./lib/supabase";
import { RequireAuth } from "./surfaces/SignIn";
import Trainer from "./surfaces/Trainer";
import Learner from "./surfaces/Learner";
import Display from "./surfaces/Display";
import NodePreview from "./surfaces/NodePreview";

/** With a backend, a learner sees only assigned pathways; trainers and admins see all that are registered. */
function useVisible(): string[] | null {
  const a = useAuth();
  const [slugs, setSlugs] = useState<string[] | null>(null);
  useEffect(() => {
    if (!supabase || !a.userId) { setSlugs(null); return; }
    void supabase.from("pathways").select("slug").then(({ data }) => setSlugs((data ?? []).map((r) => r.slug as string)));
  }, [a.userId]);
  return slugs;
}

function Home() {
  const a = useAuth();
  const visible = useVisible();
  const staff = a.role === "trainer" || a.role === "admin";
  const list = a.enabled ? pathways.filter((p) => visible?.includes(p.slug)) : pathways;
  return (
    <main className="page">
      <h1>Bulb</h1>
      {a.enabled && a.userId && !a.open && <p>Signed in as {a.email} ({a.role}). <button type="button" onClick={() => void a.signOut()}>Sign out</button></p>}
      {list.length === 0 && <p>{a.enabled ? "No pathway is assigned to this account yet." : <>No pathways yet. Run <code>python3 scripts/publish_journey.py</code>.</>}</p>}
      {list.map((p) => (
        <section key={p.slug} className="card">
          <h2>{p.title}</h2>
          <p>{p.audience}</p>
          <nav className="row">
            {(staff || !a.enabled) && <Link to={`/trainer/${p.slug}`}>Trainer</Link>}
            <Link to={`/learner/${p.slug}`}>Learner</Link>
            {(staff || !a.enabled) && <Link to={`/display/${p.slug}`}>Stage display</Link>}
            {(staff || !a.enabled) && <Link to={`/preview/${p.slug}`}>Preview</Link>}
          </nav>
        </section>
      ))}
    </main>
  );
}

const STAFF = ["trainer", "admin"] as const;

export default function App() {
  return (
    <AuthProvider>
      <Routes>
        <Route path="/" element={<RequireAuth><Home /></RequireAuth>} />
        <Route path="/trainer/:slug" element={<RequireAuth roles={[...STAFF]}><Trainer /></RequireAuth>} />
        <Route path="/learner/:slug" element={<RequireAuth><Learner /></RequireAuth>} />
        <Route path="/display/:slug" element={<RequireAuth roles={[...STAFF]}><Display /></RequireAuth>} />
        <Route path="/preview/:slug/:node?" element={<RequireAuth roles={[...STAFF]}><NodePreview /></RequireAuth>} />
      </Routes>
    </AuthProvider>
  );
}
