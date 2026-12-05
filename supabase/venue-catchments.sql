-- ============================================================
-- Venue catchments: a curated set of SA2 communities a venue serves.
--
-- By default a venue is scored on the SA2 it sits in. Where a custom
-- catchment is locked in (Maintain area -> Edit catchment), models
-- using the Catchment geography score the venue as the child-population-
-- weighted average of its member communities' Index scores, per the
-- UWA review ("score communities first, derive venue scores second").
-- Venues without a custom catchment fall back to their own SA2.
--
-- Run once in the Supabase SQL editor (project ezvpiobtzftmrqxdnebh).
-- ============================================================

create table if not exists venue_catchments (
  id         bigint generated always as identity primary key,
  venue_id   bigint references venues(id) on delete cascade,
  sa2_code   text references sa2_scores(sa2_code),
  created_at timestamptz default now(),
  unique (venue_id, sa2_code)
);
create index if not exists venue_catchments_venue_idx on venue_catchments(venue_id);

alter table venue_catchments enable row level security;
drop policy if exists "read venue_catchments"  on venue_catchments;
drop policy if exists "write venue_catchments" on venue_catchments;
create policy "read venue_catchments" on venue_catchments for select to authenticated using (public.is_approved());
create policy "write venue_catchments" on venue_catchments for all to authenticated
  using (public.is_admin()) with check (public.is_admin());

-- change log coverage, same trigger as the other audited tables
drop trigger if exists trg_audit_venue_catchments on venue_catchments;
create trigger trg_audit_venue_catchments
  after insert or update or delete on venue_catchments
  for each row execute function log_changes();
