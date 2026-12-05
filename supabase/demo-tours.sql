-- ============================================================
-- Demo tours: three copies of the Rainbow Fish tour, for
-- demonstration purposes only. The Rainbow Fish tour itself
-- is not touched.
--
--   1. Barking Gecko Arts · "Kaboom! (demo)"     · WA + QLD venues only
--   2. Barking Gecko Arts · "Ruckus (demo)"      · WA venues only
--   3. CDP Productions    · "Hullabaloo (demo)"  · full national venue list
--
-- Each copy carries the Rainbow Fish tour's frozen model, income
-- sources, default fee, and its per-venue fees and confirmations.
-- Safe to re-run: it skips any demo tour that already exists.
-- Run once in the Supabase SQL editor (project ezvpiobtzftmrqxdnebh).
-- ============================================================

do $$
declare
  src_tour  bigint;
  bg_co     bigint;
  cdp_co    bigint;
  sh1 bigint; sh2 bigint; sh3 bigint;
  t1 bigint; t2 bigint; t3 bigint;
  n1 int; n2 int; n3 int;
begin
  select t.id into src_tour
  from tours t
  join shows s on s.id = t.show_id
  where s.title ilike '%rainbow%'
  order by t.created_at desc
  limit 1;

  if src_tour is null then
    raise exception 'No tour found for a show with "rainbow" in the title — nothing copied.';
  end if;

  select id into bg_co from companies where name = 'Barking Gecko Arts' limit 1;
  if bg_co is null then insert into companies (name) values ('Barking Gecko Arts') returning id into bg_co; end if;
  select id into cdp_co from companies where name = 'CDP Productions' limit 1;
  if cdp_co is null then insert into companies (name) values ('CDP Productions') returning id into cdp_co; end if;

  select id into sh1 from shows where company_id = bg_co  and title = 'Kaboom! (demo)' limit 1;
  if sh1 is null then insert into shows (company_id, title) values (bg_co,  'Kaboom! (demo)')    returning id into sh1; end if;
  select id into sh2 from shows where company_id = bg_co  and title = 'Ruckus (demo)' limit 1;
  if sh2 is null then insert into shows (company_id, title) values (bg_co,  'Ruckus (demo)')     returning id into sh2; end if;
  select id into sh3 from shows where company_id = cdp_co and title = 'Hullabaloo (demo)' limit 1;
  if sh3 is null then insert into shows (company_id, title) values (cdp_co, 'Hullabaloo (demo)') returning id into sh3; end if;

  select id into t1 from tours where show_id = sh1 and name = 'WA + QLD Tour (demo)' limit 1;
  if t1 is null then
    insert into tours (show_id, name, model, sources, default_fee)
    select sh1, 'WA + QLD Tour (demo)', model, sources, default_fee from tours where id = src_tour returning id into t1;
    insert into tour_venues (tour_id, venue_id, fee, subsidy_confirmed)
    select t1, tv.venue_id, tv.fee, tv.subsidy_confirmed from tour_venues tv join venues v on v.id = tv.venue_id
    where tv.tour_id = src_tour and v.state in ('WA','QLD');
  end if;

  select id into t2 from tours where show_id = sh2 and name = 'WA Tour (demo)' limit 1;
  if t2 is null then
    insert into tours (show_id, name, model, sources, default_fee)
    select sh2, 'WA Tour (demo)', model, sources, default_fee from tours where id = src_tour returning id into t2;
    insert into tour_venues (tour_id, venue_id, fee, subsidy_confirmed)
    select t2, tv.venue_id, tv.fee, tv.subsidy_confirmed from tour_venues tv join venues v on v.id = tv.venue_id
    where tv.tour_id = src_tour and v.state = 'WA';
  end if;

  select id into t3 from tours where show_id = sh3 and name = 'National Tour (demo)' limit 1;
  if t3 is null then
    insert into tours (show_id, name, model, sources, default_fee)
    select sh3, 'National Tour (demo)', model, sources, default_fee from tours where id = src_tour returning id into t3;
    insert into tour_venues (tour_id, venue_id, fee, subsidy_confirmed)
    select t3, tv.venue_id, tv.fee, tv.subsidy_confirmed from tour_venues tv where tv.tour_id = src_tour;
  end if;

  select count(*) into n1 from tour_venues where tour_id = t1;
  select count(*) into n2 from tour_venues where tour_id = t2;
  select count(*) into n3 from tour_venues where tour_id = t3;
  raise notice 'Created/verified: WA+QLD demo (% venues) · WA demo (% venues) · National demo (% venues)', n1, n2, n3;
end $$;
