-- ============================================================
-- CTII access control: login required, roles, user management.
-- Run once in the Supabase SQL editor (project ezvpiobtzftmrqxdnebh).
--
-- AFTER running this, also do in the Supabase Dashboard:
--   1. Authentication → Sign In / Up → Email:
--        · turn "Confirm email" OFF (so admin-created users work at once)
--        · keep "Allow new users to sign up" ON (the app needs it to
--          create users; strangers who sign themselves up get NO access
--          because they have no profile row — see is_approved()).
--   2. Authentication → URL Configuration: keep your site URL as-is.
-- ============================================================

-- ---------- profiles: who may use the app, and their role ----------
create table if not exists profiles (
  id                   uuid primary key references auth.users(id) on delete cascade,
  email                text not null,
  name                 text,
  role                 text not null default 'viewer' check (role in ('admin','viewer')),
  must_change_password boolean default false,
  created_at           timestamptz default now()
);
alter table profiles enable row level security;

-- security-definer helpers (avoid RLS recursion on profiles)
create or replace function public.is_admin() returns boolean
language sql security definer stable set search_path = public as
$$ select exists(select 1 from profiles where id = auth.uid() and role = 'admin') $$;

create or replace function public.is_approved() returns boolean
language sql security definer stable set search_path = public as
$$ select exists(select 1 from profiles where id = auth.uid()) $$;

drop policy if exists "profiles self read"  on profiles;
drop policy if exists "profiles self upd"   on profiles;
drop policy if exists "profiles admin all"  on profiles;
create policy "profiles self read" on profiles for select to authenticated using (id = auth.uid() or public.is_admin());
create policy "profiles self upd"  on profiles for update to authenticated using (id = auth.uid()) with check (id = auth.uid() and role = (select role from profiles where id = auth.uid()));
create policy "profiles admin all" on profiles for all to authenticated using (public.is_admin()) with check (public.is_admin());

-- ---------- seed: make Kevin the first admin ----------
insert into profiles (id, email, name, role)
select id, email, 'Kevin du Preez', 'admin' from auth.users where email = 'dupreez1979@gmail.com'
on conflict (id) do update set role = 'admin';

-- ---------- lock every data table: read = approved login, write = admin ----------
-- reads
drop policy if exists "read sa2_scores"   on sa2_scores;
drop policy if exists "read census_sa2"   on census_sa2;
drop policy if exists "read census_sa3"   on census_sa3;
drop policy if exists "read sa2_geometry" on sa2_geometry;
drop policy if exists "read app_config"   on app_config;
drop policy if exists "read venues"       on venues;
drop policy if exists "read scenarios"    on scenarios;
drop policy if exists "read models"       on models;
drop policy if exists "read companies"    on companies;
drop policy if exists "read shows"        on shows;
drop policy if exists "read tours"        on tours;
drop policy if exists "read tour_venues"  on tour_venues;

create policy "read sa2_scores"   on sa2_scores   for select to authenticated using (public.is_approved());
create policy "read census_sa2"   on census_sa2   for select to authenticated using (public.is_approved());
create policy "read census_sa3"   on census_sa3   for select to authenticated using (public.is_approved());
create policy "read sa2_geometry" on sa2_geometry for select to authenticated using (public.is_approved());
create policy "read app_config"   on app_config   for select to authenticated using (public.is_approved());
create policy "read venues"       on venues       for select to authenticated using (public.is_approved());
create policy "read scenarios"    on scenarios    for select to authenticated using (public.is_approved());
create policy "read models"       on models       for select to authenticated using (public.is_approved());
create policy "read companies"    on companies    for select to authenticated using (public.is_approved());
create policy "read shows"        on shows        for select to authenticated using (public.is_approved());
create policy "read tours"        on tours        for select to authenticated using (public.is_approved());
create policy "read tour_venues"  on tour_venues  for select to authenticated using (public.is_approved());

-- writes: admin only
drop policy if exists "write venues ins"    on venues;
drop policy if exists "write venues upd"    on venues;
drop policy if exists "write venues del"    on venues;
drop policy if exists "write scenarios ins" on scenarios;
drop policy if exists "write scenarios upd" on scenarios;
drop policy if exists "write scenarios del" on scenarios;
drop policy if exists "write models ins"    on models;
drop policy if exists "write models upd"    on models;
drop policy if exists "write models del"    on models;
drop policy if exists "w companies" on companies;
drop policy if exists "w shows"     on shows;
drop policy if exists "w tours"     on tours;
drop policy if exists "w tourvens"  on tour_venues;

create policy "write venues ins"    on venues    for insert to authenticated with check (public.is_admin());
create policy "write venues upd"    on venues    for update to authenticated using (public.is_admin()) with check (public.is_admin());
create policy "write venues del"    on venues    for delete to authenticated using (public.is_admin());
create policy "write scenarios ins" on scenarios for insert to authenticated with check (public.is_admin());
create policy "write scenarios upd" on scenarios for update to authenticated using (public.is_admin()) with check (public.is_admin());
create policy "write scenarios del" on scenarios for delete to authenticated using (public.is_admin());
create policy "write models ins"    on models    for insert to authenticated with check (public.is_admin());
create policy "write models upd"    on models    for update to authenticated using (public.is_admin()) with check (public.is_admin());
create policy "write models del"    on models    for delete to authenticated using (public.is_admin());
create policy "w companies" on companies   for all to authenticated using (public.is_admin()) with check (public.is_admin());
create policy "w shows"     on shows       for all to authenticated using (public.is_admin()) with check (public.is_admin());
create policy "w tours"     on tours       for all to authenticated using (public.is_admin()) with check (public.is_admin());
create policy "w tourvens"  on tour_venues for all to authenticated using (public.is_admin()) with check (public.is_admin());

-- ---------- storage: boundaries only for logged-in users ----------
-- Make the 'geo' bucket PRIVATE in Storage → geo → Settings, then:
drop policy if exists "geo authenticated read" on storage.objects;
create policy "geo authenticated read" on storage.objects
  for select to authenticated using (bucket_id = 'geo' and public.is_approved());
