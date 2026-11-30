---
name: pipeline-status-tracker
description: Keeps the Career OS pipeline in step with the user's email. Use when the user says "check my email for job updates", "update my pipeline", "any news on my applications?", or on a scheduled Career OS email run. Reads application confirmations, interview invites, offers, rejections and withdrawals, then updates job statuses in Notion.
---

# Pipeline status tracker

Keep the Job Pipeline in Notion in step with the user's email. This skill is read-only on email and writes only to the Pipeline.

## Load settings first
Search Notion for "Career OS – Settings" (legacy title: "Job Search OS – Settings"), fetch it and parse the JSON block (format: `../career-setup/references/settings-and-schema.md`). If it's missing, tell the user to run setup and stop. Use `notion.pipeline_data_source`, `statuses`, `owner.email` and `locale.timezone`. Re-read the STATUS options from the data source every run, and match statuses by their number prefix.

If no email tools are connected, say so in one line and stop.

## Hard limits
- Never send, reply to, forward, label, archive or delete email.
- Never delete or archive Notion entries.
- Never set 08 (Accepted). Accepting is the user's decision; flag offers instead.
- Never move an entry out of a closed status (08 to 12) unless an email clearly reopens it. Flag any reopened entry.
- Ignore job alerts, newsletters and marketing ("jobs you may like"). They never create entries.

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
   | Application received or confirmed | 02 (only if the row is at 00 or 01) |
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
   - **"interview_and_prep"** also adds a prep block of `settings.calendar.prep_minutes` (default 45) the day before:
     - First choice: the first free slot between 7pm and 9pm local time. Otherwise between 12pm and 2pm the day before, otherwise the morning of the interview at least 2 hours before it.
     - Title: "Interview prep – <Employer>". Description: "Open Claude and say: prep for my <Employer> interview", plus the Pipeline link.
   - **Duplicates and changes**: before creating, search the calendar for an existing "Interview – <Employer>" event within 3 days, and update it if the time changed rather than adding another; move the prep block with it. If an interview is cancelled, delete only the events this skill created, which are identified by their title and the Pipeline link in the description.
   - **No confirmed time yet** (e.g. a scheduling link or "please share your availability"): don't create anything; flag it in the summary so the user can book it.
   - **"off"**: summary only.
   - Note each event you create or change in the job's NOTES.
7. **Closing dates.** On every run, list rows at 00 or 01 whose APP. DUE has passed (suggest 12 - EXPIRED, or checking whether the ad is still open), and rows whose APP. DUE falls within the next 3 days ("closing soon"). Only suggest; never change these statuses.
8. **Stale check.** Run it on `settings.schedule.weekly_review_day` (default Friday, in the owner's timezone), or when asked. List rows at 02 for more than 45 days with no email activity, oldest first with the number of days. Suggest 09 or 12, but only suggest; the user decides. If the scheduled run misses that day, do the check on the next run.
9. **Summarise** in full sentences:
   - status changes with reasons;
   - new entries;
   - upcoming interviews;
   - closing dates passed or near;
   - the stale list, on the weekly review day;
   - flagged items: ambiguous, couldn't match, reopened, a possible further stage, or an offer awaiting the user's decision.
   If nothing changed, say so in one line. On unattended runs, send the summary with SendUserMessage.
