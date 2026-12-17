-- Row-level security tests. Run on a scratch Postgres with: psql -v ON_ERROR_STOP=1 -f supabase/tests/rls.sql
-- Stubs the parts of Supabase the migration relies on (auth schema, auth.uid(), roles).
create schema auth;
create table auth.users (id uuid primary key default gen_random_uuid());
create function auth.uid() returns uuid language sql stable as $$ select nullif(current_setting('request.jwt.claim.sub', true), '')::uuid $$;
do $$ begin
  if not exists (select 1 from pg_roles where rolname = 'authenticated') then create role authenticated nologin; end if;
  if not exists (select 1 from pg_roles where rolname = 'anon') then create role anon nologin; end if;
end $$;
\i supabase/migrations/0001_core.sql

create temp table t_ids (name text primary key, id uuid);
insert into auth.users (id) select gen_random_uuid() from generate_series(1, 5);
insert into t_ids select n, u.id from (select id, row_number() over () rn from auth.users) u
  join (values (1,'admin'),(2,'trainer'),(3,'ann'),(4,'bob'),(5,'cat')) v(rn, n) on v.rn = u.rn;
update profiles set role = 'admin' where user_id = (select id from t_ids where name = 'admin');
update profiles set role = 'trainer' where user_id = (select id from t_ids where name = 'trainer');
insert into pathways values ('p1', 'Pathway one'), ('p2', 'Pathway two');
insert into assignments select id, 'p1' from t_ids where name in ('ann', 'cat');
insert into sessions (id, pathway_slug, trainer_id) select '00000000-0000-0000-0000-0000000000a1', 'p1', id from t_ids where name = 'trainer';
insert into session_state (session_id, active_node_id, revealed) values ('00000000-0000-0000-0000-0000000000a1', 'n1', '{}');
insert into content_private values ('p1', 'n1', 'trainer_html', '"<p>secret notes</p>"'), ('p1', 'n1', 'primitive_key', '{"key":"b"}');
grant select on t_ids to authenticated;

create function as_user(n text) returns void language plpgsql as $$
begin perform set_config('request.jwt.claim.sub', (select id::text from t_ids where name = n), true); end $$;
grant execute on function as_user(text) to authenticated;
create function check_that(ok boolean, msg text) returns void language plpgsql as $$
begin if ok then raise notice 'PASS  %', msg; else raise exception 'FAIL  %', msg; end if; end $$;
grant execute on function check_that(boolean, text) to authenticated;

\set sid '''00000000-0000-0000-0000-0000000000a1'''

begin; set local role authenticated; select as_user('ann');
select check_that((select count(*) from pathways) = 1, 'learner sees only the assigned pathway');
select check_that((select count(*) from sessions) = 1, 'assigned learner sees the live session');
select check_that((select count(*) from content_private) = 0, 'learner cannot read trainer content or keys');
select check_that((select count(*) from profiles) = 1, 'learner sees only own profile');
select check_that(reveal_feedback(:sid, 'n1') is null, 'no key before reveal or submission');
insert into responses (session_id, user_id, node_id, primitive_id, event, payload)
  values (:sid, (select id from t_ids where name = 'ann'), 'n1', 'n1', 'submitted', '{"a":"b"}');
select check_that(reveal_feedback(:sid, 'n1') = '{"key":"b"}', 'key returned after the learner submits');
insert into scratchpads (session_id, user_id, body) values (:sid, (select id from t_ids where name = 'ann'), 'my note');
select check_that((select count(*) from scratchpads) = 1, 'learner reads own scratchpad');
select check_that((select count(*) from session_state) = 1, 'learner reads session state');
rollback;

begin; set local role authenticated; select as_user('bob');
select check_that((select count(*) from pathways) = 0, 'unassigned learner sees no pathway');
select check_that((select count(*) from sessions) = 0, 'unassigned learner sees no session');
select check_that((select count(*) from session_state) = 0, 'unassigned learner cannot read session state');
select check_that(reveal_feedback(:sid, 'n1') is null, 'unassigned learner gets no key');
do $$ begin
  insert into responses (session_id, user_id, node_id, primitive_id, event) values ('00000000-0000-0000-0000-0000000000a1', (select id from t_ids where name = 'bob'), 'n1', 'n1', 'started');
  raise exception 'FAIL  unassigned learner wrote a response';
exception when insufficient_privilege then raise notice 'PASS  unassigned learner cannot write a response'; end $$;
rollback;

begin; set local role authenticated; select as_user('ann');
do $$ begin
  update session_state set active_node_id = 'n2';
  if found then raise exception 'FAIL  learner changed session state'; end if;
  raise notice 'PASS  learner cannot change session state';
end $$;
do $$ begin
  insert into responses (session_id, user_id, node_id, primitive_id, event) values ('00000000-0000-0000-0000-0000000000a1', (select id from t_ids where name = 'cat'), 'n1', 'n1', 'started');
  raise exception 'FAIL  learner wrote a response as someone else';
exception when insufficient_privilege then raise notice 'PASS  learner cannot write as another user'; end $$;
rollback;

begin; set local role authenticated; select as_user('trainer');
select check_that((select count(*) from content_private) = 2, 'trainer reads trainer content and keys');
update session_state set active_node_id = 'n2', revealed = '{n1}' where session_id = :sid;
select check_that((select active_node_id from session_state) = 'n2', 'trainer drives the session state');
select check_that(reveal_feedback(:sid, 'n1') = '{"key":"b"}', 'trainer gets key');
insert into sessions (pathway_slug, trainer_id) values ('p2', (select id from t_ids where name = 'trainer'));
select check_that((select count(*) from sessions) = 2, 'trainer starts a session');
rollback;

begin; set local role authenticated; select as_user('trainer');
update session_state set revealed = '{n1}' where session_id = :sid; commit;
begin; set local role authenticated; select as_user('cat');
select check_that(reveal_feedback(:sid, 'n1') = '{"key":"b"}', 'learner gets key after trainer reveal');
select check_that(reveal_feedback(:sid, 'n9') is null, 'unrevealed node stays hidden');
rollback;

begin; set local role authenticated; select as_user('trainer');
update sessions set status = 'ended', ended_at = now() where id = :sid; commit;
begin; set local role authenticated; select as_user('cat');
select check_that((select count(*) from sessions) = 0, 'ended session no longer listed for learners');
select check_that(reveal_feedback(:sid, 'n1') is null, 'no key after the session ends');
rollback;

-- Deleting a learner removes their data (acceptance criterion 3)
update sessions set status = 'live', ended_at = null;
insert into responses (session_id, user_id, node_id, primitive_id, event) select :sid, id, 'n1', 'n1', 'started' from t_ids where name = 'ann';
insert into node_progress (session_id, user_id, node_id) select :sid, id, 'n1' from t_ids where name = 'ann';
insert into scratchpads (session_id, user_id, body) select :sid, id, 'x' from t_ids where name = 'ann';
begin; set local role authenticated; select as_user('ann');
do $$ begin perform delete_learner_data((select id from t_ids where name = 'ann')); raise exception 'FAIL  learner ran delete_learner_data';
exception when raise_exception then if sqlerrm = 'admin only' then raise notice 'PASS  delete_learner_data is admin only'; else raise; end if; end $$;
rollback;
begin; set local role authenticated; select as_user('admin');
select delete_learner_data((select id from t_ids where name = 'ann'));
select check_that((select count(*) from responses) + (select count(*) from node_progress) + (select count(*) from scratchpads) = 0, 'admin deletes all of one learner''s data');
rollback;
