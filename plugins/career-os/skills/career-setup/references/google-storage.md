# Career OS on Google Drive and Sheets

From 0.8.0, Career OS can keep everything in the user's own Google Drive: Settings, the experience library, the job pipeline and every job's files. Notion becomes optional: either not used at all, or kept as a one-way mirror.

Every Career OS skill follows this file when the user's settings have a `storage` block. **Settings without a `storage` block are Notion users: every skill keeps working on Notion exactly as before, and nothing in this file applies to them.**

## Which store a user is on

1. Search Google Drive for a Google Doc titled exactly **"Career OS – Settings"** (Drive connector `search_files`, `title = 'Career OS – Settings' and mimeType = 'application/vnd.google-apps.document' and trashed = false`).
   - Found: read it (Docs `read_doc`, or Drive `read_file_content`), parse the JSON between the lines `BEGIN SETTINGS JSON` and `END SETTINGS JSON`. If it has `storage.pipeline = "sheets"`, the user is on Google. Use this file.
   - Several found: prefer the one inside a folder named "Career OS"; mention the duplicates in the summary.
2. Not found, or no Google connectors: fall back to Notion ("Career OS – Settings", legacy "Job Search OS – Settings") as described in `settings-and-schema.md`.
3. Neither found: tell the user to say "set up Career OS", and stop.

A scheduled-task prompt may name the store directly (for example a Notion page ID). Follow the prompt if it does, but if it names Notion while a Drive Settings doc with `storage` exists, use Drive and say so in the summary, because the prompt is probably out of date.

## What the connectors can and can't do (tested December 2026)

- **Drive connector** (`create_file`, `update_file`, `trash_file`, `search_files`, `download_file_content`, `read_file_content`, `get_file_metadata`):
  - Creates folders (`application/vnd.google-apps.folder`), Google Docs and Sheets, and uploads binary files (.docx, .pdf, .png) byte-for-byte when `disableConversionToGoogleType` is true. Upload from a file in Claude's workspace with a file reference in `base64Content`; never type base64 out.
  - **Can't replace a file's contents.** `update_file` changes only the title, folder, description and lock. So any file Career OS needs to edit later must be a Google Doc or Sheet (edited with the Docs or Sheets connector), never a .md or .json file.
  - **Can only change, move or trash files it created.** The user's own existing files read fine but are read-only to it. So Career OS creates its own folders and files and never adopts, moves, renames or shares the user's files; it links to them in place.
- **Sheets connector**: reads and writes values, appends rows, and handles tabs, frozen headers, bold headers, dropdown and date validation in one `update_spreadsheet` batch. **Validation doesn't stop the connector**: it will write a value that isn't in a dropdown list without error. So every skill checks single-value fields against the `Lists` tab before writing.
- **Docs connector**: inserts text at the end of a document, deletes ranges and replaces text, so Google Docs can be appended to and rewritten in place.
- A Sheets cell holds at most 50,000 characters. Long text goes in a Google Doc.

## Drive layout

```
Career OS/
├── Career OS – Settings          (Google Doc: the JSON block every skill reads, then plain-language notes)
├── My Experiences                (Google Sheet: the experience library)
├── Pipeline                      (Google Sheet: one row per job; the board reads this)
├── Templates/                    (resume and cover letter .docx templates)
├── Stories/                      (one Google Doc per story for long text)
├── Driver trees/                 (company value driver trees, reused across jobs: <Country>/<Industry>/<Company> - <YYYY-MM>/ with outline.json and the picture)
└── Jobs/
    └── 2026-11 - Xero - Global Strategy Manager/
        ├── 2026-Resume-Xero-Global_Strategy_Mgr-JDS.docx / .pdf
        ├── 2026-Cover_Letter-Xero-Global_Strategy_Mgr-JDS.docx / .pdf
        ├── Job details               (Google Doc)
        ├── Links                     (Google Doc)
        ├── Interview coaching        (Google Doc, created by interview-prep)
        └── refs/
            ├── Annual report 2026.pdf
            ├── IBISWorld summary     (Google Doc; the PDF export only if the user's licence allows it)
            ├── Company driver tree.pdf / .png          (strategy in a nutshell + the tree, from value-driver-mapper)
            └── Role impact tree (hypothesis).png / .pdf
```

