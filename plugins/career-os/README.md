# Career OS

Part of **Life OS**. Career OS runs your career on Claude, your Google Drive and email (or Notion, if you prefer).

Save a job from your phone, and Claude researches the company, works out how the role creates value for it, drafts a tailored resume and cover letter, and files them in a folder for that job in your Google Drive. New roles are suggested from your job alerts, your application statuses update themselves from your inbox, and your experience library grows through short story interviews.

## What you need
- A **Claude** account. Free works when you ask; automatic runs need Pro or higher (see "Which Claude plan do I need?" below).
- A **Google** account: Gmail (for status tracking and job alerts), Google Drive, Sheets and Docs (where everything lives).
- Optional: the free **AppSheet** app on your phone, for a board of your jobs.
- Optional: **Notion**, if you'd rather keep everything there (as before 0.8.0), or want a copy there.
- Optional: **Google Calendar**, so interviews and prep slots are added for you.

## Which Claude plan do I need?

| | Free | Pro or higher |
|---|---|---|
| Setup, story interviews, drafting and email checks **when you ask** | Yes | Yes |
| Connecting Google (Gmail, Drive, Sheets, Docs) and Notion | Yes | Yes |
| **Automatic** weekday runs (scheduled tasks) | No | Yes |
| Library databases (e.g. IBISWorld) and LinkedIn ads through Claude in Chrome | No | Yes |
| Enough usage for regular applications | Tight: researching and drafting is heavy, so expect one or two applications before you hit the usage limit and have to wait for it to reset | Comfortable |

**Suggestion:** start on Free to try setup and draft a couple of applications by asking. Upgrade to Pro when you want it to run by itself every weekday. Pro plans may also cap how many scheduled runs start per day. The default schedule of one run each weekday stays well inside that.

## Install (5 minutes)
1. In Claude, open **Settings → Connectors** and connect **Gmail**, **Google Drive**, **Google Sheets** and **Google Docs** (and **Notion**, only if you want to use it).
2. Add the plugin. In Claude's plugin settings, add the marketplace `vaishnavsr/life-os` (https://github.com/vaishnavsr/life-os) and install **career-os**. Alternatively, upload the `.plugin` file you were sent. In Claude Code, run:

   ```
   /plugin marketplace add vaishnavsr/life-os
   /plugin install career-os@life-os
   ```
3. Start a new chat and say **"set me up"**.

Claude will then:
- ask a few questions: where you're job hunting, your level, and your target roles and industries;
- build a **Career OS** folder in your Google Drive, with an experience library sheet, a job pipeline sheet, templates, settings and a how-to guide (or a Notion workspace, if you choose Notion);
- help you set up job alerts, and a board app for your phone (AppSheet, about 10 minutes);
- read 1–3 of your old resumes and turn every achievement into a draft story;
- use your own Word resume as the template (or a clean standard layout if you prefer) and show you a sample;
- set up background runs on a schedule you choose. The default is once a day on weekdays only (email check, then job scout, then drafting, then story tidy) and nothing on weekends. Change any of it, then or later, by saying "change my schedule";
- start interviewing you about your stories to fill in the gaps.

## Already on Notion?
Nothing changes until you ask. Career OS 0.8.0 and later keep working on Notion exactly as before. When you're ready, say **"move my Career OS to Google"**: Claude copies your stories, jobs, files and settings into Google Drive and Sheets, shows you the counts side by side, and can keep your Notion pages updated as a one-way copy while you try it. Nothing in Notion is deleted.

