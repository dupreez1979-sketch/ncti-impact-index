-- Archive flag for tours.
-- Archived tours are hidden from the Tours list by default and excluded from
-- the headline totals, but remain fully intact and can be shown with a filter.
-- Run once in the Supabase SQL editor. Safe to run repeatedly.

alter table tours add column if not exists archived boolean not null default false;

create index if not exists tours_archived_idx on tours(archived);
