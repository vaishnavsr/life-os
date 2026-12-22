---
name: compass-assistant
description: Reads a school's Compass parent portal for the parent and turns it into what they actually need. Use when the user says "check Compass", "anything new from school?", "what did that Compass notification say?", "back up my child's reports", "school update", "how is my child going at school?", or on a scheduled Compass check or digest run. Opens each new Compass notice or learning task in the parent's signed-in browser, files reports and rubrics to Google Drive (the parent's and optionally the child's own account), adds dress-up days, pupil-free days, excursions and other dates to Google Calendar, explains results with home practice ideas, and drafts teacher emails for the parent to send.
---

# Compass Assistant

Compass emails parents "a news item has been posted" without the content, and assessment results hide several clicks deep. This skill does the clicking and tells the parent **what's new, is there any concern, and what should we do**.

## Read first
- The settings doc "Compass Assistant – Settings" (search Drive by that title). If it's missing, run `compass-setup` first.
- `references/compass-navigation.md`: how to read Compass (news items, learning tasks, rubrics, calendar) through the browser.
- `references/reading-results.md`: how to read rubrics and semester reports, spot trends and suggest home practice and meetings.
- `references/calendar-rules.md`: which notices become calendar events, and how.
- `references/safety.md`: the hard rules. They override everything else here.

## Modes
- **check** (scheduled a few times a day, or "check Compass"): process new Compass emails since the last run.
- **digest** (scheduled on the digest days, or "school update"): summarise everything handled since the last digest.
- **backfill** ("back up this year's reports"): save every assessed learning task and semester report for a child and year.
- **ask** ("what did the Healesville excursion note say?"): answer from the log, Drive records or Compass.

## Check mode
1. **Load settings and the log.** Note the last-run time.
2. **Find new Compass emails** in Gmail: `from:compass@compass.email after:<last run date>`, plus any from the school's own domain. Skip ones already in the log. Read-only: never label, archive, mark read or delete email.
3. **Open each item** in the browser. The email's "View news item" link opens the post directly. Read the full text with the page-text tool, and read any attachments (open PDFs in the browser's viewer and read them there). If a file would have to be downloaded to read it, don't download it in a scheduled run; list it for the parent instead.
4. **Decide what matters** for each item, in this order: action needed (form, consent, payment, something to bring or wear, a deadline), dates (events, pupil-free days, early finishes, excursions, incursions, photo day, swimming, concerts), learning (new assessment results, reports), general news. Routine newsletters with nothing actionable get one line.
5. **Calendar.** Follow `references/calendar-rules.md`. Check for an existing event first so nothing is duplicated. Invite the people in settings; no video-call links unless settings say so.
6. **Learning tasks.** Also check each child's learning tasks (see `compass-navigation.md`) for newly assessed tasks not in the log. For each: read the rubric, save a PDF record to both the parent's and the child's year folder (`scripts/make_rubric_pdfs.py`), and add a short reading of it (see `reading-results.md`).
7. **Semester reports.** When a report is published, save a copy to both folders as `<Year> - Semester <n> Report - <Year level>.pdf`. If it can only be fetched by downloading, ask the parent first in a live session; in a scheduled run, list it as waiting.
8. **Teacher catch-ups.** Only when the meeting threshold in settings is met, draft a short, polite email to the teacher in the parent's Gmail Drafts, asking for a time and naming one or two specific things to look at (for example "the Term 3 addition task: could we see the work sample?"). Never send it. Note the draft in the report.
9. **Teacher replies.** Look for replies to earlier drafts the parent sent. If a teacher proposes or confirms a time, add it to the calendar with the invitees, a short agenda (from `reading-results.md`) in the description, and the teacher's email as the location note. If the time is only proposed, add it as tentative and say so.
10. **Log everything** you handled (email ID, item title, files saved, events created, drafts made).
11. **Report.** If something needs action, send the parent a short message: actions first, with dates, then new dates added to the calendar, then any new results in one or two lines each. If nothing new, say nothing in a scheduled run unless settings ask for a heartbeat.

## Digest mode
One message, plain words, readable in a minute:
1. **Needs you** (forms, payments, things to bring, deadlines), with dates.
2. **Coming up** in the next two weeks (from the calendar events this skill created, plus anything in Compass's own calendar).
3. **Learning**: new results since the last digest, per child. For each: what it shows, whether there's any concern, and one practice idea.
4. **Waiting on you**: teacher drafts not yet sent, files that needed a download.
Then the Drive folder links. If nothing happened, send one line saying so.

## Backfill mode
List the child's learning tasks for the year, read every assessed rubric, save one PDF per task to both folders (in a `Continuous Reporting Rubrics` subfolder), save the semester reports, then write a one- or two-page year summary PDF (`reading-results.md` describes it). Log everything.

## Output conventions
- File names: `<Year> - T<term> - <Subject> - Rubric.pdf`, `<Year> - Semester <n> Report - <Year level>.pdf`, `<Year> - <Year level> - Year Summary.pdf`. Letters, digits, spaces and `. _ - ( )` only.
- Australian spelling, local time zone from settings, dates written out ("Tue 10 Nov").
- Be kind and factual about the child. Describe what the rubric says, not what the child "is". Never compare a child with classmates.
