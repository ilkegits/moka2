-- Sign in with Apple refresh tokens, one per account, kept by the apple-token function
-- (tools/cloud/supabase/functions/apple-token/) so Delete account can revoke them at Apple (App Review 5.1.1(v)).
-- Only that function (service role) reads or writes it: row security on, no policies, no grants to app users.
-- Deleting the account (delete_me) removes the row too.
create table if not exists public.apple_tokens (
  user_id uuid primary key references auth.users (id) on delete cascade,
  refresh_token text not null,
  updated_at timestamptz not null default now()
);
alter table public.apple_tokens enable row level security;
revoke all on public.apple_tokens from anon, authenticated;
-- this project's default grants give the server role no table rights (seen 2026-12-15), so grant them here
grant select, insert, update, delete on public.apple_tokens to service_role;

-- 2026-12-20: ShiKanji's iPhone app shares these accounts, and Apple's tokens belong to one app ID: one row per account and app.
-- The rows already here are ShiHanzi's
alter table public.apple_tokens add column if not exists client_id text not null default 'app.shihanzi.ios';
alter table public.apple_tokens drop constraint if exists apple_tokens_pkey;
alter table public.apple_tokens add primary key (user_id, client_id);
