-- HOTFIX: make sure Kevin's real account(s) are approved admins.
-- Run in the Supabase SQL editor. Safe to run repeatedly.
insert into profiles (id, email, name, role)
select id, email, 'Kevin du Preez', 'admin'
from auth.users
where email in ('kevin@monkeybaa.com.au','dupreez1979@gmail.com')
on conflict (id) do update set role='admin', must_change_password=false;

-- check who now has access:
select email, role, must_change_password from profiles;
