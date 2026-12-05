-- ============================================================
-- Distance Barrier (DB) indicator + maintenance run log
--
-- The DB sub-scores themselves are computed inside the app
-- (Audit -> Maintenance -> Recompute Distance Barrier), because
-- they depend on the live venue register. This migration only
-- creates the columns and the run log.
--
--   db2  / pdb2   SA2: straight-line km to nearest eligible venue,
--                 and its mid-rank percentile sub-score (0-10,
--                 higher = poorer access)
--   db3  / pdb3   SA3 catchment: child-weighted mean of member SA2
--                 distances, percentiled across the 338 SA3s
--
--   indicator_runs  one row per computation: when, by whom, the
--                   venue snapshot (count, rule, hash) and notes.
--
-- Run once in the Supabase SQL editor (project ezvpiobtzftmrqxdnebh).
-- ============================================================

alter table sa2_scores add column if not exists db2  numeric;
alter table sa2_scores add column if not exists pdb2 numeric;
alter table sa2_scores add column if not exists db3  numeric;
alter table sa2_scores add column if not exists pdb3 numeric;

create table if not exists indicator_runs (
  id            bigint generated always as identity primary key,
  indicator     text not null,              -- 'db'
  run_at        timestamptz default now(),
  user_email    text,
  venue_count   integer,                    -- eligible venues used
  venue_rule    text,                       -- the eligibility rule applied
  venue_hash    text,                       -- fingerprint of the register used
  method        text,                       -- short method statement
  notes         text
);

alter table indicator_runs enable row level security;
drop policy if exists "read indicator_runs"  on indicator_runs;
drop policy if exists "write indicator_runs" on indicator_runs;
create policy "read indicator_runs"  on indicator_runs for select to authenticated using (public.is_approved());
create policy "write indicator_runs" on indicator_runs for insert to authenticated with check (public.is_admin());

-- sa2_scores writes: admins may update the DB columns from the app.
-- (auth.sql made reference tables read-only; add an admin update policy.)
drop policy if exists "admin update sa2_scores" on sa2_scores;
create policy "admin update sa2_scores" on sa2_scores for update to authenticated
  using (public.is_admin()) with check (public.is_admin());
-- upsert from the app needs insert as well (conflicts resolve to update)
drop policy if exists "admin insert sa2_scores" on sa2_scores;
create policy "admin insert sa2_scores" on sa2_scores for insert to authenticated
  with check (public.is_admin());
