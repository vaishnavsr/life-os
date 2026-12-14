---
name: job-scout
description: Suggests new roles from the user's job-alert emails and an optional watch list of careers pages. Use when the user says "find me new jobs", "any new roles?", "check my job alerts", "scout for jobs", or on a scheduled Career OS run. Adds a few well-matched roles to the Job Pipeline (Google Sheet or Notion) as SUGGESTED, each with a one-line fit note, so the user can move the ones they want to 00 - INBOX for drafting.
---

# Job scout

Turn the job-alert emails the user already gets (SEEK, LinkedIn, Indeed and others) into a short daily list of roles worth a look. The user decides; this skill only suggests.

## Load settings first
Find "Career OS – Settings" as described in `../career-setup/references/settings-and-schema.md` (Google Drive first, then Notion, legacy title "Job Search OS – Settings") and parse its JSON block. If it's missing, tell the user to run setup and stop. Use `notion.pipeline_data_source`, `targets`, `job_alerts`, `owner.email` and `locale`.

If `job_alerts.enabled` is false, say so in one line and stop. If no email tools are connected, check only the watch list, and say that alerts will be read once email is connected.

## Hard limits
- Read-only on email: never unsubscribe, label, archive, delete, reply or click apply.
- Never set 00 - INBOX, which triggers drafting. New rows always start at SUGGESTED.
- Never submit applications or contact employers or recruiters.
- Never type passwords. Sites that need a sign-in (SEEK and LinkedIn ad pages, for example) are read from the alert emails only, unless the user is present and already signed in through browser tools.

## Make sure the SUGGESTED status exists
Re-read the Pipeline's STATUS options. If there's no "SUGGESTED" option, add it as the first option (pink) with the data-source update tool, and mention it once in the summary. Never rename or remove the user's other options.

## Steps
1. **Load the Pipeline.** Get every row's ROLE, EMPLOYER, URL and STATUS, at every status, for duplicate checks.
2. **Read job alerts.** Search email from the same window the status check uses (the last 3 days, or 4 on a Monday so a weekday schedule covers the weekend), or the period the user names:
   - by label, if `job_alerts.gmail_label` is set;
   - by sender, using `job_alerts.senders` plus the usual job-alert senders of the boards in `targets.job_boards` (e.g. SEEK, LinkedIn, Indeed, Jora);
   - by subject words such as "job alert", "new jobs for you", "jobs matching".
   Open each alert and read every listing in it, not just the first few or the snippet. For each listing, note the title, employer (or "recruiter, client unnamed"), location, work type, salary if shown, closing date if shown, and the link.
3. **Check the watch list** (optional). Each entry in `targets.watch_list` is a careers-page URL or an employer name. Fetch URLs with WebFetch; for a name, find the employer's official careers page with WebSearch first. Skip any page that blocks automated reading or needs a sign-in; don't retry it and don't use workarounds. List skipped pages in the summary in one line.
4. **Filter.** Keep a listing only if it fits `targets`:
   - the role matches `targets.roles` or is clearly similar in substance and level (e.g. strategy, transformation or commercial roles for a strategy manager);
   - the level isn't more junior than `targets.level` (default: skip graduate, intern, junior and entry-level roles);
   - the location fits `targets.locations` (default: the owner's city, plus remote or hybrid roles they could do from there);
   - the industry fits `targets.industries`, or the role clearly uses the user's experience;
   - contracts shorter than `targets.min_contract_months` (default 6) are skipped;
   - anything matching `targets.exclude_terms` is skipped.
5. **Skip duplicates.** Drop a listing if the Pipeline already has the same URL, or the same employer with a similar title, at any status (including closed ones). Merge the same job seen in two alerts into one.
6. **Check fit.** If the employer is in one of `targets.check_fit_industries`, still suggest it, but start its fit note with "Check fit:" and the reason from `targets.check_fit_rule`.
7. **Rank and add.** Rank by fit: role match first, then industry, then how well the user's stories in My Experiences cover the main requirements. Add at most `targets.max_suggestions_per_day` (default 5) rows, best fit first:
   - ROLE "Employer, Role" (or "Recruiter (client unnamed), Role"), EMPLOYER, URL, APP. DUE if shown;
   - STATUS SUGGESTED;
   - NOTES: `[YYYY-MM-DD] Suggested from <source>. Fit: <strongest angle from their experience>; <main gap>.` Add "Recruiter listing, client unnamed" where it applies.
   If more listings fit than the cap allows, name the next few in the summary without adding them.
8. **Summarise** in full sentences: each suggested role with employer, title, closing date if known and its fit note; how many alerts and listings were read; how many were skipped and the main reasons; and any watch-list pages skipped. If no alerts arrived, say so plainly, because that usually means an alert stopped or is going to another address. Then tell the user that moving a row to 00 - INBOX gets it drafted at the next run.

## On Google storage
If the settings have a `storage` block, the Pipeline is the Google Sheet in `storage.pipeline_sheet_id`; follow `../career-setup/references/google-storage.md`. The steps above apply with these differences:
- **Load the Pipeline** from the sheet (do the Pipeline housekeeping first). SUGGESTED is already in the `Lists` tab; if it's missing, add it as the first status in Lists and mention it once.
- **Read job alerts** by `job_alerts.gmail_label` first, then `job_alerts.senders`, alerts sent to `job_alerts.plus_address`, and the usual alert senders of the boards in `job_alerts.boards` and `targets.job_boards`.
- **Add rows** with a new JOB ID, ROLE, EMPLOYER, STATUS SUGGESTED, STATUS LOGGED SUGGESTED, APP. DUE if shown, URL, ADDED and LAST UPDATED (today), and the fit note in CURRENT: `Suggested from <source>. Fit: <strongest angle>; <main gap>.` No job folder yet; that comes when the row is drafted.
- If the Notion mirror is on, create the matching Notion page too (see "Notion mirror").

## Unattended runs
Do every step without asking questions. Include the summary in the run's combined summary, or send it with SendUserMessage if this skill runs alone.
