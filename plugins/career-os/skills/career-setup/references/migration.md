# Moving an existing Career OS from Notion to Google ("move my Career OS to Google")

For users who set up Career OS on Notion (0.7.x or earlier) and want Google Drive and Sheets to be the main store. Read `google-storage.md` first.

## Principles
- **Nothing in Notion is deleted, archived, emptied or renamed.** The Notion workspace stays exactly as it is, and the user decides later whether to keep the mirror running.
- **Reading Notion is safe; writing to it is not.** Steps 1 to 5 only read Notion. Step 6 (turning the mirror on) is the first step that writes to Notion, and it needs the user's yes.
- **The Drive Settings doc is created last.** Its existence switches every skill, including scheduled runs, to Google. Until it exists, the user's runs carry on on Notion, so a half-finished move changes nothing.
- Career OS creates its own folders and files. It reads the user's existing Drive files but never moves, renames or adopts them.
- Tell the user what is happening at each step in plain words, and keep a task list.

## Steps
1. **Check.** Confirm the Google Drive, Sheets and Docs connectors are connected, and that Notion Settings, My Experiences and the Job Pipeline can be read. Look for an existing "Career OS" folder in Drive from an earlier attempt: if there is one, ask whether to continue in it or start a new one (never delete the old one; the user can do that).
2. **Create the Drive layout and both sheets** as in `google-storage.md`: the Career OS folder and its subfolders, the Pipeline sheet (tabs Pipeline and Lists, header, validation) and the My Experiences sheet (tabs Stories and Lists). Copy the Notion STATUS options into Lists in their current order, and the existing SKILLS and INDUSTRY options.
3. **Copy My Experiences.** For every Notion entry:
   - copy every field into a Stories row;
   - set STATE from the story-interviewer rules (Retired, Stub, Draft or Complete);
   - if the page body has content (transcripts, "Source (from resume)", notes), create a story doc in `Stories/` with that text and link it in STORY DOC;
   - copy NOTES as they are;
   - put the Notion page URL in NOTION PAGE;
   - compute CHECK.
4. **Copy the Job Pipeline.** For every Notion entry, add a Pipeline row with a new JOB ID, STATUS LOGGED equal to STATUS, ADDED from the page's created date, CURRENT from the "Current:" line in NOTES (or a short summary of the latest line), and NOTION PAGE. Then, for **open jobs (SUGGESTED to 07)** that have been drafted or have files:
   - create the job folder;
   - download the attached APP - CV, APP - CL, APP - OTHER and ADD. INFO. files (fetch the page with file URLs and download straight away, because the URLs expire within minutes) and upload them to the folder (research files into `refs/`);
   - create Job details from the job fields, the page body (the research brief) and NOTES (dated lines become the status history);
   - create Links from any sources listed in the brief;
   - fill JOB FOLDER, RESUME and COVER LETTER.
   Closed jobs (08 to 12) get a row only, unless the user asks for their folders too.
   Copy the user's templates from the Notion Templates page into `Templates/`.
5. **Show a reconciliation** before going further: counts in Notion and in Google for stories (by state) and jobs (by status), open jobs with folders, files copied, and a list of anything that didn't copy, with the reason. Ask the user to look over both sheets. Fix what they point out.
6. **Ask about the mirror.** Explain that with the mirror on, Career OS keeps writing status changes and Drive links into their Notion Pipeline and My Experiences, one way, and that a card moved in Notion would be overwritten. New jobs saved to Notion with the share sheet are still picked up. Ask: "Shall I keep your Notion pages updated as a mirror while you try the Google version?" Record the answer in `storage.notion_mirror`. When it's on, the first mirror write adds the `Drive files:` line to each open job's page.
7. **Write the Settings doc**: the Notion settings JSON, plus the `storage`, `board`, `job_alerts`, `sources` and `research` blocks with every ID filled in, and the `notion` block kept. Read it back and check it parses. From this moment the user is on Google.
8. **Board.** Walk the user through the plugin's `board/appsheet-guide.md` on their real Pipeline sheet, and record `board.type` and `board.url`.
9. **Scheduled tasks.** List the user's scheduled tasks. Any prompt that names Notion IDs, the Notion Pipeline or My Experiences should be updated to read "Career OS – Settings" in Google Drive and use the Google stores. Show the user each change and update the task only after they say yes. Keep everything else in the prompt (their own rules and reminders) word for word.
10. **Optional questions** the Notion setup didn't ask: searching Drive and Gmail for story evidence (`sources`), a Gmail label and filter for job alerts (see career-setup).
11. **Summary**: what moved, where the folder and sheets are (links), whether the mirror is on, the board link, and which scheduled tasks changed. Say plainly that their Notion pages are untouched apart from the mirror, and that switching back means setting `storage` aside: rename the Drive Settings doc (for example to "Career OS – Settings (paused)") and the skills go back to Notion.
