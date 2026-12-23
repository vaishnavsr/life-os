---
name: job-application-drafter
description: Researches saved jobs and drafts a tailored resume and cover letter for each. Use when the user says "process my inbox", "draft my new jobs", "do the Canva job (any employer name)", pastes a job ad URL asking for an application, or on a scheduled Career OS drafting run. Saves the files to the job's Google Drive folder (or Notion) and moves the job to 01 - DRAFT.
---

# Job application drafter

Turn each job the user saved to their Job Pipeline into a researched brief, a tailored resume and a cover letter, ready for them to review and submit.

## Load settings first
Find "Career OS – Settings" as described in `../career-setup/references/settings-and-schema.md` (Google Drive first, then Notion, legacy title "Job Search OS – Settings") and parse its JSON block. If it's missing, tell the user to run setup ("set up Career OS") and stop. Use from it: the owner details, locale (currency, spelling, page size), notion IDs, writing_rules, cover_letter, age_bias, targets, template, research, role_impact and local_folder. Re-read the Pipeline STATUS options from the data source.

## Standing rules
- Follow every entry in `settings.writing_rules`.
- Money goes in the owner's currency. Show converted figures as local currency first with the original in brackets, and check each experience entry's NOTES for currency caveats.
- **Age bias**: if `age_bias.state_total_years` is "senior_only", state total years of experience only when the job title contains one of `age_bias.senior_titles`. Never put years on the early-career line unless `early_career_years` is true.
- Resume 2 pages maximum; cover letter 1 page.
- Never invent experience, numbers, employers or credentials. Only use what's in My Experiences or the owner profile.
- No generic claims such as "uses AI tools daily" or "strong communicator". Name the specific thing the user built or did, taken from My Experiences, or leave the claim out.
- No filler claims that add nothing, such as "I understand banking" or "I'm a strong communicator". Let the evidence make the point.
- **Describe the decision work, not the paperwork.** Never write "wrote board papers" or "prepared executive papers" on its own. Say what the user did to reach the recommendation (laid out the options, weighed payoffs and risks, recommended a path) and what was then decided.
- **Say what an endorsement led to.** "Endorsed by the GM" isn't enough: add what followed, such as initiatives set up, workstreams assigned, a plan being delivered or a campaign launched, using only what My Experiences supports.
- Resume bullets are short and plain, with one point each.
- **Name the context first.** Every sentence or bullet that starts a new example says where it happened (the employer, client or organisation), for example "In the Navy, I led 16 junior sailors…" or "At AGL, I…", so it reads clearly on its own. Never start an example with a bare "I led…" that relies on the sentence before. This applies to resumes, cover letters and selection criteria responses.
- Never submit an application or contact an employer.

## Steps
1. **Find work.** Query the Pipeline for STATUS = 00 - INBOX unless the user named a job. Never draft SUGGESTED rows; those wait for the user to move them to the Inbox. List them in one line and start. If the user is present and more than 5 are waiting, ask whether to do them all.
   - **Check fit first.** If the employer is in one of `targets.check_fit_industries`, don't draft. Leave the job in 00 - INBOX, write `Check fit: <reason from targets.check_fit_rule>. Waiting for a go-ahead before drafting.` in NOTES (once), and list it in the report. Draft it once the user says to go ahead, or if NOTES record their go-ahead.
2. **Capture the ad.** Prefer job text pasted in the page body or NOTES. Otherwise fetch the URL with WebFetch, following these rules:
   - **Sites that block automated fetching**: SEEK always blocks it, and LinkedIn and Indeed need a signed-in browser. For these, use the browser tools if they're available. Otherwise don't fetch at all; go straight to "Job description needed".
   - **No daily retries.** If NOTES already say "Job description needed", don't fetch again unless the URL has changed or text has since been pasted. Leave the job in 00 - INBOX and list it in the report.
   - **"Filled" or "expired" pages are a flag, not a verdict.** Careers sites often show a "this job has been filled" page to automated visitors while the ad is still live. If the user pasted the ad text, carry on drafting and write in NOTES: "Careers page showed 'filled' when fetched automatically; check it is still open before applying". If there's no pasted text, leave the job in 00 - INBOX with the same note and ask for the text.
   - If you can't get the ad, leave the job in 00 - INBOX, write "Job description needed: paste it into the page" in NOTES, and move on.
   Fill EMPLOYER, URL, JOB DESC., RESPONSIBILITIES, REQS. and APP. DUE. If a date in the ad isn't labelled, treat it as the closing date and say so in NOTES. Also note whether the ad asks for a response to **selection criteria** (see the cover letter section in step 5).
