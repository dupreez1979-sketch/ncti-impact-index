-- ============================================================
-- Change log: field-level audit of who changed what, and when.
-- Captured by database triggers, so every insert, update and
-- delete is recorded regardless of how it was made.
-- Covers: venues, tours, tour_venues, models, companies, shows.
-- Run once in the Supabase SQL editor. Safe to run repeatedly.
-- ============================================================

create table if not exists audit_log (
  id         bigint generated always as identity primary key,
  table_name text not null,
  row_id     bigint,
  row_label  text,                 -- venue/tour/model name at the time
  action     text not null,       -- insert / update / delete
  changes    jsonb,               -- update: {field:{from,to}} · insert/delete: the row
  user_id    uuid,
  user_email text,
  at         timestamptz default now()
);
create index if not exists audit_log_at_idx    on audit_log(at desc);
create index if not exists audit_log_table_idx on audit_log(table_name, row_id);

alter table audit_log enable row level security;
drop policy if exists "audit admin read" on audit_log;
create policy "audit admin read" on audit_log for select to authenticated using (public.is_admin());
-- no insert/update/delete policies: only the trigger (security definer) writes,
-- and history cannot be edited or removed from the client.

create or replace function public.log_changes() returns trigger
language plpgsql security definer set search_path = public as $$
declare
  ch   jsonb := '{}'::jsonb;
  k    text;
  o    jsonb;
  n    jsonb;
  lbl  text;
  uid  uuid;
  mail text;
begin
  uid := auth.uid();
  select email into mail from profiles where id = uid;
  if mail is null then mail := coalesce(auth.jwt()->>'email','system'); end if;

  if TG_OP = 'UPDATE' then
    o := to_jsonb(OLD);  n := to_jsonb(NEW);
    for k in select jsonb_object_keys(o) loop
      if k in ('updated_at','created_at') then continue; end if;
      if (o->k) is distinct from (n->k) then
        ch := ch || jsonb_build_object(k, jsonb_build_object('from', o->k, 'to', n->k));
      end if;
    end loop;
    if ch = '{}'::jsonb then return NEW; end if;   -- nothing meaningful changed
    lbl := coalesce(n->>'name', n->>'title', 'id '||coalesce(n->>'id',''));
    insert into audit_log(table_name,row_id,row_label,action,changes,user_id,user_email)
      values (TG_TABLE_NAME, (n->>'id')::bigint, lbl, 'update', ch, uid, mail);
    return NEW;

  elsif TG_OP = 'INSERT' then
    n := to_jsonb(NEW);
    lbl := coalesce(n->>'name', n->>'title', 'id '||coalesce(n->>'id',''));
    insert into audit_log(table_name,row_id,row_label,action,changes,user_id,user_email)
      values (TG_TABLE_NAME, (n->>'id')::bigint, lbl, 'insert', n, uid, mail);
    return NEW;

  else
    o := to_jsonb(OLD);
    lbl := coalesce(o->>'name', o->>'title', 'id '||coalesce(o->>'id',''));
    insert into audit_log(table_name,row_id,row_label,action,changes,user_id,user_email)
      values (TG_TABLE_NAME, (o->>'id')::bigint, lbl, 'delete', o, uid, mail);
    return OLD;
  end if;
end $$;

-- attach to every table that matters
do $$
declare t text;
begin
  foreach t in array array['venues','tours','tour_venues','models','companies','shows'] loop
    execute format('drop trigger if exists trg_audit_%s on %I', t, t);
    execute format('create trigger trg_audit_%s after insert or update or delete on %I
                    for each row execute function public.log_changes()', t, t);
  end loop;
end $$;
