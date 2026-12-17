import { useState, type ReactNode } from "react";
import { useAuth, type Role } from "../lib/auth";

export function SignIn() {
  const { signIn } = useAuth();
  const [email, setEmail] = useState("");
  const [sent, setSent] = useState(false);
  const [err, setErr] = useState<string | null>(null);
  return (
    <main className="page narrow">
      <h1>Sign in</h1>
      <p>Enter your work email. A sign-in link is sent to it; there is no password.</p>
      {sent ? <p className="fb good">Check your inbox for the link, then return to this page.</p> : (
        <form onSubmit={async (e) => { e.preventDefault(); const m = await signIn(email.trim()); setErr(m); if (!m) setSent(true); }}>
          <input type="email" required autoFocus placeholder="name@company.com" value={email} onChange={(e) => setEmail(e.target.value)} aria-label="Email" />
          <p />
          <button type="submit" className="primary" disabled={!email.trim()}>Send sign-in link</button>
          {err && <p className="fb bad">{err}</p>}
        </form>
      )}
    </main>
  );
}

/** With a backend configured the page needs a signed-in user, and optionally one of the given roles. Without a backend it renders as is. */
export function RequireAuth({ roles, children }: { roles?: Role[]; children: ReactNode }) {
  const a = useAuth();
  if (!a.enabled) return <>{children}</>;
  if (a.loading) return <main className="page narrow center"><p>Loading…</p></main>;
  if (a.open && !a.userId) return <main className="page narrow"><h1>Cannot open the app</h1><p>{a.error ?? "Anonymous access is not available."}</p><p>In Supabase, open Authentication, then Sign In / Providers, and switch on Allow anonymous sign-ins.</p></main>;
  if (!a.userId) return <SignIn />;
  if (!a.open && roles && !(a.role && roles.includes(a.role)))
    return <main className="page narrow"><h1>Not available</h1><p>This page is for {roles.join(" or ")} accounts. You are signed in as {a.email}.</p></main>;
  return <>{children}</>;
}
