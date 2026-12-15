# Supabase setup (for forks)

Flowy's optional sync uses one table. Run this once in your Supabase project (SQL Editor), then put your Project URL and publishable key into `SB_URL` and `SB_KEY` in `index.html`.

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

Also set **Authentication → URL Configuration → Site URL** to where you host Flowy. Never put a secret / service_role key in the page.
