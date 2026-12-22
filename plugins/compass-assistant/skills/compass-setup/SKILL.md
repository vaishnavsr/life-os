---
name: compass-setup
description: Sets up Compass Assistant (with its learning coach) for a family, or changes its settings later. Use when the user says "set up Compass Assistant", "set up my school assistant", "add my second child to Compass Assistant", "add my partner to Compass Assistant", "change how often I get school updates", "move my school records folder", or when the compass-assistant skill can't find the "Compass Assistant – Settings" doc. Asks for the parents' and (optionally) the child's own email addresses, finds the children in Compass, sets up the Google Drive record folders, the calendar invites, the end-of-day summary, and schedules the runs.
---

# Compass Assistant setup

Set up, or change, everything the `compass-assistant` skill needs. Work through the steps with the user in plain words. Do the work yourself wherever a tool allows; only hand a step to the user when no tool can do it (for example, sharing a folder that belongs to another Google account).

Set expectations once, early: Compass Assistant **greatly reduces** how often the parent needs to open Compass; it doesn't remove the need entirely. Payments, consent forms, interview bookings and anything that needs a download in a scheduled run still happen in Compass, and the assistant tells them when.

## Ask up front
Ask only for what you can't find yourself, in this order.
1. **Parents.** The email address of every parent or carer who should get the calendar invites and see the records: usually one or two. Note which one this Claude account runs as (the "running parent"); it does the Drive and calendar work.
2. **Children.** For each child: name, school, year level for the coming year.
3. **The child's own email address (optional, recommended).** Explain the choice in two or three sentences:
   - *With a child address* (for example a Gmail account the parent created for the child): the child's Google Drive holds the **master copy** of their school records, and the child gets their own calendar invites. When they're old enough to take over the account, their whole school history is already theirs, with nothing to transfer. The running parent keeps a mirror copy (shared with the other parent) so the parents still see everything in one place.
   - *Without one*: records live in the running parent's Drive only, shared with the other parent, and invites go to the parents only.
   Both are fine; it's the family's choice.
4. **School Compass address**, for example `https://<school>-vic.compass.education`. Usually findable yourself: open one of their Compass emails (`compass@compass.email`) and read the link's host. Never copy the rest of that link; it carries an access token.
5. **Where records go.** Offer to reuse an existing folder structure: search Drive for folders named after the child, "Education" or the school. If none, propose `<Child> / Education / <School> / <Year> - <Year level>` in both places.
6. **End-of-day summary.** Default: one summary each school-day evening (about 6:30 pm local time) of the day's Compass news, plus a fuller weekly look-ahead on Sunday evening. They can choose fewer (for example Monday, Wednesday and Friday). Checks for new Compass emails run in the background, default three times a day (about 8 am, 1 pm, 6 pm), and message the parent straight away only for something urgent (same-day or next-day action).
7. **Meeting threshold**: when should the assistant suggest a catch-up with a teacher? Default: only for a result below the expected level, a drop of two or more levels on the same skill, or a teacher comment that raises a concern.
8. **Video-call links** on calendar events: default none.
9. **State or territory** of the school (often in the Compass address, for example `-vic`), so the coach uses the right curriculum.
10. **Coaching** (on by default): a short weekly practice plan with a printable sheet in the Sunday look-ahead. Ask how many minutes a day and days a week suit the family (default 10 minutes, 3 to 5 days), and the child's interests to use in practice examples (for example Lego, cars, animals). Ask if there's any area the child is anxious about, so practice starts gently there, and whether the child has their own words for things (for example "takeaways" for subtraction).
11. **Child's timetable calendar** (only with a child address): offer to put the child's daily classes into a calendar of their own, so they (and a smart speaker or display) can see what's on each day without Compass. Classes never go on the parents' calendars.

