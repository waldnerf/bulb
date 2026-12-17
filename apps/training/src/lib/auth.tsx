import { createContext, useContext, useEffect, useState, type ReactNode } from "react";
import { supabase } from "./supabase";

export type Role = "admin" | "trainer" | "learner";
type Auth = { enabled: boolean; open: boolean; error: string | null; loading: boolean; userId: string | null; email: string | null; role: Role | null;
  signIn: (email: string) => Promise<string | null>; signOut: () => Promise<void> };

/** Open access (default): every visitor gets an anonymous account, with no sign-in page. Set VITE_REQUIRE_SIGNIN=true to use email links instead. */
export const OPEN_ACCESS = import.meta.env.VITE_REQUIRE_SIGNIN !== "true";

const Ctx = createContext<Auth>({ enabled: false, open: false, error: null, loading: false, userId: null, email: null, role: null, signIn: async () => null, signOut: async () => {} });
export const useAuth = () => useContext(Ctx);

export function AuthProvider({ children }: { children: ReactNode }) {
  const [loading, setLoading] = useState(!!supabase);
  const [userId, setUserId] = useState<string | null>(null);
  const [email, setEmail] = useState<string | null>(null);
  const [role, setRole] = useState<Role | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!supabase) return;
    const apply = async (user: { id: string; email?: string | null } | null) => {
      setUserId(user?.id ?? null); setEmail(user?.email ?? null);
      if (user) {
        const { data } = await supabase!.from("profiles").select("role").eq("user_id", user.id).maybeSingle();
        setRole(OPEN_ACCESS ? "trainer" : ((data?.role as Role | undefined) ?? "learner"));
      } else setRole(null);
      setLoading(false);
    };
    supabase.auth.getSession().then(async ({ data }) => {
      if (!data.session && OPEN_ACCESS) {
        const r = await supabase!.auth.signInAnonymously();
        if (r.error) { setError(r.error.message); setLoading(false); return; }
        return apply(r.data.user);
      }
      return apply(data.session?.user ?? null);
    });
    const { data: sub } = supabase.auth.onAuthStateChange((_e, s) => { void apply(s?.user ?? null); });
    return () => sub.subscription.unsubscribe();
  }, []);

  const value: Auth = {
    enabled: !!supabase, open: !!supabase && OPEN_ACCESS, error, loading, userId, email, role,
    signIn: async (addr) => {
      const { error } = await supabase!.auth.signInWithOtp({ email: addr, options: { emailRedirectTo: window.location.href } });
      return error ? error.message : null;
    },
    signOut: async () => { await supabase?.auth.signOut(); },
  };
  return <Ctx.Provider value={value}>{children}</Ctx.Provider>;
}
