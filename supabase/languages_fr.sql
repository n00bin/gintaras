-- French gets its own league (2026-12-18, with release 3.242).
-- ALREADY APPLIED to the live database. Kept as a record only.
do $$ begin raise exception 'This script was already applied. Don''t run it again: it would undo newer changes. See README, Keeping learners'' data safe.'; end $$;
-- The same row Spanish got (languages_es.sql): it is what makes the weekly settle walk French too.
insert into public.gintaras_meta (id, lang, last_rollover, bar_scale, divisions, leagues10)
values (3, 'fr', date_trunc('week', now() at time zone 'utc')::date, 1, true, true)
on conflict do nothing;
