---
name: compass-assistant
description: Reads a school's Compass parent portal for the family and turns it into what they actually need, so parents rarely have to open Compass themselves. Use when the user says "check Compass", "anything new from school?", "what did that Compass notification say?", "back up my child's reports", "school update", "what's on at school this week?", "how is my child going at school?", or on a scheduled Compass check or summary run. Opens each new Compass notice, the school calendar and newly assessed learning tasks in the parent's signed-in browser; sends an end-of-day summary; adds dress-up days, pupil-free days, excursions and other school dates to the parents' and the child's calendars; files reports and rubrics to the child's and the parents' Google Drive; explains results with home practice ideas; drafts teacher emails for the parent to send.
---

# Compass Assistant

## The problem it solves
Compass emails parents "a news item has been posted" without saying what it is, so every notice means signing in to find out. School dates (book week, colour run, pupil-free days, excursions) are spread across notices and the Compass calendar, and are easy to miss until the night before. Assessment results sit four clicks deep and are a chore to download and keep. Most parents just want three answers: **what's new, is there any concern, and what do we need to do?**

Compass Assistant uses the parent's own signed-in browser to go into Compass, find what's relevant, and tell them in a short summary at the end of the day. It puts important dates in the calendars of the parents **and the child** (for example "Book Week: wear your costume" on the day, with a reminder a few days before so there's time to find one). It keeps a digital record of the child's school year in Google Drive.

With the `learning-coach` skill it is also a coach: each week it suggests a few short practice activities, based on the latest results and the state's curriculum, to help the child move towards the top of the scale, marks the practice from photos, and keeps an unofficial progress tracker.

It **greatly reduces** the need to log in to Compass; it doesn't remove it. Payments, consent, interview bookings and anything that can only be downloaded still happen in Compass, and the assistant says when they're needed. Never promise more than that.

## Read first
- The settings doc "Compass Assistant – Settings" (search Drive by that title). If it's missing, run `compass-setup` first.
- `references/compass-navigation.md`: how to read Compass (news items, calendar, learning tasks, rubrics) through the browser.
- `references/calendar-rules.md`: which notices and Compass calendar entries become calendar events, for whom, and how.
- `references/reading-results.md`: how to read rubrics and reports, spot trends, suggest home practice and meetings.
- `references/safety.md`: the hard rules. They override everything else here.
- The `learning-coach` skill, for the weekly practice plan in the summary and for marking practice work.

## Who gets what
- **Timetabled classes** go only to the child's timetable calendar (`children[].timetable_calendar_id`), never the parents'.
- **Invitees** for a child's school event: every parent in `parents`, the child's `child_email` if set, and `calendar.extra_invitees`. Events go on the running parent's calendar (`calendar.calendar_id`) with those people invited. School-wide dates that affect every child (pupil-free days, term dates) invite all children with a `child_email`.
- **Records**: if `master_copy` is `"child"`, save to the child's folder first (the master copy), then the same file with the same name to the parent mirror. If `"parent"`, the parent folder only.
- Settings from 0.1.0 (`calendar.invitees`, `digest`) still work: use `calendar.invitees` as the invitee list and `digest` as the summary days.

## Modes
- **check** (scheduled a few times a day, or "check Compass"): process new Compass emails and calendar changes since the last run. Message the parent immediately only for something urgent: an action due today or tomorrow, or a same-day change (early finish, cancellation).
- **summary** (each school-day evening, or "school update"): the day's news in one short message; on the weekly look-ahead day, also the coming week. ("digest" is the 0.1.0 name for this mode.)
- **backfill** ("back up this year's reports"): save every assessed learning task and semester report for a child and year, and sync the school calendar for the rest of the term.
- **ask** ("what did the Healesville excursion note say?"): answer from the log, the Drive records or Compass.

## Check mode
1. **Load settings and the log.** Note the last-run time.
2. **Find new Compass emails** in Gmail: `from:compass@compass.email after:<last run date>`, plus any from the school's own domain. Skip ones in the log. Read-only: never label, archive, mark read or delete email.
3. **Open each item** in the browser. The email's "View news item" link opens the post directly. Read the full text with the page-text tool, and read any attachments (open PDFs in the browser's viewer and read them there). If a file would have to be downloaded, don't in a scheduled run; list it for the parent.
4. **Decide what matters** for each item, in this order: action needed (form, consent, payment, something to bring or wear, a deadline), dates, learning (new results, reports), general news. Routine newsletters with nothing actionable get one line.
5. **Sync the school calendar.** Read the Compass calendar for the next eight weeks (see `compass-navigation.md`): school events, pupil-free and curriculum days, excursions, incursions, theme days, swimming, assemblies, school council and staff meetings (as FYI), term start and end. Also sync each child's timetabled classes two weeks ahead into their timetable calendar, if they have one. Compare with the log. Create or update events as `calendar-rules.md` describes, so a date that appears only in the Compass calendar (never in a notice) still reaches the family.
6. **Calendar events from notices.** For dates found in notices in step 4, follow `calendar-rules.md` too. Search the calendar first so nothing is duplicated; if a date changed, update the event and say so.
7. **Learning tasks.** Check each child's learning tasks for newly assessed tasks not in the log. For each: read the rubric, save a PDF record (`scripts/make_rubric_pdfs.py`) to the master copy and the mirror, and write a short reading of it (`reading-results.md`).
8. **Semester reports.** When a report is published, save it as `<Year> - Semester <n> Report - <Year level>.pdf`. If it can only be fetched by downloading, ask in a live session; in a scheduled run, list it as waiting.
9. **Teacher catch-ups.** Only when the meeting threshold is met, draft a short, polite email to the teacher in the running parent's Gmail Drafts, asking for a time and naming one or two specific things to look at. Never send it.
10. **Teacher replies.** If a teacher proposes or confirms a time in reply to an email the parent sent, add it to the calendar for the parents (not the child, unless the parent asks), with a short agenda (`reading-results.md`) in the description. Mark a proposed time tentative.
11. **Log everything** handled (email ID, item title, Compass calendar event IDs, files saved, events created or changed, drafts made).
12. **Urgent message only.** If something is due today or tomorrow, send the parent a short message now. Everything else waits for the summary. If nothing urgent, send nothing.