## Steps
1. **Check the tools.** Gmail, Google Drive, Google Calendar and Google Docs connectors are needed, plus a browser signed in to Compass: Claude in Chrome (preferred) or the built-in browser. If a connector is missing, suggest it. If no browser is connected, explain that Compass has no public API for parents, so the assistant reads it through the parent's own signed-in browser, and that scheduled runs need that computer on with the browser open.
2. **Open Compass** in the browser. If it shows a sign-in page, ask the user to sign in (use the browser's sign-in card if available). Never type, autofill or store their password.
3. **Find the Compass user IDs.** On the Compass home page, each child's "Profile" link is `/Records/User.aspx?userId=<id>`, and the parent's own "User Profile" link gives the parent's ID (the school calendar is read with the parent's ID). Read the hrefs; don't guess.
4. **Drive folders.**
   - **With a child address (master copy in the child's Drive).** The assistant can only reach Drive as the running parent, so the first time, the parent signs in to the child's Google account (another Chrome profile or an incognito window is easiest) and shares one folder, for example the child's `Education` folder, with the running parent's address as **Editor**. Give them the three clicks: right-click the folder → Share → add the address as Editor → Send. Then find it under "Shared with me", and create the `<Year> - <Year level>` folder inside it.
     Tell them, briefly: files the assistant saves there are created by the running parent's account, so Drive counts them as the parent's until ownership is transferred; Drive lets the parent transfer ownership of the whole folder to the child in one go later.
   - **Parent mirror.** Create (or reuse) the same structure in the running parent's Drive. Share its top folder with the other parent as Editor. Drive connectors can usually only change sharing on folders they created; if sharing an existing folder is refused, do it through Drive's Share dialog in the browser (the user asked for it in setup, which is the go-ahead), then confirm with the folder's permissions.
4a. **Child's timetable calendar** (if wanted). The Calendar connector can't create calendars, so do it in the browser at calendar.google.com, signed in as the running parent: Other calendars → + → Create new calendar, named "<Child> – School timetable"; then its settings → Share with specific people → add the child's address with "Make changes to events". Read the calendar ID from its settings ("Integrate calendar") and record it. Tell the parents they can untick it in their own calendar list.
5. **Create the settings doc** "Compass Assistant – Settings" in the parent's records folder, with one JSON block in this shape (fill every ID; no passwords or tokens):
   ```json
   {
     "version": "0.3.0",
     "timezone": "Australia/Melbourne",
     "school": {"name": "", "compass_url": "https://<school>.compass.education"},
     "parents": [
       {"name": "", "email": "", "runs_assistant": true, "compass_user_id": 0},
       {"name": "", "email": "", "runs_assistant": false}
     ],
     "children": [
       {"name": "", "compass_user_id": 0, "year": 2027, "year_level": "Grade 1",
        "child_email": "",
        "master_copy": "child",
        "child_year_folder_id": "", "parent_year_folder_id": "",
        "timetable_calendar_id": "",
        "interests": ["Lego", "cars"], "gentle_areas": ["maths"], "words": {"subtraction": "takeaways"},
        "tracker_sheet_id": ""}
     ],
     "state": "VIC",
     "calendar": {"calendar_id": "primary", "extra_invitees": [], "add_video_links": false, "child_gets_meetings": true},
     "coach": {"enabled": true, "minutes_per_day": 10, "days_per_week": 4, "plan_day": "Sun"},
     "summary": {"daily_school_days": true, "local_time": "18:30", "days": ["Mon", "Tue", "Wed", "Thu", "Fri"], "weekly_look_ahead": "Sun"},
     "checks_per_day": ["08:00", "13:00", "18:00"],
     "meeting_threshold": "below_expected_or_two_level_drop_or_teacher_concern",
     "log_doc_id": ""
   }
   ```
   `tracker_sheet_id` is filled by the `learning-coach` skill the first time it runs. `gentle_areas` are areas the child is anxious about.
   `master_copy` is `"child"` when there's a child address and `"parent"` when there isn't (then leave `child_email` and `child_year_folder_id` empty). `extra_invitees` is for anyone else the family wants on school events (a grandparent who does pick-ups, for example).
   Also create a Google Doc "Compass Assistant – Log" next to it and record its ID in `log_doc_id`. The log lists every Compass email, news item, learning task and calendar event already handled, so nothing is reported or added twice.
6. **Backfill (offer it).** Offer to save this year's semester reports and all assessed learning tasks now, and to add the school's upcoming calendar (term dates, pupil-free days, events) to the family's calendars. If yes, run the `compass-assistant` skill in backfill mode, then a calendar sync.
7. **Schedule the runs.** With the scheduling tools in this session, create two scheduled tasks (check first that they don't already exist):
   - **Compass check**, at the `checks_per_day` times: "Run the compass-assistant skill in check mode." It must declare that it needs the user's computer, because it uses their signed-in browser.
   - **School summary**, on the summary days at the summary time: "Run the compass-assistant skill in summary mode." (Sunday's run is the weekly look-ahead.)
   Tell the user plainly which approval setting each task got.
7a. **First practice plan (offer it).** If coaching is on, offer to make this week's practice plan and sheet now with the `learning-coach` skill.
8. **Confirm** in a few lines: where the master copy and the mirror live, who gets invites, when the checks and summaries run, that it greatly reduces (not removes) the need to open Compass, and that it drafts teacher emails but never sends them.

## Changing settings later
Read the settings doc, change only what the user asked, keep the JSON valid, and update the scheduled tasks if times or days changed. Settings from 0.2.0 without `state`, `coach` or `timetable_calendar_id` still work: no coaching and no timetable until they're added. Settings from 0.1.0 (a single `calendar.invitees` list and `digest`) still work: treat `calendar.invitees` as the parents plus children to invite, and `digest` as the summary days; offer to update the doc to the 0.2.0 shape.
