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
- Some rubrics print their column headings out of order (for example Strengthening before Establishing). Always read the descriptor, not the heading, and say so in the record.
- To move a large result out of the page, write it into the page as plain text and read it with the page-text tool (the JavaScript tool truncates long return values). Reload the page afterwards.

## Semester reports
- Home page banner "Semester Report Available to View" and the child's **Reports** tab list them. They open as PDFs. Saving one needs a download: ask in a live session; in a scheduled run, list it as waiting. If the parent uploads the PDF to the chat or to the records folder, use that.

## Compass calendar and events
- The Calendar (top bar) shows school events, pupil-free days and excursions. Read upcoming weeks when building the digest's "Coming up" section and when a notice mentions an event without a full date.
- The Events page lists excursions with consent and payment. Read them to remind the parent. **Never** give consent or pay: those are the parent's to do.
