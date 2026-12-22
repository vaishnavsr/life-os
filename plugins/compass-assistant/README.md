# Compass Assistant

Part of [Life OS](../../README.md). For families whose school uses the **Compass** portal.

## The problem
Compass emails you "a news item has been posted" and nothing else, so every notice means signing in to find out what it says. School dates such as book week, the colour run, pupil-free days and excursions are scattered across notices and the Compass calendar, and they're easy to miss until the night before. Assessment results sit four clicks deep, and keeping a copy of them is a chore.

Most parents just want to know three things: **what's new, is there any concern, and what do we need to do?**

## What Compass Assistant does
Compass Assistant **greatly reduces how often you need to log in to Compass.** It uses your own signed-in browser on your computer to go into Compass, find what's relevant, and tell you.

- **An end-of-day summary.** Each school-day evening you get one short message with the day's news, what needs you (forms, payments, things to bring or wear, deadlines), what's coming up, and any new results. On Sunday there's a look-ahead for the week. Anything due today or tomorrow comes to you straight away.
- **School dates in your calendars, and your child's.** It reads every notice and the Compass school calendar, and adds what matters to the calendars of both parents and the child: "Book Week: wear your costume" on the day, with reminders five days before and the evening before so there's time to find one. Also pupil-free days (so you can arrange care), excursions, swimming, early finishes, concerts, parent-teacher interviews, term dates, and school council and staff meetings as "for your information" entries. No video-call links.
- **A digital record of the school years.** Every assessed learning task (rubric) and semester report is saved as a PDF in Google Drive.
- **What the results mean.** For each result: what it shows, whether there's any concern, and one or two 10-minute practice ideas for home. Once a year, a one- or two-page summary of trends.
- **A learning coach.** Each week, based on your child's latest results and your state's curriculum (the Victorian Curriculum in Victoria, NSW syllabuses, the Australian Curriculum in Queensland, SA, Tasmania, the ACT and the NT, and the WA Curriculum; in Years 11 and 12, the subject's study design or syllabus and past exams), it suggests two or three things to practise, with sample exercises, a game, and a printable practice sheet: about 10 minutes a day, aimed at moving each skill one level up and, over the year, towards the top of the scale. Take a photo of the finished sheet and send it; the coach marks it, gives an unofficial level, files the photo with the sheet in Drive, and keeps a progress tracker (a Google Sheet) of school results next to practice results for each skill. It's unofficial and never goes back into Compass. (Progress charts are planned for a later version.)
- **Your child's timetable in their own calendar.** With a child address, their daily classes go into a calendar of their own, so they, or a smart speaker or display, can see what's on each day without opening Compass. Classes never clutter the parents' calendars.
- **Help talking to the teacher, when it matters.** Only when a result is below the expected level, drops sharply, or the teacher raises a concern, it drafts a short email in your Gmail for you to check and send. When the teacher replies with a time, it books it in the parents' calendars with a short agenda.

It doesn't remove the need for Compass entirely. Payments, excursion consent, interview bookings and anything that can only be downloaded still happen in Compass, and the summary tells you when one is waiting.

> "Anything new from school?"
> "What's on at school this week?"
> "What did the excursion note say?"
> "Back up this year's reports."
> "What should he practise this week?"
> "Mark this." (with a photo of the practice sheet)

## See an example
- `skills/learning-coach/examples/` has two sample weekly plans for a child starting Year 1: "Race Week" (counting on around a race track, sharing wheels between cars) and "Takeaways and Sharing" (subtraction by crossing out bricks and strawberries, counting back on a track, sharing strawberries onto plates). The coach also looks at a library of worksheet, game and puzzle sites for ideas (`skills/learning-coach/references/example-sources.md`: Bridges Intervention, Math in English, SolveMe Mobiles, Love Maths, Mathematics Hub, CEMC Waterloo, Art of Problem Solving and Beast Academy), then writes fresh items for your child. Turn a plan into a colourful printable sheet with `python3 skills/learning-coach/scripts/make_practice_sheet.py <plan.json> sheet.pdf`.
- The tracker is a Google Sheet with four tabs: **Skills** (what's being worked on, the curriculum link, the latest school result, the latest practice result, the target and status), **School results** (every rubric criterion and report rating from Compass), **Practice log** (each marked sheet) and **About**. Senior students also get **Assessments** and **Errors** tabs.

## Recommended: give your child their own email address
At setup you're asked for every parent's email address (one or two) and, **optionally**, your child's own email address, for example a Gmail account you create for them.

- **With a child address (recommended):** your child's Google Drive holds the **master copy** of their school records, and they get their own calendar invites. When they're old enough to take over the account, their whole school history is already theirs, with nothing to transfer. A mirror copy goes into your Drive, shared with the other parent, so you see everything in one place.
  The first time, you sign in to your child's Google account and share one folder (for example their `Education` folder) with your own address as **Editor**. Setup tells you exactly what to click. After that, it's automatic.
- **Without one:** records live in your Drive, shared with the other parent, and invites go to the parents only. That's fine too; it's your choice.

## Install
1. In Claude, connect **Gmail**, **Google Drive**, **Google Calendar** and **Google Docs** under **Settings → Connectors**.
2. Install **Claude in Chrome** (or use Claude's built-in browser) and sign in to Compass in it once.
3. Add the marketplace and install the plugin. In Claude Code:
   ```
   /plugin marketplace add vaishnavsr/life-os
   /plugin install compass-assistant@life-os
   ```
4. Start a new chat and say **"set up Compass Assistant"**. Setup asks for the parents' and (optionally) your child's email addresses, finds your children in Compass, sets up the Drive folders, and schedules the checks and the end-of-day summary.

## Requirements
- A Claude plan with scheduled tasks and connectors.
- Your computer on, with the browser open, when scheduled runs happen. Compass has no public API for parents, so the assistant reads it through your own signed-in browser. If your computer is off, nothing is lost; it catches up next time.
- Python 3 with `reportlab` for the PDF records.

## Safety by design
- It never signs in for you, never types or stores a password, and never uses saved passwords. If Compass signs you out, it asks you to sign in.
- It never sends email, never pays, never gives excursion consent, never submits forms. It drafts and reminds; you decide.
- In scheduled runs it never downloads files; it reads them in the browser or lists them for you.
- The links in Compass emails carry access tokens; it never copies them anywhere.
- Your child's records stay in your family's own Google accounts. Nothing personal lives in this repository.
- Compass is a trademark of Compass Education. This plugin is an independent tool and isn't affiliated with or endorsed by Compass.

## Limits
- Compass changes its pages from time to time. If a step stops working, the assistant says what it saw so the skill can be updated.
- It reads what Compass shows; it doesn't replace the teacher's judgement.
- Built and first tested with a Victorian government primary school. It's written for any Australian state and any year from Foundation to Year 12: the coach reads each state's own curriculum (and, in Years 11 and 12, the VCE, HSC, QCE, SACE, WACE, TCE or ACT course documents), and results are read using each report's own legend. Tell us if something in your state reads differently.