3. **Research.** See `references/research-sources.md`. In short:
   - the company's latest annual report, results or investor presentation, or website and news for private firms;
   - the industry regulators and bodies for the user's country;
   - the library database if `research.library_database.enabled` and browser tools are available, through the user's already signed-in session only. Never type a password. If it's unavailable, write "<name> pending" in NOTES.
   Write EMPLOYER DESC. as one paragraph in the owner's currency. Write a full-sentence brief in the page body covering:
   - the company's position and strategy;
   - financials;
   - industry forces;
   - what the role is really for;
   - the three strongest angles for this user.
   Attach useful public files (annual report PDFs) to ADD. INFO.
3b. **Role impact hypothesis** (unless `role_impact.enabled` is false). Follow `references/role-impact.md`: write the company's strategy in a nutshell (what problem it solves, for whom, when and where; why its customers think it's better; how it keeps delivering that), get the company's driver tree from the value-driver-mapper skill (Strategy Tools plugin), reusing a recent one where it fits; find the hiring manager's branch; draw a focused tree with the role's drivers marked; and write "How this role creates value (hypothesis)" with 3–5 questions to test it at interview. Add the story matches once step 4 has picked the stories. Scale the depth to how ambiguous the role is. Always label it as a hypothesis, with its evidence and confidence. If the mapper isn't available, write it in words only. Add "<Company>: strategy in a nutshell", "How <company> makes money" and the hypothesis to the page body after the brief, in that order, and attach the pictures to ADD. INFO.
4. **Pick stories.** Query My Experiences and map the job's requirements to the strongest stories. Prefer recent, quantified and relevant ones. Note in the brief which stories you used.
   - Skip retired entries, whose NOTES say "Merged into" or "Superseded by".
   - Never use a figure that NOTES flag as "Do not use yet".
   - Write forecast benefits as forecasts ("a forecast benefit of about A$5.6M"), never as results delivered.
