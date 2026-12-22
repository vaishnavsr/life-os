# Reading Compass through the parent's browser

Compass has no public API for parents. Everything here runs in the parent's own signed-in browser session (Claude in Chrome, or the built-in browser), the same pages they would click through by hand. Work in a new tab and close it when done.

If any page shows a sign-in form, stop and ask the parent to sign in (use the browser's sign-in card when the tool offers one). Never type, autofill or store a password, and never use a saved password yourself.

Compass changes its pages from time to time. If a step below no longer matches what you see, take a screenshot, find the equivalent control, and note the change in the run report so this file can be updated.

## News items (the "a news item has been posted" emails)
- The email's **View news item** link (`/Communicate/News/AccessNewsItem.aspx?accessToken=...`) opens the post directly. Treat the link like a password: never paste it into a message, a log, a file or a URL you build.
- Read the post with the page-text tool. Attachments appear as buttons under the text (for example "Prep Newsletter 17th September 2026.pdf"). Clicking may download the file; in a scheduled run, don't. Instead read what the post says and list the attachment as "not opened" for the parent. In a live session, ask before downloading.
- Newsletters often link to Google Drive files shared with the parent's account (star words lists, notes). Those can be found through the Drive connector by title and copied into the records folder without downloading.

## A child's learning tasks
- The child's profile is `https://<school>.compass.education/Records/User.aspx?userId=<child id>`; the Learning Tasks tab is `#learningTasks`. The child ID is in settings.
- **Task list (fast):** in the page context, Compass's own page calls
  `POST /Services/LearningTasks.svc/GetAllLearningTasksByUserId` with a JSON body like
  `{"userId": <child id>, "page": 1, "start": 0, "limit": 200, "showHiddenTasks": false}`.
  The same call made from the page (same session) returns `d.data[]`, each with `id`, `name`, `students[0].rubricResults` (one entry per assessed criterion), `students[0].comments` (teacher comments, for example "Your child was absent from this task") and `students[0].submissions`. Use it to find tasks that are newly assessed: compare task IDs and the count of `rubricResults` with the log. This is read-only. Never call any Compass service that saves, submits, pays or consents.
- **Rubric (what the parent sees):** the IDs in `rubricResults` don't map cleanly to rubric columns, so read the rubric from the page itself. For each task: click the task name → **Feedback** → **View rubric**. The rubric is a grid; the teacher's assessment is the highlighted cell in each row. `scripts/extract_rubric.js` reads the grid (criteria, every level descriptor, and which cell is highlighted) into JSON. Close the rubric and task windows before the next task (Escape, or the close buttons).
- **Tasks graded without a rubric** (common in secondary school: a percentage, a grade or a score) carry the result in the task list itself: `students[0].results` (grading item name and value) and `students[0].comments`. Record those directly; there's nothing to click through.
- Some rubrics print their column headings out of order (for example Strengthening before Establishing). Always read the descriptor, not the heading, and say so in the record.
- To move a large result out of the page, write it into the page as plain text and read it with the page-text tool (the JavaScript tool truncates long return values). Reload the page afterwards.

## Semester reports
- Home page banner "Semester Report Available to View" and the child's **Reports** tab list them. They open as PDFs. Saving one needs a download: ask in a live session; in a scheduled run, list it as waiting. If the parent uploads the PDF to the chat or to the records folder, use that.

## The school calendar
School events, pupil-free days, excursions and the school's own calendar entries are in Compass's Calendar (top bar, `/Organise/Calendar/`). Many dates appear only here, never in a notice, so read it on every check.
- **Fast way (read-only):** from a Compass page in the same session, Compass's own calendar page calls
  `POST /Services/Calendar.svc/GetCalendarEventsByUser?includeEvents=true&includeExams=true&includeVolunteeringEvent=true&ExcludeNonRelevantPd=false&includeClubs=true&includeCompassExams=true`
  with a JSON body like `{"userId": <parent's Compass user id>, "homePage": true, "startDate": "YYYY-MM-DD", "endDate": "YYYY-MM-DD"}`. It returns `d[]`, each with `title`, `longTitleWithoutTime`, `start`, `finish` (UTC), `allDay`, `activityType`, `activityTypeName`, `location`, `description` and `guid`. Use the **parent's** user ID (from their "User Profile" link): it returns the school calendar plus their children's events.
  - `activityType` 1 (`StandardClass`) is the child's timetabled classes. These go to the **child's timetable calendar only** (see `calendar-rules.md`), never the parents'. Call with the child's user ID to get just that child's classes.
  - 2 (`Event`): excursions, swimming programs, celebrations, class parties. Usually relevant.
  - 5 (`Generic`): includes pupil-free and professional practice days. Relevant when it says pupil free, curriculum day or school closed.
  - Others (the school calendar, often with no type name): curriculum days, public holidays, orientation sessions, assemblies, school council, staff meetings, information sessions. Include them all (see `calendar-rules.md`); council and staff meetings go in as low-key "for your information" events.
  - Convert `start`/`finish` to the local time zone before use. Record each `guid` in the log so changes and duplicates are caught.
- **If that call fails** (Compass changes its services from time to time), open the Calendar page, switch to the month or list view, and read the entries with the page-text tool or screenshots.

## Events, consent and payments
The Events page lists excursions with consent and payment. Read it to remind the parent what's outstanding and by when. **Never** give consent or pay: those are the parent's to do in Compass.