- **Job folder name**: `YYYY-MM - Employer - Role`, using the ADDED month. Remove `/ \ : * ? " < > |`. If a folder with that name exists for a different job, add the day (`2026-11-14 - …`).
- Job folders are created when a job is first drafted (or migrated), not when it's suggested.
- **Job details** (Google Doc), in this order, with the status history always last so new lines can be added at the end:
  1. role, employer, URL, closing date and current status;
  2. job description, responsibilities and requirements;
  3. employer summary and the research brief (company position and strategy, financials, industry forces, what the role is really for, the strongest angles);
  4. "<Company>: strategy in a nutshell", "How <company> makes money" and "How this role creates value (hypothesis)", with the questions to test it at interview, the story matches and links to the pictures (see `../job-application-drafter/references/role-impact.md`); interview-prep updates this section after debriefs;
  5. stories used, and things to check;
  6. **Status history**: one dated line per change, e.g. `[2026-12-10] 01 → 02 from email "Application received" (careers@xero.com)`.
- **Links** (Google Doc): research sources, one per line, `Title – URL – one-line note`.

## Pipeline sheet

Tab `Pipeline`, header row frozen and bold. Columns, in this order:

| Column | Holds |
|---|---|
| ROLE | "Employer, Role" (or "Recruiter (client unnamed), Role") |
| EMPLOYER | |
| STATUS | One of the statuses in `Lists` (dropdown) |
| APP. DUE | Closing date, written `YYYY-MM-DD` |
| URL | Job ad link |
| JOB FOLDER | Plain URL of the job's Drive folder |
| RESUME | Plain URL of the resume PDF |
| COVER LETTER | Plain URL of the cover letter PDF |
| CURRENT | One line: stage, next step, waiting on whom; fit note for SUGGESTED rows; `Follow up: YYYY-MM-DD` for on-hold jobs; "Job description needed", "Check fit: …", "IBISWorld pending" flags |
| ADDED | Date the row was added, `YYYY-MM-DD` |
| LAST UPDATED | Date Career OS last changed the row |
| JOB ID | Unique key: 8 random lowercase hex characters (the board app fills this for rows added there) |
| STATUS LOGGED | The status Career OS last recorded in Job details. Hidden in the board |
| NOTION PAGE | URL of the mirrored Notion page, when the mirror is on. Hidden in the board |

- Tab `Lists`, column A headed `STATUS`, then the statuses from `settings.statuses`, in order. Setup adds dropdown validation on STATUS from this range and date validation on APP. DUE.
- **Links are plain URLs, not `HYPERLINK` formulas.** Both Sheets and the board show plain URLs as tappable links, and the board app copies a formula from the row above into new rows, which would give a new job another job's folder link.
- **The sheet is the single source of truth for status.** Skills update the sheet first, then Job details, then the Notion mirror.
- **Rows without a JOB ID** (added by hand in Sheets): give them one before doing anything else with the row.
- **Changes made in the board app or by hand**: on every run, a row whose STATUS differs from STATUS LOGGED was changed by the user. Append `[YYYY-MM-DD] <STATUS LOGGED> → <STATUS> by you (board app or sheet)` to its Job details status history (if it has a job folder), update the mirror, and set STATUS LOGGED to STATUS. A SUGGESTED or blank STATUS LOGGED moving to 00 - INBOX is the user asking for a draft.
- **Writing a row**: find it by JOB ID, never by row number alone (the user may sort the sheet). Write only the cells that change. Set LAST UPDATED.
- **Before writing STATUS**: check the value is in `Lists`. If the user has renamed a status in `Lists`, match by number prefix (00, 01, …) and SUGGESTED by name, as on Notion.
- **Dates** may read back as `2026-12-24`, `24/12/2026` or `12/24/2026` depending on the sheet's locale. Use the sheet's locale (from `get_spreadsheet` properties) to read them, and always write `YYYY-MM-DD`.

