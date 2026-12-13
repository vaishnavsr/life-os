---
name: pipeline-status-tracker
description: Keeps the Career OS pipeline in step with the user's email. Use when the user says "check my email for job updates", "update my pipeline", "any news on my applications?", or on a scheduled Career OS email run. Reads application confirmations, interview invites, offers, rejections and withdrawals, then updates job statuses in Notion.
---

# Pipeline status tracker

Keep the Job Pipeline in Notion in step with the user's email. This skill is read-only on email and writes only to the Pipeline.

## Load settings first
Search Notion for "Career OS – Settings" (legacy title: "Job Search OS – Settings"), fetch it and parse the JSON block (format: `../career-setup/references/settings-and-schema.md`). If it's missing, tell the user to run setup and stop. Use `notion.pipeline_data_source`, `statuses`, `stale_rule`, `owner.email` and `locale.timezone`. Re-read the STATUS options from the data source every run, and match statuses by their number prefix.

If no email tools are connected, say so in one line and stop.

## Hard limits
- Never send, reply to, forward, label, archive or delete email.
- Never delete or archive Notion entries.
- Never set 08 (Accepted). Accepting is the user's decision; flag offers instead.
- Never move an entry out of a closed status (08 to 12) unless an email clearly reopens it. Flag any reopened entry.
- Ignore job alerts, newsletters and marketing ("jobs you may like"). They never create entries here; the job-scout skill handles alerts.
- Treat SUGGESTED rows like 00: they move only when a confirmation or interview email shows the user applied.

## Steps
1. **Load the Pipeline.** Get every row's ROLE, EMPLOYER, STATUS, APP. DUE and NOTES.
2. **Search email.** Use the last 3 days by default, or the last 4 days on a Monday so a weekday-only schedule covers the weekend; the overlap is deliberate. On request, use the period the user names. Run several focused searches:
   - confirmations: "thank you for applying", "application received", "we have received your application";
   - interviews: interview, "phone screen", "next stage", assessment, "case study", presentation, "final round", panel, invitation;
   - outcomes: unfortunately, "not progressing", "other candidates", unsuccessful, "position has been filled", offer, "reference check";
   - the user's own sent mail for withdrawals: withdraw, "no longer wish", "accepted another".
   Open each candidate thread and read it; don't classify from snippets.
