-- ShiHanzi Plus: who has paid.
-- One row per account. Only the payment system writes it (a server function using the service key, which skips
-- these rules); each account can read its own row and nothing else. The website and the apps read `status`.
-- Run once in the Supabase SQL editor. Safe to run again.

create table if not exists public.plus (
  user_id    uuid primary key references auth.users (id) on delete cascade,   -- deleting the account deletes this row
  status     text not null default 'none',   -- active | trialing | past_due | canceled | none
  plan       text,                           -- year | month
  source     text,                           -- web (bought on the website) | apple | google
  until      timestamptz,                    -- paid up to this moment
  customer   text,                           -- the payment company's own id for this customer
  updated_at timestamptz not null default now()
);

alter table public.plus enable row level security;

drop policy if exists "read own plus" on public.plus;
create policy "read own plus" on public.plus for select to authenticated using (auth.uid() = user_id);
-- No insert, update or delete rule on purpose: nobody can give themselves Plus from a browser or an app.

revoke all on public.plus from anon, authenticated;
grant select on public.plus to authenticated;
