-- Bulb: paste this whole file into the Supabase SQL editor and press Run. Safe to run more than once.
-- It is 0001_core.sql followed by the pathway row from seed.sql.

-- Bulb training app: core schema, row-level security and the reveal function.
-- Safe to run more than once. Runs on Supabase (auth.uid(), roles anon and authenticated, publication supabase_realtime exist there).

do $$ begin
  if not exists (select 1 from pg_type where typname = 'app_role') then create type app_role as enum ('admin', 'trainer', 'learner'); end if;
end $$;

create table if not exists profiles (
  user_id uuid primary key references auth.users on delete cascade,
  role app_role not null default 'learner',
  display_name text,
  created_at timestamptz not null default now()
);

create table if not exists pathways (
  slug text primary key,
  title text not null,
  content_version text not null default ''
);

create table if not exists assignments (
  user_id uuid not null references profiles on delete cascade,
  pathway_slug text not null references pathways on delete cascade,
  primary key (user_id, pathway_slug)
);

create table if not exists sessions (
  id uuid primary key default gen_random_uuid(),
  pathway_slug text not null references pathways,
  trainer_id uuid not null references profiles,
  room_code text not null unique default upper(substr(md5(random()::text), 1, 6)),
  status text not null default 'live' check (status in ('live', 'ended')),
  started_at timestamptz not null default now(),
  ended_at timestamptz
);
create index if not exists sessions_pathway_status_idx on sessions (pathway_slug, status);

create table if not exists session_state (
  session_id uuid primary key references sessions on delete cascade,
  active_node_id text not null,
  running boolean not null default false,
  base_ms integer not null default 0,
  since timestamptz,
  spent jsonb not null default '{}',
  revealed text[] not null default '{}',
  updated_at timestamptz not null default now()
);

create table if not exists node_progress (
  session_id uuid not null references sessions on delete cascade,
  user_id uuid not null references profiles on delete cascade,
  node_id text not null,
  viewed_at timestamptz not null default now(),
  seconds integer not null default 0,
  completed boolean not null default false,
  primary key (session_id, user_id, node_id)
);

create table if not exists responses (
  id bigint generated always as identity primary key,
  session_id uuid not null references sessions on delete cascade,
  user_id uuid not null references profiles on delete cascade,
  node_id text not null,
  primitive_id text not null,
  event text not null,
  payload jsonb not null default '{}',
  created_at timestamptz not null default now()
);
create index if not exists responses_session_node_idx on responses (session_id, node_id);

create table if not exists scratchpads (
  session_id uuid not null references sessions on delete cascade,
  user_id uuid not null references profiles on delete cascade,
  body text not null default '',
  commitments jsonb not null default '[]',
  updated_at timestamptz not null default now(),
  primary key (session_id, user_id)
);

-- Trainer HTML and answer keys. Never in the learner bundle; learners only get a key through reveal_feedback().
create table if not exists content_private (
  pathway_slug text not null references pathways on delete cascade,
  node_id text not null,
  kind text not null check (kind in ('trainer_html', 'primitive_key')),
  body jsonb not null,
  primary key (pathway_slug, node_id, kind)
);

-- Helpers (security definer so policies can read tables the caller cannot)
create or replace function my_role() returns app_role language sql stable security definer set search_path = public as
$$ select role from profiles where user_id = auth.uid() $$;

create or replace function is_admin() returns boolean language sql stable security definer set search_path = public as
$$ select coalesce(my_role() = 'admin', false) $$;

create or replace function is_trainer_of(sid uuid) returns boolean language sql stable security definer set search_path = public as
$$ select exists (select 1 from sessions where id = sid and trainer_id = auth.uid()) $$;

create or replace function can_join(sid uuid) returns boolean language sql stable security definer set search_path = public as
$$ select exists (select 1 from sessions s join assignments a on a.pathway_slug = s.pathway_slug
                  where s.id = sid and s.status = 'live' and a.user_id = auth.uid()) $$;

create or replace function handle_new_user() returns trigger language plpgsql security definer set search_path = public as
$$ begin insert into profiles (user_id) values (new.id) on conflict do nothing; return new; end $$;
drop trigger if exists on_auth_user_created on auth.users;
create trigger on_auth_user_created after insert on auth.users for each row execute function handle_new_user();

-- Row-level security
alter table profiles enable row level security;
alter table pathways enable row level security;
alter table assignments enable row level security;
alter table sessions enable row level security;
alter table session_state enable row level security;
alter table node_progress enable row level security;
alter table responses enable row level security;
alter table scratchpads enable row level security;
alter table content_private enable row level security;

drop policy if exists profiles_read on profiles;
create policy profiles_read on profiles for select using (user_id = auth.uid() or is_admin() or my_role() = 'trainer');
drop policy if exists profiles_admin on profiles;
create policy profiles_admin on profiles for all using (is_admin()) with check (is_admin());

drop policy if exists pathways_read on pathways;
create policy pathways_read on pathways for select using (
  is_admin() or my_role() = 'trainer'
  or exists (select 1 from assignments a where a.pathway_slug = pathways.slug and a.user_id = auth.uid()));
