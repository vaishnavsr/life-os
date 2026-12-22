---
name: compass-setup
description: Sets up Compass Assistant for a parent, or changes its settings later. Use when the user says "set up Compass Assistant", "set up my school assistant", "add my second child to Compass Assistant", "change how often I get school updates", "move my school records folder", or when the compass-assistant skill can't find the "Compass Assistant – Settings" doc. Finds the children in Compass, sets up Google Drive folders (the parent's, and optionally each child's own Google account), the calendar rules, the digest days, and schedules the runs.
---

# Compass Assistant setup

Set up, or change, everything the `compass-assistant` skill needs. Work through the steps with the user, taking their answers in plain words. Do the work yourself wherever a tool allows; only hand a step to the user when no tool can do it (for example, sharing a folder that belongs to another Google account).

## What you need from the user
Ask only for what you can't find yourself.
1. **School Compass address**, for example `https://<school>-vic.compass.education`. Often in their Compass emails (`compass@compass.email`): open one and read the link host.
2. **Which children**, their year level for the coming year, and, if they want copies in the child's own Google account, that account's email address.
3. **Where records go** in the parent's Google Drive. Offer to reuse an existing structure: search Drive for folders named after the child, "Education" or the school. If none, propose `<Child> / Education / <School> / <Year> - <Year level>`.
4. **Who to invite to calendar events** (the other parent, the children's own accounts) and whether to leave out video-call links (default: leave them out).
5. **Digest days and time** (default Monday, Wednesday and Friday at about 6:30 pm local time), and how often to check for new Compass emails (default three times a day: about 8 am, 1 pm and 6 pm).
6. **Meeting threshold**: when should the assistant suggest a catch-up with a teacher? Default: only for a result below the expected level, a drop of two or more levels on the same skill, or a teacher comment that raises a concern.

## Steps
1. **Check the tools.** Gmail, Google Drive, Google Calendar and Google Docs connectors are needed, plus a browser that's signed in to Compass: Claude in Chrome (preferred) or the built-in browser. If a connector is missing, suggest it. If no browser is connected, explain that Compass has no public API for parents, so the assistant reads it through the parent's own signed-in browser, and that scheduled runs need that computer on with the browser open.
2. **Open Compass** in the browser. If it shows a sign-in page, ask the user to sign in (use the browser's sign-in card if available). Never type or store their password.
3. **Find each child's Compass user ID.** On the Compass home page, the child's "Profile" link is `/Records/User.aspx?userId=<id>`. Read the href; don't guess.
4. **Drive folders.**
   - Create (or reuse) the parent's folders. Folders the assistant creates are shared through their parent folder, so if the other parent should see everything, check the top folder's sharing. Drive connectors can usually only change sharing on files they created; if sharing an existing folder is refused, do it in the browser through Drive's Share dialog (the user asked for it during setup, which is the go-ahead), then confirm with the file's permissions.
   - **Child's own Google account (optional).** The assistant can only reach Drive as the parent. Ask the user to share one folder from the child's account (for example `Education`) with the parent's address as Editor. Then find it under "Shared with me" and create the same `<Year> - <Year level>` folder inside it. Explain that copies the assistant puts there are owned by the parent's account until ownership is transferred, which Drive allows in bulk later.
5. **Create the settings doc** "Compass Assistant – Settings" in the parent's records folder, holding one JSON block in this shape (fill every ID; no passwords or tokens):
   ```json
   {
     "version": "0.1.0",
     "timezone": "Australia/Melbourne",
     "school": {"name": "", "compass_url": "https://<school>.compass.education"},
     "children": [
       {"name": "", "compass_user_id": 0, "year": 2027, "year_level": "Grade 1",
        "parent_year_folder_id": "", "child_year_folder_id": "",
        "child_email": ""}
     ],
     "calendar": {"calendar_id": "primary", "invitees": [""], "add_video_links": false},
     "digest": {"days": ["Mon", "Wed", "Fri"], "local_time": "18:30"},
     "checks_per_day": ["08:00", "13:00", "18:00"],
     "meeting_threshold": "below_expected_or_two_level_drop_or_teacher_concern",
     "log_doc_id": ""
   }
   ```
   Also create a Google Doc "Compass Assistant – Log" next to it and record its ID in `log_doc_id`. The log lists every Compass email, news item, learning task and calendar event already handled, so nothing is reported twice.
6. **Backfill (offer it).** Offer to save this year's semester reports and all assessed learning tasks now. If yes, run the `compass-assistant` skill in backfill mode.
7. **Schedule the runs.** With the scheduling tools in this session, create two scheduled tasks (check first that they don't already exist):
   - **Compass check**, at the `checks_per_day` times: "Run the compass-assistant skill in check mode." It must declare that it needs the user's computer, because it uses their signed-in browser.
   - **School update digest**, on the digest days: "Run the compass-assistant skill in digest mode."
   Tell the user plainly which approval setting each task got.
8. **Confirm** in a few lines: where records go, who gets invites, when the checks and digests run, and that the assistant drafts teacher emails but never sends them.

## Changing settings later
Read the settings doc, change only what the user asked, keep the JSON valid, and update the scheduled tasks if times or days changed.
