import { createContext, useContext, useEffect, useState, type ReactNode } from "react";
import { supabase } from "./supabase";

export type Role = "admin" | "trainer" | "learner";
type Auth = { enabled: boolean; loading: boolean; userId: string | null; email: string | null; role: Role | null;
  signIn: (email: string) => Promise<string | null>; signOut: () => Promise<void> };

const Ctx = createContext<Auth>({ enabled: false, loading: false, userId: null, email: null, role: null, signIn: async () => null, signOut: async () => {} });
export const useAuth = () => useContext(Ctx);

export function AuthProvider({ children }: { children: ReactNode }) {
  const [loading, setLoading] = useState(!!supabase);
  const [userId, setUserId] = useState<string | null>(null);
  const [email, setEmail] = useState<string | null>(null);
  const [role, setRole] = useState<Role | null>(null);

  useEffect(() => {
    if (!supabase) return;
    const apply = async (user: { id: string; email?: string | null } | null) => {
      setUserId(user?.id ?? null); setEmail(user?.email ?? null);
      if (user) {
        const { data } = await supabase!.from("profiles").select("role").eq("user_id", user.id).maybeSingle();
        setRole((data?.role as Role | undefined) ?? "learner");
      } else setRole(null);
      setLoading(false);
    };
    supabase.auth.getSession().then(({ data }) => apply(data.session?.user ?? null));
    const { data: sub } = supabase.auth.onAuthStateChange((_e, s) => { void apply(s?.user ?? null); });
    return () => sub.subscription.unsubscribe();
  }, []);

  const value: Auth = {
    enabled: !!supabase, loading, userId, email, role,
    signIn: async (addr) => {
      const { error } = await supabase!.auth.signInWithOtp({ email: addr, options: { emailRedirectTo: window.location.href } });
      return error ? error.message : null;
    },
    signOut: async () => { await supabase?.auth.signOut(); },
  };
  return <Ctx.Provider value={value}>{children}</Ctx.Provider>;
}
