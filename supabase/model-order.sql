-- Starring and manual ordering for saved models.
-- Starred models sort to the top; within each group, models follow sort_order.
-- Run once in the Supabase SQL editor. Safe to run repeatedly.

alter table models add column if not exists starred    boolean not null default false;
alter table models add column if not exists sort_order integer;

-- seed sort_order for any existing rows (alphabetical, 10 apart to leave room)
with ranked as (
  select id, row_number() over (order by name) * 10 as rn
  from models where sort_order is null
)
update models m set sort_order = ranked.rn
from ranked where m.id = ranked.id;

create index if not exists models_order_idx on models(starred desc, sort_order, name);
