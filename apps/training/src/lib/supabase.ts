import { createClient } from "@supabase/supabase-js";

const url = import.meta.env.VITE_SUPABASE_URL as string | undefined;
const key = import.meta.env.VITE_SUPABASE_ANON_KEY as string | undefined;

/** Null when the project is not configured: the app then runs in local mode (one browser, no sign-in). */
export const supabase = url && key ? createClient(url, key, { realtime: { params: { eventsPerSecond: 10 } } }) : null;
export const hasBackend = supabase !== null;
