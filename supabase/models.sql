-- Saved models (named model settings) for the Impact Index dashboard.
-- Run once in the Supabase SQL editor (project ezvpiobtzftmrqxdnebh).

create table if not exists models (
  id          bigint generated always as identity primary key,
  name        text not null,           -- short name (shown on the button)
  description text,                     -- long description (shown in the info tooltip)
  config      jsonb not null,          -- {geo,on,pct,thr,sub}
  is_preset   boolean default false,
  created_at  timestamptz default now(),
  updated_at  timestamptz default now()
);
-- if the table already exists, add the description column:
alter table models add column if not exists description text;

alter table models enable row level security;
create policy "read models"      on models for select using (true);
create policy "write models ins" on models for insert to authenticated with check (true);
create policy "write models upd" on models for update to authenticated using (true) with check (true);
create policy "write models del" on models for delete to authenticated using (true);

-- keep updated_at fresh (set_updated_at() already exists from schema.sql)
drop trigger if exists trg_models_updated on models;
create trigger trg_models_updated before update on models
  for each row execute function set_updated_at();

-- seed the three quick options as starter saved models
insert into models (name, config, is_preset) values
 ('EM + Disadvantage (50/50)',
  '{"geo":"sa2","on":{"em":true,"seifa":true,"rem":false},"pct":{"em":50,"seifa":50,"rem":0},"thr":{"high":7,"med":3.8},"sub":{"floor":0.5,"ceil":1.0,"full":8.0}}', true),
 ('All three (default)',
  '{"geo":"sa2","on":{"em":true,"seifa":true,"rem":true},"pct":{"em":40,"seifa":40,"rem":20},"thr":{"high":6.3,"med":3.8},"sub":{"floor":0.5,"ceil":1.0,"full":8.0}}', true),
 ('Emotional Maturity only',
  '{"geo":"sa2","on":{"em":true,"seifa":false,"rem":false},"pct":{"em":100,"seifa":0,"rem":0},"thr":{"high":6.3,"med":3.8},"sub":{"floor":0.5,"ceil":1.0,"full":8.0}}', true);
