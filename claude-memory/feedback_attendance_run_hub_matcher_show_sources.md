---
name: feedback_attendance_run_hub_matcher_show_sources
description: "Webinar attendance questions: run the Hub's own matcher on live data and show the record behind every match; never name-guess"
metadata:
  type: feedback
---

26 Nov 2026: I hand-matched the attendance sheet by names and guessed (wrongly put Abdul in Rimaz's company, half-explained Arif/Tom/Jack Chapman). Charlotte: "Please don't guess. We have systems in place to make this accurate" and "you're not showing me where you're making these connections".

**Why:** the Hub already has the matching rules (src/lib/webinarAttendance.js classifyAttendance, warmFromMeetChat); my own name-matching disagreed with what the Tag window would actually do and confused her.
**How to apply:** for "who came / who matched" questions, `git archive origin/main src/lib supabase/functions/_shared` into the scratchpad, add `{"type":"module"}` and a node `registerHooks` loader that retries `./x` as `./x.js`, pull registrants (nurture_enrollments of the event's sequence, filtered by isRealSignup), the 3h booking window from hub_crm_bookings, and contacts via execute_sql, then run classifyAttendance with the modal's defaults (minMinutes 1, pitch 50 or the agreed time). For every match or non-match, show a small table: where (prospect list / mailing list / sheet), name, email, company. Count by people on the call first (sheet rows repeat rejoins), then by sign-ups. The read-only login cannot run mailing_audience() or hub_team_members(): apply broadcast filters by hand on mailing_contacts and read team names from profiles. Related: [[reference_google_meet_webinar_files]], [[project_webinar_after_event_checks_1103]]
