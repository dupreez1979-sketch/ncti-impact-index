-- Companies → Shows → Tours → Tour venues, for the Impact Index tour builder.
-- Run once in the Supabase SQL editor (project ezvpiobtzftmrqxdnebh).
-- set_updated_at() already exists from schema.sql.

create table if not exists companies (
  id         bigint generated always as identity primary key,
  name       text not null,
  address    text,
  created_at timestamptz default now(),
  updated_at timestamptz default now()
);

create table if not exists shows (
  id         bigint generated always as identity primary key,
  company_id bigint references companies(id) on delete cascade,
  title      text not null,
  created_at timestamptz default now()
);

create table if not exists tours (
  id          bigint generated always as identity primary key,
  show_id     bigint references shows(id) on delete cascade,
  name        text not null,
  model       jsonb,               -- frozen model snapshot {geo,on,pct,thr,sub}
  sources     jsonb,               -- income sources list at save time
  default_fee integer default 12500,
  created_at  timestamptz default now(),
  updated_at  timestamptz default now()
);

create table if not exists tour_venues (
  id                bigint generated always as identity primary key,
  tour_id           bigint references tours(id) on delete cascade,
  venue_id          bigint references venues(id) on delete cascade,
  fee               integer,             -- per-venue presenter fee
  subsidy_confirmed boolean default true,
  created_at        timestamptz default now(),
  unique (tour_id, venue_id)
);
create index if not exists shows_company_idx on shows(company_id);
create index if not exists tours_show_idx on tours(show_id);
create index if not exists tour_venues_tour_idx on tour_venues(tour_id);

drop trigger if exists trg_companies_updated on companies;
create trigger trg_companies_updated before update on companies for each row execute function set_updated_at();
drop trigger if exists trg_tours_updated on tours;
create trigger trg_tours_updated before update on tours for each row execute function set_updated_at();

-- RLS: public read, signed-in write (same pattern as venues/models)
alter table companies   enable row level security;
alter table shows       enable row level security;
alter table tours       enable row level security;
alter table tour_venues enable row level security;

drop policy if exists "read companies"   on companies;
drop policy if exists "read shows"       on shows;
drop policy if exists "read tours"       on tours;
drop policy if exists "read tour_venues" on tour_venues;
drop policy if exists "w companies" on companies;
drop policy if exists "w shows"     on shows;
drop policy if exists "w tours"     on tours;
drop policy if exists "w tourvens"  on tour_venues;

create policy "read companies"   on companies   for select using (true);
create policy "read shows"       on shows       for select using (true);
create policy "read tours"       on tours       for select using (true);
create policy "read tour_venues" on tour_venues for select using (true);

create policy "w companies" on companies   for all to authenticated using (true) with check (true);
create policy "w shows"     on shows       for all to authenticated using (true) with check (true);
create policy "w tours"     on tours       for all to authenticated using (true) with check (true);
create policy "w tourvens"  on tour_venues for all to authenticated using (true) with check (true);