## Pipeline housekeeping (every skill that loads the Pipeline does this first)
It's safe to repeat, so it doesn't matter which skill runs first:
1. Give any row without a JOB ID one.
2. If the mirror is on, copy in new jobs saved in Notion (see "Notion mirror").
3. For each row whose STATUS differs from STATUS LOGGED, log the change as above.
4. Check every STATUS against `Lists`. A value that isn't there (a typo made in the sheet) is left alone and flagged in the summary; never guess.

## My Experiences sheet

Tab `Stories`, header row frozen and bold, one row per story. Columns (same meaning as the Notion schema in `settings-and-schema.md`):

NO. | MY ROLE | EMPLOYER | YEAR | FIRM | PARENT ORG. | INDUSTRY | LOCATION | SKILLS | SUMMARY | BACKGROUND | CHALLENGE | ACTIONS | OUTCOME | ATTRIBUTES | VALUE ($K p.a.) | VALUE (%) | DIRECT REPORTS | REPORTING TO | LATERAL RELATIONS | STATE | SOURCES | SOURCE NOTES | STORY DOC | NOTES | LAST UPDATED | CHECK | NOTION PAGE

- **Multi-value fields** (FIRM, PARENT ORG., INDUSTRY, SKILLS) are comma-separated. Reuse values already in use; the `Lists` tab keeps the known ones (columns STATE, INDUSTRY, SKILLS) and gets new values appended when a story needs one.
- **STATE**: Stub, Draft, Complete or Retired, validated from `Lists`. It replaces working the state out from the fields; the story-interviewer rules for what each state means still apply. "Merged into #N" and "Split from #N" still go in NOTES.
- **SOURCES**: links to the original evidence (the user's Drive files, emails, published articles, resumes), one per line as `Title – URL`. Only sources the user confirmed.
- **SOURCE NOTES**: which figure or claim came from which source, e.g. `A$16M p.a.: "Product architecture business case.pptx", slide 12`.
- **STORY DOC**: URL of the story's Google Doc in `Stories/`, named `<NO.> – <MY ROLE>`, holding long text that doesn't belong in a cell: transcripts, "Source (from resume)" text, interview notes and older run-log lines.
- **CHECK**: the first 8 hex characters of the SHA-1 of the row's text fields (MY ROLE to ATTRIBUTES, joined with `|`), recorded by story-interviewer when it last tidied the row. If the current hash differs, or the story doc was modified after the latest run-log line, the user has changed something since.
- VALUE (%) is a decimal (0.25 for 25%). VALUE ($K p.a.) is in thousands per year in the owner's currency.
- The evidence rules (forecast versus realised, "Do not use yet", currency conversions with rate and year) apply unchanged.
- **Before writing STATE**: check the value against `Lists`.

## Settings doc

A Google Doc titled **"Career OS – Settings"** in the Career OS folder:

```
BEGIN SETTINGS JSON
{ … the full settings object … }
END SETTINGS JSON

What each part does
…plain-language notes for the user…
```

- The JSON is the same object as in `settings-and-schema.md`, plus the blocks below. The `notion` block stays when the mirror is on.
- **To change it**: read the doc with the Docs connector to get the start and end index of the JSON text, then in one `update_doc` call delete that range and insert the new JSON at the start index. Read it back and check it parses. Then tell the user it was saved in their Career OS – Settings doc in Google Drive.

New blocks:

```json
"storage": {
  "settings": "drive",
  "experiences": "sheets",
  "pipeline": "sheets",
  "files": "drive",
  "notion_mirror": false,
  "drive_root_folder_id": "",
  "experiences_sheet_id": "",
  "pipeline_sheet_id": "",
  "jobs_folder_id": "",
  "stories_folder_id": "",
  "templates_folder_id": "",
  "driver_trees_folder_id": "",
  "redraft": "new_file_and_trash_old"
},
"board": {"type": "appsheet", "url": "", "editor_url": "", "install_url": ""},
"job_alerts": {"enabled": true, "gmail_label": "Career OS/Job alerts", "plus_address": "", "senders": [], "boards": ["SEEK", "LinkedIn"]},
"sources": {"search_drive": false, "search_gmail": false},
"research": {"library_database": {"save_exports": false}},
"role_impact": {"enabled": true, "depth": "auto", "max_full_per_run": 3}
```

- `storage.notion_mirror`: when true, Career OS also keeps the user's Notion Job Pipeline and My Experiences in step, one way (see "Notion mirror").
- `storage.redraft`: how a redraft replaces a file (see "Redrafts"). `"new_file_and_trash_old"` is the only method in 0.8.0.
- `board.type`: `"appsheet"`, `"none"`, or `"notion"` for users who keep using Notion's board through the mirror. `board.url` is the app link (`https://www.appsheet.com/start/…`); `editor_url` and `install_url` (`https://www.appsheet.com/newshortcut/…`) are optional.
- `role_impact`: see `../job-application-drafter/references/role-impact.md`. Settings without the block behave as `{"enabled": true, "depth": "auto", "max_full_per_run": 3}`.
- `job_alerts.plus_address`: e.g. `name+jobs@gmail.com`, if the user signs up for alerts with one.
- `sources.search_drive` / `search_gmail`: whether story-interviewer may search the user's Drive and Gmail for evidence. Setup asks; both are false until the user says yes.
- `research.library_database.save_exports`: false saves a short written summary of licensed database reports in `refs/`; true also saves the PDF export, only for users whose licence allows it. Public documents (annual reports, investor presentations, regulator reports) are always saved as PDFs where they can be downloaded.

## Files and redrafts

- **New files**: build them in Claude's workspace, then upload with `create_file` into the job folder (`disableConversionToGoogleType: true`, `contentMimeType` matching the file). Upload the .docx and .pdf of each document. Put the PDF's link in RESUME or COVER LETTER.
- **Redrafts** (the user asks for changes after the first draft): upload the new version with the same name, then move the old file to Drive's trash with `trash_file` (Career OS created it, so it's allowed), then update RESUME or COVER LETTER, Job details ("[date] Resume redrafted: <what changed>") and the Notion mirror's links. Drive keeps trashed files for 30 days, so the old version can be restored from the bin.
- **Never fail a draft because of an upload.** If an upload fails, keep the files in the workspace, send them to the user if they're present, leave STATUS at 00 - INBOX with "Upload failed: <reason>" in CURRENT, and report it.
- **Templates**: the user's .docx templates live in `Templates/`. Download them with `download_file_content` each time they're needed. The map in `settings.template.map` names each file by its Drive file name.
- **Copies on the user's computer**: `local_folder` works as before.

