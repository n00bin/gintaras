-- Wordami name voice: the shared store for recordings with a first name in them, and the daily limits.
-- A file's name is a fingerprint of the sentence, voice and name; nothing links it to a person. Files can be fetched by address,
-- not listed. The counter keeps a scrambled internet address for a day, only to stop floods.
-- ALREADY APPLIED to the live database on 2026-12-15. Kept as a record only.
do $$ begin raise exception 'This script was already applied. Don''t run it again: it would undo newer changes. See README, Keeping learners'' data safe.'; end $$;

insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('name-voice', 'name-voice', true, 200000, array['audio/mpeg']) on conflict (id) do nothing;

create table if not exists public.wordami_name_voice_use (
  day date not null default current_date, who text not null, made int not null default 0, letters int not null default 0, primary key (day, who));
alter table public.wordami_name_voice_use enable row level security; -- no policies: only the server function reaches it
revoke all on public.wordami_name_voice_use from anon, authenticated;

-- true when this address may have one more recording made today (80 each; 30,000 letters a day for everyone together)
create or replace function public.wordami_name_voice_take(who text, letters int) returns boolean
language plpgsql security definer set search_path = '' as $$
#variable_conflict use_column
declare mine int; total bigint; w text := wordami_name_voice_take.who; n int := wordami_name_voice_take.letters;
begin
  if n is null or n < 1 or n > 200 or w is null then return false; end if;
  perform pg_advisory_xact_lock(hashtext('wordami_name_voice'));
  delete from public.wordami_name_voice_use u where u.day < current_date;
  select coalesce(sum(u.letters), 0) into total from public.wordami_name_voice_use u where u.day = current_date;
  select u.made into mine from public.wordami_name_voice_use u where u.day = current_date and u.who = w;
  if coalesce(mine, 0) >= 80 or total + n > 30000 then return false; end if;
  insert into public.wordami_name_voice_use as u (day, who, made, letters) values (current_date, w, 1, n)
    on conflict (day, who) do update set made = u.made + 1, letters = u.letters + excluded.letters;
  return true;
end $$;
revoke execute on function public.wordami_name_voice_take(text, int) from public, anon, authenticated;
grant execute on function public.wordami_name_voice_take(text, int) to service_role;