## Day to day
- **Found a job?** Tap **+** in your board app and add the role, employer and link (it starts at **00 - INBOX**), or share the ad to Claude and say "add this job". Notion users: in the Seek, LinkedIn or Indeed app, tap **Share → Notion**, choose Job Pipeline and set STATUS to **00 - INBOX**.
- **Drafts appear** at the next run, with status **01 - DRAFT**: the resume, cover letter, a Job details doc with the research brief, and a Links doc, all in the job's Drive folder (pictures such as driver trees go in its `refs` folder). Review them, ask for tweaks, then apply yourself.
- **Cover letters** answer why this company, why this role and why now, and why you, in natural prose on one page. They open with something you noticed about the business, written as an outside observation from its own published material rather than a diagnosis of it, and use published facts only; your own estimates are kept for the interview. Prefer a bolder opening? Set `cover_letter.hook_style` to `direct`.
- **Strategy in a nutshell, then role impact**, in every brief. First, three plain answers about the company: what problem it solves, for whom, when and where; why its customers think it's better; and how it keeps delivering that. Then the role impact hypothesis: how the role probably drives the company's results, traced from what the role does to the drivers it moves and up to profit, with 3–5 questions to test it at interview and the stories of yours that fit. With the free **Strategy Tools** plugin from the same marketplace, it comes with a company driver tree and a focused "role impact" tree picture; without it, it's written in words. It's always labelled as a hypothesis, and interview prep updates it after each interview.
- **New roles are suggested** from your job-alert emails as SUGGESTED rows, each with a fit note. Move the ones you want to 00 - INBOX to have them drafted.
- **Statuses update** from your email: screening, interviews, case studies, offers and rejections. Applications with no reply for a while are listed (or, if you choose, moved to Rejected), and "on hold" emails are kept open with a follow-up date.
- **Track it on your phone.** The AppSheet board groups your jobs by status; tap a job to move it, open its files or add a note. The Pipeline sheet is the master copy, and the board and Notion (if you keep the copy) follow it.
- **Add stories** any time by saying "let's add a story", or by pasting a voice-memo transcript.

## How Career OS is organised: Check, Change, Concentrate
Life OS splits every life area into three parts. Spend about 80% of your effort on **Concentrate**, the everyday work, and about 20% on **Check** and **Change**.

| Part | What it's for | In Career OS | Status |
|---|---|---|---|
| **Check** | Periodic measurement against whole-of-career targets | Aspirations (your why, values and requirements), Achievements (experience library), career check-ins | Achievements available; aspirations and check-ins coming |
| **Change** | Adjusting course when a check shows you're off track | Discussions (reviews and one-on-ones), Networks, Job Pipeline, Interviews | Job Pipeline and interview prep available; networks and discussions coming |
| **Concentrate** | The everyday work | Profession, Voluntary, Creations | Achievement log coming |

## Skills in this plugin

| Skill | What it does |
|---|---|
| career-setup | One-time setup from nothing; also changes settings and your schedule, and moves a Notion setup to Google |
| story-interviewer | Interviews you and writes structured stories (background, challenge, actions, outcome), finding evidence in your Drive and Gmail if you allow it |
| job-scout | Suggests new roles from your job-alert emails and an optional watch list of careers pages |
| job-application-drafter | Research, strategy in a nutshell, role impact hypothesis, resume and cover letter for every job in the Inbox |
| pipeline-status-tracker | Reads email, moves jobs through the pipeline, and adds interviews and prep slots to your calendar |
| interview-prep | Prepares you for and debriefs each interview, one job at a time, using the interview coach and your own stories |
| interview-coach | Noam Segal's Interview Coach, bundled with credit (see below) |
| business-concept-map | Maps how any business works on one page: business model, market chart, and the forces that make it grow or shrink |
| one-page-venture-plan | Interviews you and builds a one-page plan for a new venture, then reviews it each quarter |

## Interview prep and debriefs
Say "prep for my Canva interview", "mock interview for the Xero role" or "debrief my interview". Claude gives the interview coach only that job's research and your most relevant stories. It saves the coaching progress in an "Interview coaching" doc in that job's Drive folder (or a page under the job in Notion), so each job's prep stays separate. For debriefs, chat with Claude, paste a voice-memo transcript, or paste a meeting transcript. Improvements to your stories are offered back to My Experiences, never written without your okay.

## Credits
The interview coaching is **Interview Coach** by Noam Segal (https://github.com/noamseg/interview-coach-skill), included unmodified under the MIT licence. See `skills/interview-coach/LICENSE` and `UPSTREAM.md`.

## What's new
- **0.9.0**: one-page business concept maps and venture plans, when you ask for them.
- **0.8.3**: cover letters show a point of view without presuming (an outside observation, published facts only).
- **0.8.2**: a strategy in a nutshell before the role impact; driver tree boxes in plain terms, money in $.
- **0.8.1**: a role impact hypothesis for every job, used in the cover letter and interview prep.
- **0.8.0**: Google Drive and Sheets as the home, the AppSheet phone board, and moving from Notion.

See the [changelog](CHANGELOG.md) for everything added, changed or removed in each version.

## Safety by design
- Claude never sends email, never submits applications, and never types or stores your passwords.
- Library databases (like IBISWorld through a state library) are used only through your own signed-in browser session.
- Every automatic status change is logged with the email that caused it.
- Career OS only creates its own files and folders in your Drive. It reads your other files (for example to find evidence for a story, if you allow it) but never moves, renames, shares or deletes them, and it never deletes anything in Notion.

## Licence
MIT.
