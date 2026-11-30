-- Webinar 25 Nov 2026: link + tracking fixes (prepared 18 Nov). Touches links and goals only, no email copy.
-- Safe to run more than once.
begin;

-- 1. New tracked link: "Attended, didn't book" email 1 -> 30-minute session booking (replaces the old Installer MOT button).
insert into short_links (slug, target_url, label, utm_source, utm_medium, utm_campaign, utm_content, active, created_by)
values ('7ekqt8g',
  'https://www.installrhub.com/webinar/book-demo?utm_source=email&utm_medium=email&utm_campaign=webinar-nov-2026-shown-attendees-didn-t-book-25-nov-2026&utm_content=bc-33e0ad17-s1',
  'Broadcast "Webinar Nov 2026 - Shown Attendees - Didn''t book (25 Nov 2026)" message 1: Book a growth/strategy session',
  'email','email','webinar-nov-2026-shown-attendees-didn-t-book-25-nov-2026','bc-33e0ad17-s1', true, '7c93d96f-1db9-4662-b47f-135a72d3cd56')
on conflict (slug) do nothing;

-- 2. New tracked link: "Clients who attended" booking button. Same page as now (/catch-up -> Crew catch-up booking),
--    but with THIS webinar's tracking (the email currently carries the 4 Nov webinar's campaign, bc-f90d27ff).
insert into short_links (slug, target_url, label, utm_source, utm_medium, utm_campaign, utm_content, active, created_by)
values ('sc2yq47',
  'https://www.installrhub.com/catch-up?utm_source=email&utm_medium=email&utm_campaign=webinar-nov-2026-clients-shown-25-nov-2026&utm_content=bc-e02e097e-s1',
  'Broadcast "Webinar Nov 2026 - Clients Shown (25 Nov 2026)" message 1: Book a call with Brad (/catch-up)',
  'email','email','webinar-nov-2026-clients-shown-25-nov-2026','bc-e02e097e-s1', true, '7c93d96f-1db9-4662-b47f-135a72d3cd56')
on conflict (slug) do nothing;

-- 3. "Share the replay with a colleague" links went to the sign-up page; point them at the replay (same tracking).
update short_links set
  target_url = replace(target_url, 'installrhub.com/webinar?', 'installrhub.com/webinar/replay?'),
  label = replace(label, 'share with a colleague (/webinar)', 'share the replay with a colleague (/webinar/replay)'),
  updated_at = now()
where slug in ('jghywe8','qkm3bkn') and target_url like '%installrhub.com/webinar?%';

-- 4. Goals so each broadcast is credited with what it causes.
--    "Came last time" invite: credit sign-ups (joined the 25 Nov sequence), same as the mailing-list invite already does.
update broadcasts set conversion_event = '{"kind":"nurture","sequence_id":"9f7e5e13-0aca-422b-ad62-f5fceb25d3d9"}'::jsonb, updated_at = now()
where event_slug = 'webinar-25nov2026' and name = 'Webinar Nov 2026 - Came last time, not a client' and conversion_event is null;

--    After-webinar broadcasts: credit any booked sales call.
update broadcasts set conversion_event = '{"kind":"booked_call"}'::jsonb, updated_at = now()
where event_slug = 'webinar-25nov2026' and conversion_event is null and name in (
  'Webinar Nov 2026 - No Shows (25 Nov 2026)',
  'Webinar Nov 2026 - Part Shows (25 Nov 2026)',
  'Webinar Nov 2026 - Shown Attendees - Didn''t book (25 Nov 2026)',
  'Webinar Nov 2026 - Clients Shown (25 Nov 2026)');

--    Replay sequence: credit booked sales calls.
update nurture_sequences set conversion_event = '{"kind":"booked_call"}'::jsonb, updated_at = now()
where id = '63dec843-6931-4501-b2ad-234ad3901f12' and conversion_event is null;

commit;

-- Check (should show 2 new links, 2 replay links, 6 broadcasts + 1 sequence with goals):
select slug, target_url from short_links where slug in ('7ekqt8g','sc2yq47','jghywe8','qkm3bkn');
select name, conversion_event from broadcasts where event_slug = 'webinar-25nov2026' order by name;
select name, conversion_event from nurture_sequences where id = '63dec843-6931-4501-b2ad-234ad3901f12';