5. **Draft.** Write the content, then build the files:
   - **own mode** (`template.mode` = "own", the default when the user supplied a Word file): fetch the Templates page with include_file_urls=true. Download the template .docx files straight away, because the URLs expire in minutes. Write `map.json` from `settings.template.map`, setting each `template` path to the downloaded file. Write the content JSON (same format as build_docs.py) and run `scripts/fill_template.py map.json content.json OUT_DIR`. This keeps the user's fonts, spacing, shading and header/footer exactly. Optional map keys handle layout rules: `section_spacer` and `spacer_before` add a blank line before chosen sections, `capabilities_align` centres the capabilities paragraph, and `capabilities_nowrap` keeps each capability on one line. Headings, role titles and intros are always kept with the next paragraph. `early_career` can be a list of lines to break it evenly.
   - **builtin mode** (`template.mode` = "builtin"): write a content JSON and run `scripts/build_docs.py content.json OUT_DIR` (format in the script's docstring), passing `style` from settings (font, accent_hex, page_size) and the owner contact details.
   - **script mode** (legacy): download the template and reference build script from the Templates page, adapt the script's content sections and run it.
   - **Fill to the page limit.** If the resume's last page ends well short (less than about two-thirds full), add more relevant stories from My Experiences, such as extra bullets under existing roles, especially older work that matches the job, until it is close to full. Never pad with weak or irrelevant material, and never exceed the limit.
   - **Resume content, any mode**:
     - Summary, a 3–4 line positioning statement tailored to the job;
     - Selected impact, 2 bullets with the biggest relevant numbers;
     - Core capabilities, 6–10 phrases echoing the job's language;
     - Professional work history: most recent roles first, 1–4 bullets each, older roles trimmed;
     - Early career, one plain line;
     - Education.
   - **Cover letter**: one page whose job is to make the reader study the resume and call the user. Write natural, articulate prose with varied sentence length; avoid a run of short, clipped sentences. Five paragraphs:
     1. **Opening hook** (two or three sentences): what the user noticed about the business and the challenge it seems to face, why the role interests them, and what they bring. Base it on the role impact hypothesis (step 3b) where there is one. This is the reason to keep reading. See **Grounded, not presumptuous** below for how to phrase it.
     2. **Why this company**: the business and that challenge, using the research and the strategy in a nutshell, ending where it fits on something the user would like to understand or explore with them.
     3. **Why this role, and why now**: what about this specific role interests the user at this point in their career.
     4. **Why me**: what they would bring, with evidence and numbers from My Experiences. Lead with the stories that matched the role's drivers in step 3b.
     5. **Close**: invite contact. If `cover_letter.contact_in_close` is true (the default), give the phone and email, then end with "I look forward to hearing from you."
     - **Grounded, not presumptuous** (applies when `cover_letter.hook_style` is `"grounded"`, the default). The reader knows their business far better than any outsider, so the letter shows curiosity and a point of view without telling them what their business is:
       - Start from the evidence, not the conclusion: what the user read or noticed in the employer's own material ("Reading <company>'s latest annual report, I was struck by…"), then the observation.
       - Mark it as an outside view: "from the outside", "looks to me like", "as I read it". Never "your key challenge is…" or "I suspect your problem is…".
       - Use only **published facts** in the letter (annual report, the ad, the regulator, reputable news), ideally in the employer's own terms. Keep the user's own estimates and derived figures (e.g. from the driver tree) **out of the letter**: they become interview talking points, where the user can show the working and invite correction. Note them in Job details under the role impact section.
       - One observation, not a list of problems. Link it to what the ad itself says the role is for.
       - Close the company paragraph with genuine curiosity where it fits ("I would be keen to understand how the team is setting its priorities for the next phase").
       - If `hook_style` is `"direct"`, the hook may state the user's hypothesis more firmly, but it is still the user's view, never inside knowledge, and estimates are still labelled as estimates.
     - **Phone format**: if the job is in the same country as `owner.phone_country`, use `owner.phone_local` (no international prefix). If the job is in another country, use `owner.phone` in full international format. Work out the job's country from the ad's location; for remote roles, use the employer's country.
     - **Emphasis**: if `cover_letter.emphasise_contact` is true (the default), wrap the phone in `**…**` (bold) and the email in `*…*` (italic) in the content JSON; both builders honour these markers.
     - **Sign-off**: closing line from `cover_letter.closing`, then the name chosen by `cover_letter.sign_off_name` ("first" → `owner.first_name`, "preferred" → `owner.preferred_name`, "full" → `owner.name`). If the setting is missing, use the preferred name and suggest the user picks one in "change my Career OS settings".
   - **Address block**: keep each line short, because address boxes are narrow. Split long titles over two lines, e.g. "General Manager" then "Finance, Strategy and Risk".
   - **Selection criteria variant.** Public-sector and some university and not-for-profit ads ask applicants to "address the key selection criteria" (or "selection criteria", "capability framework" or "the criteria in the position description"). Look in the ad and any position description in ADD. INFO. When criteria are required:
     - **The ad's instructions come first.** If it sets a format or length, e.g. "a two-page statement" or "no more than 300 words per criterion", follow it exactly, even where that overrides the 1-page cover letter rule.
     - **If it gives none:** keep the cover letter to 1 page, with a short opening paragraph, then one bold criterion heading per criterion, each followed by 2–4 sentences of evidence (situation, what the user did, result with a number), then a one-line close. If there are more than about five criteria, or they won't fit on one page, write a short standard cover letter and a separate "Response to Key Selection Criteria" document. Name it `<YEAR>-KSC-<Employer>-<Role>-<Initials>` and attach it to APP - OTHER as .docx and .pdf.
     - Use the criteria's own wording in the headings, and map each criterion to a different story where you can. In the content JSON, write a criterion paragraph as `{"lead": "<criterion>.", "text": "<evidence>"}`; both builders print the lead in bold at the start of the paragraph.
     - Say in the report which format you used and why.
   - **Check the result.** Convert each DOCX to PDF with LibreOffice, one file per conversion call, because converting two at once can fail silently. Render the pages with pdftoppm and look at every page, and fix what you find before attaching:
     - the resume fits 2 pages and the cover letter 1 page (trim words, never shrink fonts or margins), and the resume's last page is close to full;
     - no address line in the cover letter wraps;
     - with the default `hook_style`, every figure in the cover letter is published (no own estimates) and the opening reads as an outside observation, not a diagnosis;
     - no role title, heading or intro line sits alone at the bottom of a page;
     - **every example names its context**: no sentence or bullet starting a new example begins with a bare "I led…" (see Standing rules);
     - **no orphan words**: no bullet, summary, role intro or cover letter paragraph ends with one or two words alone on its last line. Tighten the wording until every last line is reasonably full;
     - each core capability stays whole on one line, if `capabilities_nowrap` is set;
     - the footer page count reads correctly.
   - **File names**: `<YEAR>-Resume-<Employer>-<Role>-<Initials>` and `<YEAR>-Cover_Letter-<Employer>-<Role>-<Initials>`, each as .docx and .pdf, with underscores instead of spaces.
6. **Attach.** For each file, call notion-create-file-upload, then POST the file as multipart field `file` to the returned upload_url with the returned headers (curl). Set APP - CV (resume PDF and DOCX) and APP - CL (cover letter PDF and DOCX), keeping existing ADD. INFO. files. Set STATUS to 01 - DRAFT.
7. **Deliver.** Notion is the home for the files. If the user is present, also send the PDFs with SendUserFile. If `local_folder.enabled` and the device tools answer, copy the files there too; otherwise skip silently.
8. **Report** in a few full sentences:
   - what was drafted;
   - anything to check (titles, assumptions, currency conversions);
   - jobs waiting on a pasted description or library research;
   - jobs held under the check-fit rule;
   - any job whose careers page looked "filled" or whose closing date is near or has passed;
   - for each job, the role impact hypothesis in one line with its confidence (e.g. "Likely judged on cost to serve per account; medium confidence"), and whether it was written without pictures because Strategy Tools isn't installed (say that once per run).

## On Google storage
If the settings have a `storage` block, follow `../career-setup/references/google-storage.md`. The steps above apply, with these differences:
1. **Find work** in the Pipeline sheet after the Pipeline housekeeping: rows at 00 - INBOX, including ones the user just moved there in the board app. Holds and flags ("Check fit: …", "Job description needed", "<name> pending") go in CURRENT instead of NOTES.
2. **Capture the ad** from the URL, or from text the user pasted into the chat or into the job's Job details doc.
3. **Create the job folder** in `Jobs/` (`YYYY-MM - Employer - Role` from ADDED) with a `refs/` subfolder, unless the row already has a JOB FOLDER. Create **Job details** with the job fields, the research brief, "<Company>: strategy in a nutshell", "How <company> makes money", "How this role creates value (hypothesis)" (step 3b), the stories used and things to check, ending with a Status history section. Create **Links** with the research sources and links to the driver tree pictures.
   - **Older job folders** (e.g. moved from Notion) may have no `refs/` folder or Links doc: create whichever is missing before saving into it.
   - **Role impact** (step 3b): put the Company driver tree and Role impact tree pictures in `refs/`, and save a new company tree (outline.json and picture) in `Driver trees/<Country>/<Industry>/<Company> - <YYYY-MM>/` for reuse, creating those folders if needed. See `references/role-impact.md`.
   - Public documents (annual reports, investor presentations, regulator reports) go in `refs/` as PDFs where they can be downloaded. For a library database, save a short written summary as a Google Doc in `refs/`; save its PDF export only if `research.library_database.save_exports` is true.
4. **Pick stories** from the My Experiences sheet: skip STATE Retired, and never use Stub rows. Respect "Do not use yet" in NOTES and SOURCE NOTES. In the brief, cite each story's SOURCES where a claim rests on them, so the user can check it before sending.
5. **Draft** as above. In own mode, download the templates from `Templates/` with `download_file_content` (the map names each file by its Drive file name).
6. **Save instead of attaching**: upload the resume and cover letter (.docx and .pdf each, unconverted) to the job folder. Write the PDF links to RESUME and COVER LETTER and the folder link to JOB FOLDER. Set STATUS and STATUS LOGGED to 01 - DRAFT, CURRENT to a one-line summary ("Drafted; check …"), and LAST UPDATED. Add `[YYYY-MM-DD] 00 → 01 drafted` to Job details. Update the Notion mirror, if it's on.
   - **Redrafts** (the user asks for changes later): upload the new version under the same name, move the old file to Drive's trash, update the sheet links, add a line to Job details saying what changed, and update the mirror. Tell the user the old version is in Drive's bin for 30 days.
   - If an upload fails, never lose the draft: see "Files and redrafts" in `google-storage.md`.
7. **Deliver**: the job folder is the home for the files. If the user is present, also send the PDFs with SendUserFile.

## Unattended runs
Do steps 1–6 with whatever is reachable, without asking questions. Then send the step 8 summary with SendUserMessage, starting with the Career OS version (from `version` in the plugin's `.claude-plugin/plugin.json`, two folders above this skill), unless it goes into a combined run summary that already names it.
