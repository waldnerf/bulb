-- Open access: every visitor (anonymous account) can open the app, run a session and join one.
-- Run once in the Supabase SQL editor, after setup.sql. Re-running setup.sql restores the strict rules.
-- Also switch on: Authentication, Sign In / Providers, Allow anonymous sign-ins.

create or replace function handle_new_user() returns trigger language plpgsql security definer set search_path = public as
$$ begin insert into profiles (user_id, role) values (new.id, 'trainer') on conflict do nothing; return new; end $$;

-- Anyone signed in (including anonymous) can join a live session.
create or replace function can_join(sid uuid) returns boolean language sql stable security definer set search_path = public as
$$ select auth.uid() is not null and exists (select 1 from sessions s where s.id = sid and s.status = 'live') $$;

drop policy if exists pathways_read on pathways;
create policy pathways_read on pathways for select using (auth.uid() is not null);

drop policy if exists sessions_read on sessions;
create policy sessions_read on sessions for select using (auth.uid() is not null);

-- Accounts created before this script keep their old role; give every existing account the trainer role.
update profiles set role = 'trainer' where role = 'learner';