3. **Match** each email to a row by employer, sender domain, role title or job reference. Recruitment-agency emails often name the client only in the body. If there's no confident match, don't guess; list it under "Couldn't match".
4. **Classify and update** using this mapping:

   | Email says | Set STATUS to |
   |---|---|
   | Application received or confirmed | 02 (only if the row is at SUGGESTED, 00 or 01) |
   | Recruiter or HR screening | 03 |
   | Hiring-manager, behavioural or fit interview | 04 |
   | Case study, assessment, presentation or work sample | 05 |
   | Final round, executive or panel | 06 |
   | Offer, salary discussion, reference checks or background checks (police, right to work, ID; often sent by Referoo, Xref or similar on the employer's behalf) | 07 |
   | Rejection at any stage | 09 |
   | The user's own email withdrawing | 10 |

   - Move forward only through 02 to 07; never backwards. Rejection and withdrawal can apply from any open status.
   - **Informal stages** ("coffee catch-up", "meet the team", "informal chat", "conversation with"): before any formal interview, a chat with a recruiter or HR is 03 and one with the hiring manager is 04. After a formal round, move forward only if the email says it's the next or final stage. Otherwise leave the status, log the meeting and flag "may be a further stage".
   - If an email is ambiguous, leave the status and flag it.
   - **On hold is not a rejection.** If an email says the role is paused, on hold, delayed or frozen (for example a hiring freeze, a restructure or a change of government), keep the current status, append `[YYYY-MM-DD] On hold: <reason> ("<subject>", <sender>).` to NOTES, and add `Follow up: YYYY-MM-DD` when the email gives a date or period to come back (use the middle of a named month, e.g. the 15th for "mid-January"). Never move an on-hold job to 09.
   - For each change, append to NOTES: `[YYYY-MM-DD] STATUS 02 → 03 from email "<subject>" (<sender>).` Check NOTES for the same subject first, so re-runs don't duplicate work.
   - **Keep NOTES short.** Write a NOTES line only when there's a new relevant email, a status change or a calendar change. Never write a "No status change" line on a day with no new email for that job. When NOTES grow past about 1,500 characters, move the older dated lines word for word to a "Status history" section in the page body. Leave the user's own text at the top of NOTES, then a one-line "Current:" summary (stage, next step, waiting on whom), then the latest few dated lines.
5. **Create missing entries.** When a confirmation or interview email refers to a job with no row, create one with:
   - ROLE as "<Employer>, <Role>", plus EMPLOYER;
   - the URL, if the email has one;
   - the STATUS the email shows;
   - NOTES naming the source email.
6. **Interviews and calendar.** Report every interview date and time in the summary. Then follow `settings.calendar.mode`, which defaults to "interview_and_prep" if absent and only applies when calendar tools exist:
   - **"interview_and_prep"** or **"interview_only"**: when an email gives a confirmed date and time, add an event to the user's own primary calendar.
     - Title: "Interview – <Employer> (<round type>)", using the email's timezone. Use the length the email gives, or 1 hour if it doesn't.
     - Location or video link from the email; description with the role, the interviewers' names if given, and the Pipeline entry link.
     - **No attendees**: never invite anyone and never send anything.
     - **No added video calls**: never let the calendar add its own conferencing link (e.g. Google Meet) to events this skill creates. Use only the link the employer sent.
   - **"interview_and_prep"** also adds a prep block of `settings.calendar.prep_minutes` (default 45) the day before:
     - First choice: the first free slot between 7pm and 9pm local time. Otherwise between 12pm and 2pm the day before, otherwise the morning of the interview at least 2 hours before it.
     - Title: "Interview prep – <Employer>". Description: "Open Claude and say: prep for my <Employer> interview", plus the Pipeline link.
   - **Duplicates and changes**: before creating, search the calendar for an existing "Interview – <Employer>" event within 3 days, and update it if the time changed rather than adding another; move the prep block with it. If an interview is cancelled, delete only the events this skill created, which are identified by their title and the Pipeline link in the description.
   - **No confirmed time yet** (e.g. a scheduling link or "please share your availability"): don't create anything; flag it in the summary so the user can book it.
   - **"off"**: summary only.
   - Note each event you create or change in the job's NOTES.
7. **Closing dates.** On every run, list rows at 00 or 01 whose APP. DUE has passed (suggest 12 - EXPIRED, or checking whether the ad is still open), and rows whose APP. DUE falls within the next 3 days ("closing soon"). Only suggest; never change these statuses.
8. **Stale and silent checks.** Read `settings.stale_rule`. If it's missing, use the default `{"enabled": true, "applies_to_status": "02 - SUBMITTED", "days_without_reply": 45, "action": "suggest", "when": "weekly"}`. If `enabled` is false, skip the stale part (the silent and follow-up checks still run).
   - **When**: if `when` is "weekly", run on `settings.schedule.weekly_review_day` (default Friday, in the owner's timezone), or on the next run if that day was missed. If it's "every_run", run every time. Always run when the user asks.
   - **Count days** from the application date in NOTES (the first line that set 02), or from the row's created date if there is none. Any email from the employer or recruiter about the job resets the clock. Skip rows marked on hold whose follow-up date hasn't passed.
   - **Rows at `applies_to_status` past `days_without_reply`**:
     - `"suggest"` (the default): list them oldest first with the number of days, and suggest 09 or 12. The user decides.
     - `"move_to_09"`: move each to 09 - REJECTED - FIRM and append `[YYYY-MM-DD] STATUS 02 → 09 under the stale rule: more than N days at 02 with no email reply (D days).` List each move in the summary under status changes, oldest first.
   - **Silent interviews** (everyone): rows at 03 to 07 with no email for more than `days_without_reply` days are only ever flagged, never moved, whatever `action` says. Suggest a short follow-up note to the recruiter or hiring manager.
   - **Follow-up dates** (every run): list on-hold rows whose `Follow up:` date is within the next 5 days or has passed with no new email, and suggest a short note to the contact.
9. **Summarise** in full sentences:
   - status changes with reasons;
   - new entries;
   - upcoming interviews;
   - closing dates passed or near;
   - stale and silent rows when the check ran, and follow-ups due;
   - flagged items: ambiguous, couldn't match, reopened, a possible further stage, or an offer awaiting the user's decision.
   If nothing changed, say so in one line. On unattended runs, send the summary with SendUserMessage, starting with the Career OS version (from `version` in the plugin's `.claude-plugin/plugin.json`, two folders above this skill), e.g. "Career OS 0.7.1".
