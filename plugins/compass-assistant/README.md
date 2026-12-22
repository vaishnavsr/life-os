# Compass Assistant

Part of [Life OS](../../README.md). For parents whose school uses the **Compass** portal.

Compass emails you "a news item has been posted" and makes you sign in to find out what it says. Assessment results sit four clicks deep, and downloading them is a chore. Most parents just want to know: **what's new, is there any concern, and what should we do?** Compass Assistant does the clicking and tells you.

## What it does
- **Reads every Compass notice for you.** When a Compass email arrives, it opens the item in your own signed-in browser, reads the full text and attachments, and sends you only what matters: forms, payments, things to bring or wear, and deadlines.
- **Puts dates in your calendar.** Dress-up and theme days (with a reminder a few days ahead, so there's time to find a costume), pupil-free days (so you can arrange care), excursions, swimming, early finishes, concerts and parent-teacher interviews. It invites whoever you choose and doesn't add video-call links.
- **Keeps your child's records.** Every assessed learning task (rubric) and semester report is saved as a PDF in your Google Drive, and, if you like, a second copy in your child's own Google account, so when they're older their school history is already theirs.
- **Explains the results.** For each result: what it shows, whether there's any concern, and one or two 10-minute practice ideas for home. Once a year, a one- or two-page summary of trends across all of them.
- **Helps you talk to the teacher, when it matters.** Only when a result is below the expected level, drops sharply, or the teacher raises a concern, it drafts a short email in your Gmail for you to check and send. When the teacher replies with a time, it books it in your calendar with a short agenda.
- **A school update digest** on the days you choose (for example Monday, Wednesday and Friday): what needs you, what's coming up, and how each child is going.

> "Anything new from school?"
> "What did the excursion note say?"
> "Back up this year's reports."
> "How is my son going in maths?"

## Install
1. In Claude, connect **Gmail**, **Google Drive**, **Google Calendar** and **Google Docs** under **Settings → Connectors**.
2. Install **Claude in Chrome** (or use Claude's built-in browser) and sign in to Compass in it once.
3. Add the marketplace and install the plugin. In Claude Code:
   ```
   /plugin marketplace add vaishnavsr/life-os
   /plugin install compass-assistant@life-os
   ```
4. Start a new chat and say **"set up Compass Assistant"**. Setup finds your children in Compass, sets up the Drive folders, the calendar invitees, the digest days, and schedules the checks.

## Requirements
- A Claude plan with scheduled tasks and connectors.
- Your computer on, with the browser open, when scheduled checks run: Compass has no public API for parents, so the assistant reads it through your own signed-in browser. If your computer is off, nothing is lost; it catches up next time.
- Python 3 for the PDF records (`reportlab`).

## Safety by design
- It never signs in for you, never types or stores a password, and never uses saved passwords. If Compass signs you out, it asks you to sign in.
- It never sends email, never pays, never gives excursion consent, never submits forms. It drafts and reminds; you decide.
- In scheduled runs it never downloads files; it reads them in the browser or lists them for you.
- The links in Compass emails carry access tokens; it never copies them anywhere.
- Your child's records stay in your own Google Drive (and theirs). Nothing personal lives in this repository.
- Compass is a trademark of Compass Education. This plugin is an independent tool and isn't affiliated with or endorsed by Compass.

## Limits
- Compass changes its pages from time to time. If a step stops working, the assistant says what it saw so the skill can be updated.
- It reads what Compass shows; it doesn't replace the teacher's judgement.
- Built and tested with a Victorian government primary school. Other states' scales are read from each report's own legend.
