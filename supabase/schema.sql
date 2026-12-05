-- ============================================================
-- Children's Theatre Impact Index — Supabase schema
-- Project: ezvpiobtzftmrqxdnebh
-- Run this whole file once in the Supabase SQL editor.
-- Then import the CSVs in /data (see README) in this order:
--   1. sa2_scores  2. census_sa2  3. census_sa3
--   4. sa2_geometry  5. app_config  6. venues
-- ============================================================

-- ---------- reference tables ----------
create table if not exists sa2_scores (
  sa2_code text primary key,
  sa2_name text,
  state    text,
  e2 numeric, d2 numeric, r2 numeric,   -- SA2-level sub-scores (EM, SEIFA, Remoteness)
  e3 numeric, d3 numeric, r3 numeric,   -- SA3 (catchment) sub-scores
  ch integer,                           -- children 0-14 in the SA2
  hv smallint                           -- 1 = an active venue sits in this SA2
);

create table if not exists census_sa2 (
  sa2_code text primary key,
  age integer, hhinc integer, prsinc integer, rent integer,
  y12 numeric, unemp numeric, oneparent numeric,
  rental numeric, social numeric, indig numeric, lote numeric
);

create table if not exists census_sa3 (
  sa3_code text primary key,
  age integer, hhinc integer, prsinc integer, rent integer,
  y12 numeric, unemp numeric, oneparent numeric,
  rental numeric, social numeric, indig numeric, lote numeric
);

create table if not exists sa2_geometry (
  sa2_code text primary key,
  geom jsonb                            -- GeoJSON geometry (simplified)
);

create table if not exists app_config (
  key   text primary key,
  value jsonb
);

-- ---------- editable master ----------
create table if not exists venues (
  id         bigint generated always as identity primary key,
  name       text not null,
  state      text,
  status     text,
  postcode   text,
  sa2_code   text references sa2_scores(sa2_code),
  sa3_code   text,
  sa2_name   text,
  lat        double precision,
  lng        double precision,
  -- area demographics that back the venue profile (from AEDC / SEIFA / remoteness)
  sa2_em_pct numeric, sa2_decile integer, sa2_ra text,
  sa3_em_pct numeric, sa3_decile integer, sa3_ra text,
  -- child reach breakdown (0-4 / 5-9 / 10-14 / total) for SA2 and SA3
  c2_0_4 integer, c2_5_9 integer, c2_10_14 integer, c2_t integer,
  c3_0_4 integer, c3_5_9 integer, c3_10_14 integer, c3_t integer,
  active     boolean default true,
  created_at timestamptz default now(),
  updated_at timestamptz default now()
);
create index if not exists venues_sa2_code_idx on venues(sa2_code);

-- keep updated_at fresh
create or replace function set_updated_at() returns trigger as $$
begin new.updated_at = now(); return new; end; $$ language plpgsql;
drop trigger if exists trg_venues_updated on venues;
create trigger trg_venues_updated before update on venues
  for each row execute function set_updated_at();

-- ---------- saved funding scenarios (basket snapshots) ----------
create table if not exists scenarios (
  id         bigint generated always as identity primary key,
  name       text not null,
  model      jsonb,     -- weights / geography / thresholds / subsidy shape
  fee        integer,   -- assumed package fee
  split      jsonb,     -- {state, pa, phil} funding split %
  venue_ids  jsonb,     -- array of venue ids in the basket
  totals     jsonb,     -- computed totals at save time
  notes      text,
  created_at timestamptz default now()
);

-- ============================================================
-- venue_full: the shape the dashboard consumes (nested JSON,
-- scores + census joined in). Read this instead of `venues`.
-- ============================================================
create or replace view venue_full as
select
  v.id, v.name, v.state, v.status, v.postcode,
  v.sa2_code as sa2code, v.sa3_code as sa3code, v.sa2_name as sa2name,
  json_build_array(v.lat, v.lng) as ll,
  json_build_object(
    'em_pct', v.sa2_em_pct, 'decile', v.sa2_decile, 'ra', v.sa2_ra,
    'em_sub', s.e2, 'seifa_sub', s.d2, 'rem_sub', s.r2,
    'census', (to_jsonb(c2) - 'sa2_code')
  ) as sa2,
  json_build_object(
    'em_pct', v.sa3_em_pct, 'decile', v.sa3_decile, 'ra', v.sa3_ra,
    'em_sub', s.e3, 'seifa_sub', s.d3, 'rem_sub', s.r3,
    'census', (to_jsonb(c3) - 'sa3_code')
  ) as sa3,
  json_build_object('a', json_build_array(v.c2_0_4, v.c2_5_9, v.c2_10_14), 't', v.c2_t) as "childSA2",
  json_build_object('a', json_build_array(v.c3_0_4, v.c3_5_9, v.c3_10_14), 't', v.c3_t) as "childSA3"
from venues v
left join sa2_scores s  on s.sa2_code = v.sa2_code
left join census_sa2 c2 on c2.sa2_code = v.sa2_code
left join census_sa3 c3 on c3.sa3_code = v.sa3_code
where v.active is true;

-- ============================================================
-- Row Level Security
--   * anyone (anon key) can READ everything
--   * only signed-in (authenticated) users can WRITE venues & scenarios
--   Reference tables are read-only from the client.
-- ============================================================
alter table sa2_scores   enable row level security;
alter table census_sa2   enable row level security;
alter table census_sa3   enable row level security;
alter table sa2_geometry enable row level security;
alter table app_config   enable row level security;
alter table venues       enable row level security;
alter table scenarios    enable row level security;

-- public read
create policy "read sa2_scores"   on sa2_scores   for select using (true);
create policy "read census_sa2"   on census_sa2   for select using (true);
create policy "read census_sa3"   on census_sa3   for select using (true);
create policy "read sa2_geometry" on sa2_geometry for select using (true);
create policy "read app_config"   on app_config   for select using (true);
create policy "read venues"       on venues       for select using (true);
create policy "read scenarios"    on scenarios    for select using (true);

-- authenticated write (venues + scenarios)
create policy "write venues ins" on venues for insert to authenticated with check (true);
create policy "write venues upd" on venues for update to authenticated using (true) with check (true);
create policy "write venues del" on venues for delete to authenticated using (true);
create policy "write scenarios ins" on scenarios for insert to authenticated with check (true);
create policy "write scenarios upd" on scenarios for update to authenticated using (true) with check (true);
create policy "write scenarios del" on scenarios for delete to authenticated using (true);

-- NOTE: to let the dashboard write WITHOUT logging in (single trusted user,
-- internal tool) you can instead grant the anon role write on venues/scenarios:
--   create policy "anon write venues" on venues for all to anon using (true) with check (true);
-- This is less secure (anyone with the URL+anon key could edit). Prefer Auth.