drop policy if exists pathways_admin on pathways;
create policy pathways_admin on pathways for all using (is_admin()) with check (is_admin());

drop policy if exists assignments_read on assignments;
create policy assignments_read on assignments for select using (user_id = auth.uid() or is_admin());
drop policy if exists assignments_admin on assignments;
create policy assignments_admin on assignments for all using (is_admin()) with check (is_admin());

drop policy if exists sessions_read on sessions;
create policy sessions_read on sessions for select using (
  is_admin() or trainer_id = auth.uid()
  or (status = 'live' and exists (select 1 from assignments a where a.pathway_slug = sessions.pathway_slug and a.user_id = auth.uid())));
drop policy if exists sessions_trainer_insert on sessions;
create policy sessions_trainer_insert on sessions for insert with check (trainer_id = auth.uid() and my_role() in ('trainer', 'admin'));
drop policy if exists sessions_trainer_update on sessions;
create policy sessions_trainer_update on sessions for update using (trainer_id = auth.uid() or is_admin());

drop policy if exists state_read on session_state;
create policy state_read on session_state for select using (is_admin() or is_trainer_of(session_id) or can_join(session_id));
drop policy if exists state_write on session_state;
create policy state_write on session_state for insert with check (is_trainer_of(session_id));
drop policy if exists state_update on session_state;
create policy state_update on session_state for update using (is_trainer_of(session_id));

drop policy if exists progress_own on node_progress;
create policy progress_own on node_progress for all using (user_id = auth.uid() and can_join(session_id))
  with check (user_id = auth.uid() and can_join(session_id));
drop policy if exists progress_read on node_progress;
create policy progress_read on node_progress for select using (user_id = auth.uid() or is_trainer_of(session_id) or is_admin());
drop policy if exists progress_admin_delete on node_progress;
create policy progress_admin_delete on node_progress for delete using (is_admin());

drop policy if exists responses_insert on responses;
create policy responses_insert on responses for insert with check (user_id = auth.uid() and can_join(session_id));
drop policy if exists responses_read on responses;
create policy responses_read on responses for select using (user_id = auth.uid() or is_trainer_of(session_id) or is_admin());
drop policy if exists responses_admin_delete on responses;
create policy responses_admin_delete on responses for delete using (is_admin());

drop policy if exists pads_own on scratchpads;
create policy pads_own on scratchpads for all using (user_id = auth.uid() and (can_join(session_id) or exists (select 1 from sessions s where s.id = session_id and s.status = 'ended')))
  with check (user_id = auth.uid());
drop policy if exists pads_read on scratchpads;
create policy pads_read on scratchpads for select using (user_id = auth.uid() or is_trainer_of(session_id) or is_admin());
drop policy if exists pads_admin_delete on scratchpads;
create policy pads_admin_delete on scratchpads for delete using (is_admin());

drop policy if exists private_read on content_private;
create policy private_read on content_private for select using (is_admin() or my_role() = 'trainer');
drop policy if exists private_admin on content_private;
create policy private_admin on content_private for all using (is_admin()) with check (is_admin());

-- A learner receives an answer key only after the trainer reveals the node, or after that learner has submitted it.
create or replace function reveal_feedback(sid uuid, nid text) returns jsonb language plpgsql stable security definer set search_path = public as
$$
declare slug text; ok boolean;
begin
  if not (can_join(sid) or is_trainer_of(sid) or is_admin()) then return null; end if;
  select pathway_slug into slug from sessions where id = sid;
  select (nid = any (revealed)) or exists (select 1 from responses r where r.session_id = sid and r.user_id = auth.uid() and r.node_id = nid and r.event = 'submitted')
    into ok from session_state where session_id = sid;
  if not coalesce(ok, false) then return null; end if;
  return (select body from content_private where pathway_slug = slug and node_id = nid and kind = 'primitive_key');
end
$$;

-- Admin removes everything stored about a learner (acceptance criterion 3).
create or replace function delete_learner_data(uid uuid) returns void language plpgsql security definer set search_path = public as
$$
begin
  if not is_admin() then raise exception 'admin only'; end if;
  delete from responses where user_id = uid;
  delete from node_progress where user_id = uid;
  delete from scratchpads where user_id = uid;
end
$$;

-- Retention: remove learner rows 12 months after the session ended (schedule with pg_cron).
create or replace function purge_expired(months integer default 12) returns void language sql security definer set search_path = public as
$$ delete from sessions where status = 'ended' and ended_at < now() - make_interval(months => months) $$;

grant usage on schema public to authenticated;
-- Table access is narrowed by the row-level security policies above.
grant select, insert, update, delete on all tables in schema public to authenticated;
grant usage on all sequences in schema public to authenticated;
revoke execute on function purge_expired(integer) from public;

do $$ begin
  if exists (select 1 from pg_publication where pubname = 'supabase_realtime')
     and not exists (select 1 from pg_publication_tables where pubname = 'supabase_realtime' and tablename = 'session_state') then
    alter publication supabase_realtime add table session_state;
  end if;
end $$;

-- Pathway row
insert into pathways (slug, title) values ('company-ai-upskilling', 'My AI journey') on conflict do nothing;