## Summary mode
Run a quick check first so the summary is current. Then one message, plain words, readable in a minute:
1. **Today's news**: each new notice in a line, with what it means for the family.
2. **Needs you**: forms, payments, consent, things to bring or wear, deadlines, with dates. Say which ones need Compass itself (for example "consent and payment are in Compass Events").
3. **Coming up** (next 7 days on school days; next two weeks on the weekly look-ahead), marking which dates were added to the calendars.
4. **Learning**: new results per child: what it shows, any concern, one 10-minute practice idea.
5. **Waiting on you**: unsent teacher drafts, files that need downloading.
6. **This week's practice** (weekly look-ahead only, when `coach.enabled` is true): run the `learning-coach` skill's weekly plan and include its short section and the practice sheet link.
If there was no news, say so in one line (and on the weekly look-ahead, still list the coming week). During school holidays, send nothing on school-day evenings; on the look-ahead day, one line with the date school resumes.

## Backfill mode
List the child's learning tasks for the year, read every assessed rubric, save one PDF per task to the master copy and the mirror (in a `Continuous Reporting Rubrics` subfolder), save the semester reports, write a one- or two-page year summary PDF (`reading-results.md`), and sync the school calendar to the end of the current term. Log everything.

## Output conventions
- File names: `<Year> - T<term> - <Subject> - Rubric.pdf`, `<Year> - Semester <n> Report - <Year level>.pdf`, `<Year> - <Year level> - Year Summary.pdf`. Letters, digits, spaces and `. _ - ( )` only.
- Local time zone from settings; dates written out ("Tue 10 Nov"); the spelling the family uses.
- Be kind and factual about the child. Describe what the rubric says, not what the child "is". Never compare a child with classmates.
