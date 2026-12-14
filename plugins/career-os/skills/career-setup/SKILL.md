---
name: career-setup
description: Sets up Career OS for a new user from nothing, changes it later, and moves an existing Notion setup to Google. Use when the user says "set me up", "set up Career OS", "install Career OS", "install my job search system", "start my job search", "change my schedule", "change my Career OS settings", "move my Career OS to Google", or when another Career OS skill can't find the "Career OS – Settings" page. Creates the Google Drive folder and sheets (or a Notion workspace), reads the user's existing resumes into an experience library, builds a resume template, sets up the phone board and schedules the background runs.
---

# Career OS setup

Take a new user from "I have a Claude account and a Google account" to a working job-search system in one guided session. Keep everything in plain language. The user should never see database IDs, JSON or file paths unless they ask.

Read `references/settings-and-schema.md` and `references/google-storage.md` (in this skill's folder) before starting. Together they define the Settings JSON, statuses, the Google Drive layout and sheets, and the Notion workspace that every other Career OS skill depends on.

**Google is the default home from 0.8.0.** Everything the user owns (settings, experience library, pipeline, job files) lives in their own Google Drive. Notion is an optional extra: users who prefer it, or already use it, can keep everything there instead. Existing Notion users who say "move my Career OS to Google" follow `references/migration.md` instead of this setup.

Create a task list for the user with these stages, and tick them off as you go.

## Stage 0: Check what's already there
- Look for existing Settings: a Google Doc "Career OS – Settings" in Drive, then the Notion page "Career OS – Settings" (or the legacy "Job Search OS – Settings"). If either exists, this user is already set up: offer to repair missing pieces or change preferences, rather than creating a duplicate. If they're on Notion and want Google, follow `references/migration.md`.
- Check the connectors:
  - **Google Drive, Sheets and Docs** are needed for the default (Google) setup. If they're missing, tell the user to connect them in Claude's Settings → Connectors, or offer the Notion setup instead.
  - **Notion** is needed only if the user chooses Notion. If no Notion tools are available, the Notion option isn't offered.
  - **Email** is needed for automatic status tracking and job alerts. Gmail is supported. If no email tools are present, carry on and say status tracking will start once they connect it.
  - **Scheduling tools** decide whether background runs are possible. Check with ToolSearch for scheduled-task tools.
  - **Browser tools** (Claude in Chrome) are optional, used for logged-in job sites and library databases.

## Stage 1: Preferences (AskUserQuestion, at most 4 questions per round; then free-text follow-ups)
Ask (spread over two rounds if needed):
0. **Where should Career OS live?** "Your Google Drive (recommended: everything stays in your own Drive, with a board app on your phone)" or "Notion (if you already use it and prefer it)". Only offer Notion if it's connected. Record the answer; it decides Stage 2.
1. **Where are they job hunting?** This sets country, currency, spelling, page size (A4 or US Letter) and default job boards. Offer the common options; infer timezone from location, or confirm it.
2. **What level of roles?** E.g. graduate/junior, manager, senior manager/director, executive. This sets the age-bias rule. For manager level and below, never state total years of experience and list early-career roles without years. For clearly senior roles, years of experience may be used.
3. **Target roles, industries and locations.** Free text; this drives research sources, story selection and job-scout suggestions. Also ask whether there are any industries they'd want flagged before Claude drafts for them (e.g. for values reasons). Save those as `targets.check_fit_industries` with their reason as `targets.check_fit_rule`; leave both empty if none.
4. **Calendar**: when an interview invite arrives, should Claude add the interview and a 45-minute prep slot the day before, the interview only, or leave the calendar alone? Events go on their own calendar with no invitations. Only ask if calendar tools are connected; otherwise record "off" and mention they can connect Google Calendar later.
5. **Library or paid research databases?** E.g. IBISWorld through a state library, or a university database. Optional. Record how they access it (always through their own signed-in browser session; never store their password).
Then collect owner details for the resume header: full name, first name, preferred name (if they go by something else), phone, city, LinkedIn, website. Read these from their resume in Stage 3 where possible and only ask for what's missing. Store the phone in both international format (`owner.phone`) and national format (`owner.phone_local`), with `owner.phone_country`; cover letters use the national format for jobs in the same country and the international format for jobs abroad.
6. **Job alerts.** Ask whether Claude should suggest new roles from their job-alert emails (SEEK, LinkedIn, Indeed and so on). If yes, set `job_alerts.enabled` to true and offer to add a short `targets.watch_list` of careers pages. Suggestions arrive as SUGGESTED rows; nothing is drafted until they move one to 00 - INBOX. Then help them set the alerts up:
   - Ask which boards they use (SEEK, LinkedIn, Indeed, Jora, Ethical Jobs, government careers sites, recruiters' newsletters) and suggest alerts on each that fit their targets, with the search terms to use (e.g. "strategy manager", "transformation manager"). Record the boards in `job_alerts.boards`.
   - **Gmail users**: suggest signing up for alerts with a "plus" address such as `name+jobs@gmail.com`. Mail still arrives in their inbox, and a Gmail filter can label it "Career OS/Job alerts" and skip the inbox. Some sites (LinkedIn job alerts in particular) send only to the account's main address, so the filter should also match the alert senders. Claude can create the label if a label tool is available, but can't create Gmail filters: walk them through Gmail's Settings → Filters and blocked addresses → Create a new filter (To: the plus address, OR From: the alert senders) → Apply the label, and Skip the inbox if they want. Record `gmail_label`, `plus_address` and `senders`.
7. **Applications with no reply.** Ask: "When an application has had no reply for a while, should Claude just tell you, or move it to Rejected for you?" Save `stale_rule.action` as "suggest" (the default) or "move_to_09", with `days_without_reply` (default 45) and `when` ("weekly" by default, or "every_run").
7a. **Evidence for stories** (Google users with Gmail and Drive connected). Ask: "When we write up your career stories, may I search your Google Drive and Gmail for evidence, such as business cases, board papers or emails with the numbers? I'll only read, show you what I find, and link the ones you choose." Record `sources.search_drive` and `sources.search_gmail` (both false unless they say yes).
8. **Cover letter sign-off.** Ask: "How would you like to sign off your cover letters?" with options: your first name, your preferred name (show the one they gave), or your full name. Save the answer as `cover_letter.sign_off_name` ("first", "preferred" or "full"), and their preferred closing (default "Warm regards,") as `cover_letter.closing`. Mention that the closing paragraph will give their phone in bold and email in italics so recruiters can find them quickly, and record `cover_letter.emphasise_contact` (default true) if they'd rather turn that off.

## Stage 2a: Build the Google Drive home (the default)
Follow `references/google-storage.md` exactly:
1. Create the **Career OS** folder at the top of their Drive (or inside a folder they name), then `Templates`, `Stories`, `Driver trees` and `Jobs` inside it.
2. Create the **Pipeline** sheet in the Career OS folder (Drive `create_file` with the spreadsheet type and the folder as parent). In one Sheets `update_spreadsheet` batch: rename the first tab to `Pipeline`, write and freeze the bold header row, add the `Lists` tab with the statuses, add dropdown validation on STATUS from Lists and date validation on APP. DUE.
3. Create the **My Experiences** sheet the same way: tabs `Stories` (header frozen and bold) and `Lists` (STATE: Stub, Draft, Complete, Retired; SKILLS seeded with the seed options from the Notion schema; INDUSTRY empty), with dropdown validation on STATE.
4. Read both sheets back to confirm the headers and tabs.
5. Leave the Settings doc until the end of Stage 4, then write it (step 6 below), because its existence tells every skill the user is on Google.
6. **Settings doc**: create the Google Doc "Career OS – Settings" in the Career OS folder, with the JSON between `BEGIN SETTINGS JSON` and `END SETTINGS JSON` (every ID filled in, `storage.notion_mirror` false unless they also want Notion), then plain-language notes on what each part does. Read it back and check the JSON parses.
7. **How-to guide**: create a Google Doc "How to use Career OS" in the Career OS folder from `references/user-guide.md`, personalised with their job boards, board app and schedule.
Wherever the stages below say Notion (story entries, the Templates page, file uploads), Google users get the equivalent from `google-storage.md`: Stories rows and story docs, the `Templates/` folder, and files uploaded to Drive.

## Stage 2b: Build the Notion workspace (users who chose Notion)
Users who chose Google skip this stage. Users who want both get the Google home plus this workspace, with `storage.notion_mirror` true (see "Notion mirror" in `google-storage.md`).
- Ask where to put it: under a page they name, or as a new top-level page. If they don't mind, create it as a top-level private page.
- Also check whether the user already has a life or career structure (e.g. a "My Contribs" page, or Check / Change / Concentrate sections). If so, offer to build inside it and reuse their pages.
- Otherwise create the **Career OS** page with three callout sections (A. CHECK, B. CHANGE, C. CONCENTRATE), exactly as in the workspace layout in the reference. In order:
  1. the **My Experiences** database (under Check), using the schema exactly, including property descriptions and seed SKILLS options, with VALUE ($) in their currency where Notion supports it;
  2. the **Job Pipeline** database (under Change) with the 14 statuses in order (SUGGESTED first) and a board view grouped by STATUS;
  3. under the Job Pipeline page, "Templates – Resume & Cover Letter" and "Career OS – Settings";
  4. the **Career Check-ins** database (DATE, STATUS: Behind / Risk / Track, RESULTS, ACTIONS) and the placeholder pages Aspirations, Discussions, Networks, Profession, Voluntary and Creations, each with a one-line description of what it will hold;
  5. "How to use Career OS".
  Use the Notion create-database tool's own description for the exact schema syntax. Fetch each database after creating it to confirm its properties and get its collection:// URL.
- Write the Settings JSON with every ID filled in, followed by a plain-language explanation. Re-fetch it and check the JSON parses.
- Write the "How to use" page using the user guide in `references/user-guide.md`, personalised with their job boards and schedule.

## Stage 3: Read their existing resumes
- Ask for 1–3 recent resumes, uploaded to the chat (PDF or Word), or a link to a Notion or Drive file if those connectors exist. LinkedIn profile text pasted in also works. Old cover letters help too: they show the user's voice and sometimes hold achievements the resume left out.
- Extract:
  - **Owner profile**: contact details, education, certifications, and the full role timeline (title, employer, location, dates).
  - **Achievement stories**: each bullet or group of bullets that describes a distinct piece of work becomes one candidate story.
- Deduplicate across resumes. The same achievement often appears with different wording; keep the most specific version and merge numbers.
- Create one **My Experiences** entry per story (Google users: a Stories row, STATE Draft, with the source resume linked in SOURCES and the original wording in a story doc):
  - Fill MY ROLE, NO., YEAR, EMPLOYER, FIRM, INDUSTRY and LOCATION, and SUMMARY where the resume supports it.
  - Put the original resume wording in the page body under "Source (from resume)".
  - Draft BACKGROUND, CHALLENGE, ACTIONS and OUTCOME only from what the resume says. Leave anything unsupported blank.
  - Write "Questions for <preferred name>: …" in NOTES listing what's missing (value, team size, their personal part, outcome, the people side).
  - Convert currencies to theirs and note the original in NOTES.
  - Note that each number came from the resume, so later runs know its source.
- Tell the user how many stories you found and how many questions are waiting. Never invent numbers.

## Stage 4: Their resume template (their look, not ours)
Everyone has their own layout preference, so default to the user's own.
1. Ask: "Do you have a resume layout you like? If so, upload it as a Word file (.docx), plus a cover letter if you have one." Offer three choices:
   - **Use my own Word resume** (recommended whenever they have a .docx they like);
   - **Use a clean standard layout** (the builtin builder);
   - **Match the look of my PDF**: builtin, styled with the PDF's font and accent colour. PDFs can't be edited reliably.
2. **Own template**:
   - Run `../job-application-drafter/scripts/analyse_template.py their.docx`. If it warns about tables used for the main layout, text boxes or multiple columns, explain in plain words that this layout can't be refilled reliably. Offer either a builtin layout styled to match, or ask whether they have a simpler single-column version. A small table used only for an address block is fine; use `address_table`.
   - Choose one example paragraph for each kind: name, contact, heading, body, label, bullet, role_title, role_intro, and spacer if there is one. Use `doc.paragraphs` indices from the analysis; tables don't count in that numbering. Write the map in the format in `fill_template.py`'s docstring.
   - Test it on their real content: build a full resume from their profile and stories with `fill_template.py`. Render both their original and the result to images and compare them side by side. Fix the map until headings, dates, bullets, fonts and the footer match. The script turns hard-coded "1/3"-style page totals into live page counts.
   - **Cover letter**: if they uploaded one, map it the same way (date, address or address_table, subject, salutation, body, closing, signature, blank). If not, reuse the resume file as letterhead: set the cover_letter template to the resume file with name, contact and body prototypes from it; other kinds fall back to body.
   - Upload the template .docx files to the Templates page (Google users: the `Templates/` folder, uploaded unconverted). Save `template.mode = "own"` and the full map, with each `template` path replaced by the Notion file name, under `template.map` in Settings.
3. **Builtin or PDF look**: build a sample with `../job-application-drafter/scripts/build_docs.py`, using their page size and, where possible, their old resume's font and accent colour. Show it, adjust the fonts, colours, section names and order they ask for, and save `template.mode = "builtin"` with the style.
4. **Suggest improvements before locking it in.** Look at their own resume with fresh eyes and suggest anything that would make it stronger or easier to refill: a layout that breaks refilling, a missing summary, weak spacing, crowded sections. If their file can't be refilled cleanly, suggest a free, clean template instead. They decide.
5. Always show the final sample resume and cover letter as PDFs and get a thumbs-up before moving on.

## Stage 4b: Board on the phone (Google users)
Notion has its own board view; Google users get one from AppSheet, Google's no-code app builder, which reads and writes the Pipeline sheet. Claude can't create AppSheet apps through the connectors, so the user does a few clicks while Claude guides them, following the plugin's `board/appsheet-guide.md`. It takes about 10 minutes on a computer. It's free for personal use. Record `board.type = "appsheet"` and `board.url` (the app link, `https://www.appsheet.com/start/…`). The editor link (`editor_url`) and the phone install link (`install_url`, `https://www.appsheet.com/newshortcut/…`) are worth saving too, if they share them. If they'd rather skip it, record `board.type = "none"`: they can still use the sheet itself, on the Google Sheets app.

## Stage 5: Background runs (the user chooses)
Ask how hands-off they want to be, then create exactly what they pick. If scheduled-task tools are missing, skip to the last bullet.
- **Offer the default as a starting point**: one scheduled task, once a day on weekdays only (Monday to Friday, nothing on weekends), at about 7:37am in their timezone. Each run does these jobs in order:
  1. the email status check (pipeline-status-tracker);
  2. suggesting new roles from job alerts (job-scout), if `job_alerts.enabled`;
  3. drafting everything in the Inbox (job-application-drafter);
  4. tidying draft stories (story-interviewer, background-tidy mode).
  That's five runs a week, which fits within plan limits on scheduled runs.
- **Let them change any part**:
  - the time;
  - the days (e.g. adding weekends);
  - frequency, e.g. a separate email check two or three times a day. The minimum interval is usually hourly, and some plans cap scheduled runs per day, so warn if their choice could exceed that;
  - which jobs run automatically, e.g. email tracking only, with drafting on demand;
  - no schedule at all.
- **Create the tasks**:
  - use minutes off the hour (e.g. :07, :41, :23), and run in the cloud unless their library database or local folder needs their computer;
  - write each prompt as a standalone instruction that says where Settings live (the "Career OS – Settings" doc in Google Drive, or the Notion page), names the skill to invoke and states the hard limits (never send email, never submit applications, never type passwords), ending with a SendUserMessage summary whose first line names the Career OS version the run used (from the installed plugin's `.claude-plugin/plugin.json`);
  - tell them which approval setting each task got and, if runs will ask for approval, that they can switch the task to automatic approval in its settings.
- **Record the schedule in Settings**, including each task's ID, so it can be changed later.
- **Existing users without the newer settings**: when they say "change my Career OS settings", or another skill finds no `cover_letter` block or `owner.phone_local`, ask the sign-off question above once and fill in the missing fields. If the Pipeline has no SUGGESTED status, add it as the first option. Offer the job alerts and no-reply questions once if `job_alerts` or `stale_rule` are missing, and add job-scout to their scheduled task if they want it.
- **Say where every change landed.** After any settings change, tell the user in one line where it was saved: their Career OS – Settings doc in Google Drive, their Career OS – Settings page in Notion, or their scheduled task. Never say a rule is "updated" without saying where.
- **Later changes** ("change my schedule", "run drafting once a day", "pause the email check"): list the existing scheduled tasks and update or pause the matching ones. Never create duplicates. Then update the schedule in Settings.
- **If no scheduling tools exist**, explain that everything works on demand ("process my inbox", "check my email for job updates").

## Stage 6: Show them how to use it, then start
Explain in a few short lines:
- **Saving a job on the phone**:
  - Google users: in the board app, tap + and add the role, employer and link (status starts at 00 - INBOX), or share the ad to Claude and say "add this job".
  - Notion users: in the Seek, LinkedIn or Indeed app, tap Share, then Notion, choose the Job Pipeline database, and set STATUS to "00 - INBOX". For LinkedIn, also paste the job description into the page.
- **What happens next**: drafts appear at the next run (Google users: in the job's Drive folder, linked from the board), and statuses update from email on their own.
- **Adding stories**: say "let's add a story" any time, or paste a voice-memo transcript into the chat.
- **Role impact (optional extra)**: Career OS can work out, for each job, how the role probably drives the company's results, with a driver tree picture and questions to test at interview. The pictures need the free **Strategy Tools** plugin from the same marketplace (`strategy-tools@life-os`). Offer it in one line; if they say yes, tell them how to add it (in Claude's plugin settings, or `claude plugin install strategy-tools@life-os`). Without it, Career OS writes the same hypothesis in words. Save `role_impact` in Settings (`{"enabled": true, "depth": "auto"}` unless they say otherwise).
Then offer to start the first story interview right away, beginning with the story that has the biggest gaps or the most recent role. When they agree, invoke the story-interviewer skill.

## Rules
- Never type, store or ask for passwords. Library and job-site access always goes through the user's own signed-in browser session.
- Never send email or submit applications on the user's behalf.
- Don't create a second workspace or Drive folder if one exists; repair the existing one instead.
- Never move, rename, share or delete the user's own files in Drive or pages in Notion. Career OS creates its own and links to theirs.
- Keep the conversation non-technical. Describe what is being set up, not how.
