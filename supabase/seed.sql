-- Run once in the Supabase SQL editor after 0001_core.sql.
insert into pathways (slug, title) values ('company-ai-upskilling', 'My AI journey') on conflict do nothing;

-- Make yourself the first admin: sign in once from the app (this creates your profile), then run, with your email:
-- update profiles set role = 'admin' where user_id = (select id from auth.users where email = 'YOUR_EMAIL');

-- Make someone a trainer:
-- update profiles set role = 'trainer' where user_id = (select id from auth.users where email = 'TRAINER_EMAIL');

-- Assign the pathway to a learner:
-- insert into assignments select id, 'company-ai-upskilling' from profiles where user_id = (select id from auth.users where email = 'LEARNER_EMAIL');
