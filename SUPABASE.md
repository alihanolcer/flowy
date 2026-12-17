# Supabase setup

Flowy has no shared server. Anyone who wants sync connects their own free Supabase project. The app has a built-in wizard for this (Settings → My data). These are the same steps by hand.

Flowy's sync uses one table. Run this once in your project's SQL Editor, then paste your Project URL and publishable key into Flowy under Settings → My data.

```sql
create table public.flowy_docs (
  user_id uuid not null default auth.uid() references auth.users(id) on delete cascade,
  path text not null,
  data jsonb not null,
  updated_at timestamptz not null default now(),
  primary key (user_id, path)
);
alter table public.flowy_docs enable row level security;
create policy "own select" on public.flowy_docs for select to authenticated using ((select auth.uid()) = user_id);
create policy "own insert" on public.flowy_docs for insert to authenticated with check ((select auth.uid()) = user_id);
create policy "own update" on public.flowy_docs for update to authenticated using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);
create policy "own delete" on public.flowy_docs for delete to authenticated using ((select auth.uid()) = user_id);
revoke all on public.flowy_docs from anon;
grant select, insert, update, delete on public.flowy_docs to authenticated;
```

Also set **Authentication → URL Configuration → Site URL** to where you host Flowy. After you create your own account, turn off **Authentication → Sign In / Providers → Allow new users to sign up**, so nobody else can open an account on your project. Please keep the secret / service_role key out of the page: whoever has it can read and change everything on your server.

Study rooms use Supabase Realtime broadcast on the host's project. Nothing in a room is stored. Someone who joins from a link connects to the host's project for that room only.