## Notion mirror (one way, Google to Notion)

When `storage.notion_mirror` is true:
- After each change Career OS makes in the sheets, it makes the same change in Notion: STATUS, APP. DUE, and for jobs a `Drive files:` line at the top of the page body with links to the job folder, resume and cover letter. It doesn't upload files to Notion. Stories get their fields copied across, with the story doc linked in NOTES.
- New sheet rows get a new Notion page, and its URL goes in NOTION PAGE. Rows that already have a NOTION PAGE update that page.
- **The mirror only writes to Notion; it never reads changes back.** A card moved in Notion is overwritten at the next run. During a trial the user moves jobs in the board app or the sheet only.
- **One exception: new jobs saved in Notion.** So the Notion share sheet keeps working, each run looks for Pipeline pages created since the last run that no sheet row points to (no matching NOTION PAGE, URL, or employer and similar title). Each one is copied into the sheet once, with its NOTION PAGE filled in, and from then on the sheet manages it. Its STATUS is copied as it is (usually 00 - INBOX). Nothing else is ever read back from Notion.
- **Never delete, archive or empty Notion pages or databases**, even if a row disappears from the sheet. Report it instead.
- **Weekly difference check** (on `schedule.weekly_review_day`): compare STATUS, APP. DUE and ROLE for every row with a NOTION PAGE. List any differences in the summary, then set Notion to match the sheet (the sheet wins).
- If Notion is unreachable, carry on with Google and say in the summary that the mirror is behind; the next run catches up from LAST UPDATED.

## Saving a job from a phone (Google users)
- In the board app, tap + and fill ROLE, EMPLOYER and URL. STATUS starts at 00 - INBOX.
- Or share the ad to Claude and say "add this job".
- With the Notion mirror on, the Notion share sheet still works: new pages are copied into the sheet at the next run (see "Notion mirror").
