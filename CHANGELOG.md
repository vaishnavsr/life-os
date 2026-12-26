# Changelog

All notable changes to Life OS and its plugins are recorded here. Newest first.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/). Each entry lists what was **Added**, **Changed**, **Removed** or **Fixed**, plus anything existing users need to do under **Upgrade notes**.

To update: in Claude, plugins installed from the `vaishnavsr/life-os` marketplace pick up new versions when the marketplace refreshes. Uploaded `.plugin` files don't update; reinstall from the marketplace instead.

---

## Storypark Archive 0.1.0 (2026-12-27)

### Added
- **Storypark Archive**, a new plugin for families whose childcare uses Storypark. It saves your child's stories, original photos and videos from your own signed-in browser into dated folders in Google Drive, and only fetches new stories after the first run. Group stories that don't name your child are saved only on request. It never posts to or changes anything in Storypark.

### Known limits
- Filing into Google Drive hasn't been tested end to end yet.

---

## Wealth Tools 0.1.0 (2026-12-22)

### Added
- **Wealth Tools**, a new plugin for looking after your money. Its first skill is **Mortgage Rate Monitor** (`mortgage-rate-monitor`), a monthly check of your Australian home loans against the market. It reads lender emails in Gmail, compares verified rates, works out switching and exit costs, and leaves a negotiation email in Gmail Drafts when it's worthwhile. It never sends email or contacts lenders.

### Upgrade notes
- If you already saved `mortgage-rate-monitor` as a personal skill in Claude, remove that copy once the plugin works, and check that any scheduled task uses the plugin's version.

---

## Strategy Tools 0.2.1 (2026-12-22)

### Fixed
- `value-driver-mapper`: the skill's description is now quoted. Without quotes, its header wasn't valid YAML, which could stop the skill loading.

---

## Checker 0.1.0 (2026-12-22)

### Added
- **Checker**, a new plugin that goes through your Gmail for bills, deadlines, confirmed appointments and emails you haven't answered. It puts what's due and what's booked on your Google Calendar, and keeps a running reply list in a private Google Sheet. It reads PDF bills, leaves out what's paid or on direct debit, and saves your corrections as rules. It never sends email or pays anything.
- Guided setup ("set up Checker") that keeps everything personal in the sheet's Settings tab.
- Works alongside Career OS and Compass Assistant, so job and school dates aren't added twice.

---

## Compass Assistant 0.5.0 (2026-12-22)

### Added
- **Example sources for the coach** (`learning-coach/references/example-sources.md`): Bridges Intervention (Math Learning Center), Math in English, SolveMe Mobiles, Love Maths, the free browser worksheet generator, Beast Academy, CEMC Waterloo, Art of Problem Solving, Mathematics Hub and House Learning, each with what it's good for, the stages it suits and how it fits Australian curricula. Used for inspiration only; the coach writes fresh items and links sources rather than copying them. CTC Math is noted as a paid program, not a sheet source.
- **Balance mobile puzzles** on practice sheets (`mobile` item): a hanging mobile with a total weight and balanced arms, for early algebraic thinking, with a check that every mobile balances with whole numbers.

---

## Compass Assistant 0.4.2 (2026-12-22)

### Fixed
- Sharing questions no longer contradict their pictures: wheels are shared onto race cars drawn without wheels (`car_body`), and food onto plates in front of children's faces (`child`, with optional names), so "share so nobody is sad" makes sense.
- Questions stay on the same page as their pictures, section headers stay with their first question, and a car on a number track no longer overlaps the question text.

### Added
- A pre-send check for every practice sheet: render it, look at every page, and confirm that pictures, counts and words match each question and that every answer is reachable.

---

## Strategy Tools 0.2.0 (2026-12-22)

### Added
- **Business concept map** (`business-concept-map` skill, moved from Career OS 0.9.0). A one-page map of how any business works: the business model, the market chart where price and volume settle, and a +/− influence diagram of the forces on each side, on a whiteboard. It pairs with the Value Driver Mapper, which covers the money side.
- **One-page venture plan** (`one-page-venture-plan` skill, moved from Career OS 0.9.0). Interviews a founder and builds a one-page plan for a new venture: vision, objectives, roadblocks, KPIs, 1 and 3 year targets, and quarterly actions. Also reviews an existing plan each quarter.

### Upgrade notes
- If you already saved these as personal skills in Claude, remove those copies after updating so you don't have two of each.

---

## Career OS 0.9.1 (2026-12-22)

### Removed
- `business-concept-map` and `one-page-venture-plan`, added in 0.9.0, now live in **Strategy Tools** 0.2.0. Nothing else changes.

### Upgrade notes
- To use the two skills, install or update Strategy Tools to 0.2.0.

---

## Compass Assistant 0.4.1 (2026-12-22)

### Changed
- **Practice sheets look like a game.** Colour themes (race, space, garden, plain), a header picture and star chart, a looped race track with numbered squares and a start/finish line, pictures to count and cross out (bricks, strawberries, apples, stars), sharing piles with plates or cars, tick-box checklists and a game-of-the-week panel.
- The coach uses the child's own words for things (for example "takeaways" for subtraction), set in `children[].words`.
- Two example plans: Race Week and Takeaways and Sharing.

---

## Career OS 0.9.0 (2026-12-22)

### Added
- **Business concept map** (new `business-concept-map` skill). A one-page map of how any business works: the business model, the market chart where price and volume settle, and a +/− influence diagram of the forces on each side, on a whiteboard. Useful for getting up to speed on a company before an interview.
- **One-page venture plan** (new `one-page-venture-plan` skill). Interviews a founder and builds a one-page plan for a new venture: vision, objectives, roadblocks, KPIs, 1 and 3 year targets, and quarterly actions. Also reviews an existing plan each quarter.

### Upgrade notes
- Both skills run only when you ask; scheduled runs are unchanged. If you already saved them as personal skills in Claude, remove those copies after updating so you don't have two of each.

---

## Compass Assistant 0.4.0 (2026-12-22)

### Added
- **Every Australian state, Foundation to Year 12.** The coach's curriculum sources now cover Victoria (Victorian Curriculum F–10 Version 2.0), NSW (NESA syllabuses, by stage), Queensland, South Australia, Tasmania, the ACT and the NT (Australian Curriculum, with each state's version notes), and Western Australia (WA Curriculum); and for Years 11 and 12 the VCE, HSC, QCE, SACE/NTCET, WACE, TCE and ACT course documents, with past exams.
- Practice by stage: hands-on for Foundation to Year 2, sheets with worked examples for Years 3 to 6, unit-based practice and NAPLAN-style formats for Years 7 to 10, and assessment-calendar revision with timed past-paper questions for Years 11 and 12.
- Senior trackers get Assessments and Errors tabs. Secondary tasks graded by percentage or grade are read straight from Compass's task list.
- An example weekly plan (`skills/learning-coach/examples/`).

---

## Compass Assistant 0.3.0 (2026-12-22)

### Added
- **Learning coach** (new `learning-coach` skill). Each week, from the child's latest Compass results and the state's curriculum (Victorian Curriculum F–10 Version 2.0 in Victoria; sources for other states listed), a plan of two or three focus skills with sample exercises, a game, and a printable practice sheet (`scripts/make_practice_sheet.py`), pitched one level above where the child is now. Photos of completed sheets are marked with an unofficial level and filed in Drive. A per-child Google Sheet tracker keeps school results and practice results side by side, ready for progress charts in a later version.
- **Child's timetable calendar.** Timetabled classes from Compass go into a calendar of the child's own (shared with their account), never the parents' calendars.
- School council, staff meetings, information sessions, public holidays and term dates are added as calendar entries (meetings as "for your information").
- Setup asks for the school's state, coaching preferences, the child's interests and any areas to start gently.

### Upgrade notes
- 0.2.0 settings still work, without coaching or the timetable. Say "update my Compass Assistant settings" to add `state`, `coach` and the timetable calendar.

---

## Compass Assistant 0.2.0 (2026-12-22)

### Added
- **School calendar sync.** Every check reads the Compass school calendar for the next eight weeks (events, pupil-free and curriculum days, excursions, swimming, assemblies, term dates), so dates that never appear in a notice still reach the family's calendars. Changes and cancellations update the events.
- **End-of-day summary** (new `summary` mode) each school-day evening, with a weekly look-ahead on Sunday. Urgent items (due today or tomorrow) come straight away; everything else waits for the summary. Nothing is sent on school-day evenings during the holidays.
- **Parents and child addresses at setup.** Setup asks for every parent's email address (one or two) and, optionally, the child's own. With a child address, the child's Drive holds the master copy of their records and they get their own calendar invites; the parents get a mirror copy.
- Child-friendly event titles ("Book Week: wear your costume") with reminders five days before and the evening before for dress-up days.

### Changed
- The README and skill now describe the problem the plugin solves, and say plainly that it greatly reduces, rather than removes, the need to log in to Compass.
- Teacher catch-ups go in the parents' calendars only.

### Upgrade notes
- 0.1.0 settings still work (`calendar.invitees` and `digest`). Say "update my Compass Assistant settings" to move to the 0.2.0 shape with `parents`, `master_copy` and `summary`.

---

## Compass Assistant 0.1.0 (2026-12-22)

### Added
- **New plugin: Compass Assistant**, for parents whose school uses Compass. Reads each new Compass notice in your own signed-in browser and tells you only what matters; adds dress-up days, pupil-free days, excursions and other dates to your calendar; saves every assessed rubric and semester report as a PDF to your Google Drive and optionally your child's own; explains results with home practice ideas; drafts teacher emails (never sends) when a result calls for it, and books meetings from teacher replies. School update digest on the days you choose.

### Upgrade notes
- Install `compass-assistant@life-os`, then say "set up Compass Assistant".

---

## Career OS 0.8.3 (2026-12-14)

### Changed
- **Cover letters show a point of view without presuming.** By default the opening hook is now an outside observation grounded in the employer's own material ("Reading <company>'s latest annual report, I was struck by…", "from the outside, … looks to me like…"), not a diagnosis of their business. The letter uses published facts only; the user's own estimates from the driver trees move to interview prep, where they're offered with the working shown and an invitation to correct them. The "Why this company" paragraph can end on something the user would like to understand. A new check confirms this before the letter is saved.

### Added
- `cover_letter.hook_style`: `"grounded"` (default) or `"direct"` (states the hypothesis more firmly, still as the user's view).

### Upgrade notes
- Nothing to do: existing settings without `hook_style` get the grounded style. Set `"direct"` in your settings to keep the bolder opening.

---

## Career OS 0.8.2 (2026-12-14)

### Added
- **Strategy in a nutshell before role impact.** Every brief now opens with three plain answers about the company (what problem it solves, for whom, when and where; why its customers think it's better; how it keeps delivering that), then "How <company> makes money", then "How this role creates value (hypothesis)". The Company driver tree PDF opens with the nutshell page. The cover letter's "Why this company" paragraph draws on it, and interview prep uses it to answer "what do you know about us?".
- `role_impact.max_full_per_run` (default 3): in a scheduled run, only this many jobs get the full treatment with pictures; the rest get a brief version that can be deepened on request.

### Changed
- Role impact trees follow the Strategy Tools 0.1.2 house style: plain names with units, money in $ only, rounded values, definitions at the bottom.
- Career OS now uses the **newest** copy of value-driver-mapper it can reach (the installed plugin or the GitHub clone in a scheduled run), not always the installed one.

### Fixed
- Job folders moved from Notion had no `refs/` folder or Links doc, so role impact files had nowhere to go. The drafter now creates whichever is missing.

### Upgrade notes
- For the new picture style and nutshell page, update Strategy Tools to 0.1.2 as well. Scheduled runs that clone GitHub pick both up automatically.

---

## Strategy Tools 0.1.2 (2026-12-14)

### Added
- **Strategy in a nutshell**, the first page of every company tree: three plain answers recorded in a new `nutshell` block in the outline. What problem does the company solve, for whom, when and where? Why do its customers think its offering is better? How does it keep delivering that, efficiently, over time? `render_tree.py` draws it as its own page (`<name> - strategy in a nutshell`) and puts it first in the PDF (merged with pypdf, pdfunite or qpdf). The check asks for it on company trees.
- **Definitions** replace the key: one plain sentence per term, one per line, so someone with no background in the industry can follow the tree. `definitions` in the outline (the old `key` still works).
- A note under each picture: figures are rounded, money is in $, "~" marks worked-out, estimated or rounded figures, and sources are in the outline.

### Changed
- **Simpler boxes.** Each box reads "plain name (unit)" with the value underneath, without the "(reported)" tag. Values are rounded for reading: two significant figures for small numbers ($0.13, not $0.1253), whole numbers from 100 to 9,999, and k, m or bn above that ($18m). Benchmark figures keep three significant figures so close peers stay distinguishable.
- **One money unit.** Money is always in dollars. The check rejects cents and scaled units such as $m (give the full number; the picture adds m or bn), and flags any abbreviation in a box that isn't in the definitions.
- Long titles and "path to profit" lines now wrap instead of running off the picture.
- House style and SKILL.md updated to match (plain words for a newcomer, single money unit, rounding, nutshell first). The five examples are marked `example` and re-rendered; one undefined abbreviation (FIT) was defined.

### Upgrade notes
- Outlines written before 0.1.2 still render. Company trees without a `nutshell` block, or with cents, $m units or undefined abbreviations, now get check warnings.

---

## Career OS 0.8.1 (2026-12-14)

### Added
- **Role impact hypothesis for every drafted job** (job-application-drafter, new `references/role-impact.md`). Career OS reads the role, gets the company's value driver tree from the **value-driver-mapper** skill in the Strategy Tools plugin, finds the hiring manager's branch, draws a focused "Role impact tree (hypothesis)" with the role's drivers and levers marked, and traces the line of sight from what the role does to the drivers it moves, up to company profit and strategy. It writes "How this role creates value (hypothesis)" with 3–5 questions to test it at interview and the user's stories that match. The depth scales with how ambiguous the role is: brief for defined "doing" roles, full for strategy, transformation and commercial roles. Every output is labelled as a hypothesis, with its evidence and a confidence level.
- Company driver trees are saved in `Driver trees/<Country>/<Industry>/<Company> - <YYYY-MM>/` and reused for later jobs at the same company (within 12 months) or as a starting point in the same industry.
- New setting `role_impact` (`enabled`, `depth`: auto, full or brief). Settings without it behave as on, auto.
- Setup offers the Strategy Tools plugin as an optional extra for the pictures.

### Changed
- The cover letter's opening hook is based on the role impact hypothesis, written as the user's view, and "Why me" leads with the matching stories.
- **interview-prep** uses the hypothesis for questions to ask and stories to lead with, and after each debrief updates it (confirmed, changed or wrong, with what the interviewer said), keeping the earlier version.
- Job details gains "How <company> makes money" and "How this role creates value (hypothesis)" sections; the pictures go in `refs/`.
- **AppSheet guide** (from a real set-up on a full Pipeline): CURRENT as LongText; how to add the Lists table (read-only) or paste the status list; grouping by status puts live jobs first; a live-jobs slice is optional because some editors don't offer slices; where to find the app, editor and phone install links; more troubleshooting. Settings `board` can hold `editor_url` and `install_url`.

### Upgrade notes
- Nothing to do: role impact is on by default. For the driver tree pictures, also install **strategy-tools** from the same marketplace. Without it, the hypothesis is written in words.
- To turn it off, say "change my Career OS settings" and set role impact off.

---

## Career OS 0.8.0 (2026-12-14)

### Added
- **Google Drive and Sheets as the home.** New users keep everything in their own Google Drive: a "Career OS" folder with a Settings doc, a **My Experiences** sheet, a **Pipeline** sheet, `Templates/`, `Stories/`, `Driver trees/` and a folder for every job (`YYYY-MM - Employer - Role`) holding the resume and cover letter (.docx and .pdf), a **Job details** doc (job, research brief and dated status history) and a **Links** doc, with research files in `refs/`. Layout, columns and rules: `skills/career-setup/references/google-storage.md`.
- **A board on your phone with AppSheet**, Google's free no-code app builder, built on the Pipeline sheet: jobs grouped by status, a form for adding jobs, and tappable links to each job's files. Step-by-step guide in `board/appsheet-guide.md`, tested on a phone. Status changes made in the app are picked up and logged at the next run.
- **"Move my Career OS to Google"** (career-setup): copies an existing Notion setup's stories, jobs, files, templates and settings into Google, shows a reconciliation, and can keep Notion updated as a one-way mirror (`storage.notion_mirror`). Nothing in Notion is ever deleted. Steps in `skills/career-setup/references/migration.md`.
- **Notion mirror** (optional): Google is the store of record; Career OS writes statuses and Drive links to Notion, picks up new jobs saved with the Notion share sheet, and runs a weekly difference check.
- **Evidence for stories** (story-interviewer): with the user's permission (`sources.search_drive`, `sources.search_gmail`), searches their Drive and Gmail for documents that back up a story, shows likely matches, and links only the ones they confirm. New SOURCES and SOURCE NOTES fields record which figure came from which document. Background runs only suggest sources.
- **Job alert set-up** in career-setup: which boards and search terms to use, a Gmail "plus" address and filter that label alerts "Career OS/Job alerts", recorded in `job_alerts` (`gmail_label`, `plus_address`, `senders`, `boards`).
- Setup now suggests improvements to the user's own resume template (or a free template) before locking it in, and reads old cover letters as well as resumes.
- Library database research is saved as a short written summary in the job's `refs/` folder by default; PDF exports only if `research.library_database.save_exports` is true.
- A plugin icon.

### Changed
- **Google is the default for new users; Notion is optional.** Every skill finds Settings in Google Drive first, then Notion.
- Because the Google Drive connector can't replace a file's contents, a **redraft** uploads the new version, moves the old one to Drive's bin (kept 30 days) and updates the links in the sheet and Notion. Files Career OS needs to edit later (Settings, Job details, Links, story docs, interview coaching) are Google Docs.
- Sheet validation doesn't stop the connector writing a wrong value, so skills check statuses and story states against each sheet's `Lists` tab before writing.

### Upgrade notes
- **Notion users: nothing changes** until you say "move my Career OS to Google". Without a `storage` block in Settings, every skill works on Notion exactly as in 0.7.1.
- To try Google: connect Google Drive, Sheets and Docs in Claude, then say "move my Career OS to Google". Afterwards, update any scheduled task whose prompt names Notion IDs; the move offers to do this with you.
- Coming in 0.8.1: a role impact hypothesis for each job, built on the Strategy Tools value-driver-mapper skill.

---

## Strategy Tools 0.1.1 (2026-12-14)

### Fixed
- **Peer benchmarks now work.** The skill had no method for finding peers, so test runs left the peer half empty. A new `references/benchmarking.md` sets one out: pick two to four metrics and three to five peers (with reasons and rejected peers), look first for a regulator or industry dataset that covers every peer, otherwise search each peer separately by the industry's own KPI name, derive and align the figures (period, currency, scope), and only then call anything missing. Tested on a US restaurant chain against three peers (restaurant-level profit per restaurant, sales per restaurant, restaurant-level margin, FY2023 to FY2025), and the regulator route checked for a UK electricity network (Ofgem's annual electricity distribution report and data).
- **Benchmarks with thin data.** With one peer, or no company history (e.g. the first full year after an acquisition), `benchmark.py` and the picture used to show nothing. They now compare what they can and say why there is no quadrant.
- **Freeplane formulas.** With `--formulas`, a parent that had a lever, question or "prop. to." box attached got no formula, so most of a real tree didn't recalculate. Those boxes are now left out of the formula instead of blocking it, and stubs carry a value. Checked on all five examples and the test tree: every parent has a formula that points at real nodes and evaluates correctly.

### Added
- **Choosing the unit, made explicit** (`vdt-rules.md` rule 3, `SKILL.md` step 3, `driver-hints.md`): settle who earns what first (a franchisor earns fees from franchised stores; only stores it runs itself carry the full store P&L), split formats that run on different economics into segments, use the unit management allocates capital by at the top, and allow nested units below it (rent per store = m² X rent per m², and so on) as long as they multiply back up to EBIT. Tested on a US restaurant chain and an Australian fuel-and-convenience network.
- A `benchmark` block in the JSON outline: peers and why, metrics with definitions and which way is better, every figure with year, source and status, sources tried, and `partial` or `not_possible` with reasons.
- `scripts/benchmark.py`: compares the latest year with the average of earlier years and with the peer median for the same year, names the quadrant, counts peers improving and slipping, and can save a Markdown table.
- The picture now ends with a benchmark table (own history, peers, what it suggests) when the outline has a `benchmark` block.
- `check_outline.py` checks that a company tree (or each segment) starts as number of units X EBIT per unit before breaking the per-unit result into drivers (rule 2), and flags a missing benchmark, figures without source or status, derived figures without a formula, fewer than three years of history or fewer than two peers (unless `partial` explains why), and "not possible" without the sources tried.
- A plugin icon.

### Changed
- The five worked examples now record which driving variables were rejected and why (added at publication; the originals didn't record them), and say that a benchmark isn't possible for an anonymised, structure-only tree, so each passes its own self-check. Pictures redrawn.
- Units and closing brackets no longer split across lines in the picture, and the "Biggest drivers" footer drops the leading operator.

### Upgrade notes
- Nothing to do. Outlines written for 0.1.0 still render; `check_outline.py` will now ask for a `benchmark` block.

## Strategy Tools 0.1.0 (2026-12-13)

New plugin, installed separately: `/plugin install strategy-tools@life-os`. It doesn't need Notion or Gmail.

### Added
- **Value Driver Mapper**: maps the value driver tree for any company in any industry and country, built from first principles and ten rules rather than copied from the web. Gives a visual schematic (SVG, PNG, PDF), a half-page "how the company makes money" summary and a JSON outline. Supports company-wide and focused trees, a funding variant for not-for-profits and government, a self-check, and benchmarking against the company's own history and its peers.
- Optional Freeplane export, with live formulas on request.
- Five anonymised worked examples showing what a good tree looks like.

### Known limitations
- *(Fixed in 0.1.1.)* **Peer benchmarks are not yet working in tests.** In two test runs (a UK electricity network and a US restaurant chain), the skill built each tree and compared it with the company's own history, but no peer figures were found, so the peer half of the benchmark was left empty and flagged. Treat peer comparisons as unreliable until this is fixed.

### Upgrade notes
- Nothing to do for Career OS. A later Career OS version will use Strategy Tools when it is installed.
## Career OS 0.7.1 (2026-12-12)

### Added
- **New skill: job-scout.** Reads every listing in the user's job-alert emails (SEEK, LinkedIn, Indeed and others), plus an optional `targets.watch_list` of careers pages, and adds the best few matches (`targets.max_suggestions_per_day`, default 5) to the Pipeline as **SUGGESTED**, each with a one-line fit note. It skips duplicates at any status, junior roles, short contracts (`targets.min_contract_months`, default 6) and anything in `targets.exclude_terms`. It never uses 00 - INBOX and never touches email. Turn it off with `job_alerts.enabled`.
- **SUGGESTED status** before 00 - INBOX. Setup creates it, and job-scout adds it to existing Pipelines that lack it. The drafter never drafts SUGGESTED rows.
- **Stale rule option** (`stale_rule`). Rows at 02 with no employer email for `days_without_reply` days (default 45) are suggested for 09 or 12 (`action: "suggest"`, the default) or moved to 09 automatically (`"move_to_09"`). The check runs weekly by default, or on every run (`when: "every_run"`). Setup asks which the user prefers.
- **Silent interview flags.** Jobs at 03–07 with no email for that long are flagged with a suggestion to follow up. They are never moved.
- **On hold is not a rejection.** Emails saying a role is paused, on hold or frozen keep the job's status, log the reason and any follow-up date, and remind the user when the follow-up date comes round.
- **Check-fit industries option** (`targets.check_fit_industries`, `targets.check_fit_rule`, empty by default). Jobs from those industries are still captured and suggested with a "Check fit" note, but the drafter waits for the user's go-ahead before drafting them.
- Each scheduled run's summary starts with the **Career OS version** it ran on.

### Changed
- **Writing rules for everyone** in the drafter: describe the decision work, not the paperwork; say what an endorsement led to; no filler claims; short, plain resume bullets with one point each.
- **Fill the page limit.** If the resume's last page ends well short, the drafter adds more relevant stories until it is close to full, without padding.
- Cover letter address blocks keep each line short and split long titles over two lines.
- Calendar events created for interviews never get an automatic video-call link (such as Google Meet). Only the employer's own link is used.
- Settings changes always say where they landed (the user's Career OS – Settings page or their scheduled task).
- The default scheduled run now does the email check, then job-scout, then drafting, then the story tidy.

### Upgrade notes
- Refresh Career OS. Existing settings keep working: without the new blocks, job-scout is on, the stale rule only suggests (weekly), and check-fit is off. To use job-scout in an existing scheduled run, say "change my schedule" or "change my Career OS settings", or add a job-scout step to your scheduled task's prompt before drafting.

---

## Career OS 0.7.0 (2026-12-10)

### Added
- **Phone format by country.** Settings now hold the owner's phone in international format (`owner.phone`), national format (`owner.phone_local`) and its country (`owner.phone_country`). Cover letters use the national format, without the international prefix, for jobs in the same country, and the full international format for jobs abroad.
- **Sign-off choice.** Setup asks whether cover letters should be signed with the first name, a preferred name or the full name, and saves it as `cover_letter.sign_off_name`, with the closing line in `cover_letter.closing`.
- **Contact details that stand out.** With `cover_letter.emphasise_contact` (on by default), the phone number is bold and the email address italic in the closing paragraph.
- Both document builders (`fill_template.py` and `build_docs.py`) honour inline `**bold**` and `*italic*` markers in cover letter paragraphs.

### Changed
- **New default cover letter structure.** An opening hook (the drafter's hypothesis about the business's key challenge, why the role appeals and what the user brings), then why this company, why this role and why now, why me with evidence, and a close that invites contact with the phone and email. Letters are written in natural prose with varied sentence length rather than short, clipped sentences.

### Upgrade notes
- Refresh Career OS. Existing settings keep working: without a `cover_letter` block, letters sign with the preferred name, close with "Kind regards," and give the phone and email with emphasis. Say "change my Career OS settings" to choose a sign-off and add a national-format phone number.

---

## Career OS 0.6.0 (2026-11-28)

### Added
- **Evidence rules for numbers** in `story-interviewer`. Each figure records where it came from (a session, a named document, a resume). Forecast benefits stay out of VALUE fields and are labelled as forecasts. A "Do not use yet" flag holds back figures the user hasn't confirmed, and currency conversions record the rate and its year. `job-application-drafter` and `interview-prep` respect these rules.
- **Merging and splitting stories.** Merged entries are marked "Merged into #N" and split ones "Split from #N". Retired entries are skipped by every skill and never deleted without the user's okay.
- **Selection criteria applications.** The drafter detects ads that ask applicants to address key selection criteria. It follows the ad's format when one is given. Otherwise it writes a 1-page letter with a bold heading for each criterion, or a separate KSC response (attached to APP - OTHER) when there are many criteria. Both builders accept a cover letter paragraph written as `{"lead": "…", "text": "…"}`, which prints the lead in bold at the start of the paragraph.
- **Closing-date check.** Every email run lists Inbox and Draft jobs whose closing date has passed or falls within 3 days, and only suggests a status.
- `schedule.weekly_review_day` in Settings (default Friday) for the stale-application check.

### Changed
- **Background tidy only touches stories that changed.** Each edit adds a timed run log line to NOTES, and the tidy skips entries not edited since. Previously, every tidied entry kept "Questions for" in NOTES, so it stayed a draft and was re-read on every run.
- **Stubs** (entries with only a title, employer and year) get a single "Stub: needs a live interview" line rather than a long question list. The run summary suggests the two or three stubs or drafts most worth a live session, based on the user's targets and open Pipeline roles.
- **No daily retries for blocked job sites.** SEEK (and LinkedIn or Indeed without a signed-in browser) go straight to "Job description needed". Jobs already marked that way aren't fetched again until text is pasted or the URL changes. A "position filled" page seen by an automated fetch is now a flag, not a verdict.
- **Shorter Pipeline NOTES.** The email tracker writes a line only when there's a new email or a change, never a "No status change" line on a quiet day. Long histories move word for word to a "Status history" section in the page body, under a one-line "Current:" summary.
- The email window is 4 days on Mondays (3 on other days), so weekday-only schedules cover the weekend.
- Status mapping covers reference and background checks (Referoo, Xref and similar) and informal stages such as a "coffee catch-up" or "meet the team".

### Upgrade notes
- Refresh Career OS. Existing settings keep working; `weekly_review_day` defaults to Friday if absent.
- Existing tidied stories are re-checked once, because older NOTES lines carry a date but no time. After that, unchanged entries are skipped.

## Career OS 0.5.0 (2026-11-18)

### Added
- **Layout options for your own Word template** in `fill_template.py`, set in the Settings `template.map`:
  - `section_spacer` and `spacer_before` add a blank line from your template before chosen sections (for example Selected impact, Core capabilities, Work history and Education);
  - `capabilities_align: "center"` centres the core capabilities paragraph;
  - `capabilities_nowrap: true` keeps each capability whole on one line, using non-breaking spaces and hyphens.
- `early_career` can now be a list of lines, so the early career line can be broken evenly over two lines (both template modes).

### Changed
- Headings, labels, role titles and role intros are always kept with the next paragraph, so a title never sits alone at the bottom of a page.
- The drafter's final check now looks for **orphan words** (a bullet or paragraph ending with one or two words alone on its last line) and tightens the wording until every last line is reasonably full.
- The drafter no longer writes generic claims such as "uses AI tools daily"; it names something specific from My Experiences or leaves the claim out.
- New-user Settings include the orphan-word and no-generic-claims rules by default.

### Upgrade notes
- Refresh Career OS. Nothing changes until you add the new keys to `template.map.resume` in Settings; existing settings keep working.

## Career OS 0.4.0 (2026-11-11)

### Added
- **Interview prep and debriefs** through a new `interview-prep` skill. Say "prep for my <employer> interview", "mock interview", "debrief my interview", or paste a transcript or voice-memo notes.
  - Works on one job at a time. The coach gets only that job's research and the 12–15 most relevant stories from My Experiences.
  - Saves the coach's `coaching_state.md` and a plain-language summary to an "Interview Coaching – <role>" page under the job in Notion, and adds a dated line to the job's NOTES.
  - Offers story improvements back to My Experiences and never writes them without the user's okay.
- **Interview Coach by Noam Segal**, bundled unmodified under the MIT licence as the `interview-coach` skill (upstream commit `634a8dd`, 29 May 2026). It covers prep, mocks, transcript analysis, debriefs, thank-you notes, salary and negotiation. Its licence and an `UPSTREAM.md` note are included.
- **Calendar events for interviews.** When an email confirms an interview time, `pipeline-status-tracker` adds the interview to the user's own calendar, plus a 45-minute prep slot the day before (evening first, then lunchtime, then the morning of).
  - No attendees and nothing is sent.
  - Reschedules move the events rather than duplicating them, and cancellations remove only the events Career OS created.
  - Emails with only a booking link are flagged instead.
- A setup question about calendar handling, and a `calendar` block in Settings (`interview_and_prep`, `interview_only` or `off`; `prep_minutes`).
- A credits section in both READMEs.

### Changed
- The Career OS README lists six skills and marks interview prep as available under **Change**.

### Upgrade notes
- Reinstall or refresh Career OS. Existing settings keep working, because a missing `calendar` block defaults to `interview_and_prep` when calendar tools are connected. Add `"calendar": {"mode": "off"}` to opt out.

## Career OS 0.3.1 (2026-11-11)

### Fixed
- The Claude app refused to save the plugin ("SKILL.md description cannot contain XML tags"). Removed the angle brackets from the `job-application-drafter` description, and checked every skill's description against the app's rules.

## Life OS / Career OS 0.3.0 (2026-11-11)

### Changed
- **Renamed.** The repository and marketplace are now **Life OS** (`vaishnavsr/life-os`), a catalogue meant to hold one plugin per life area. The plugin `job-search-os` is now **Career OS** (`career-os`). The setup skill `job-search-setup` is now `career-setup`. Install with `career-os@life-os`.
- The settings page is now titled **"Career OS – Settings"**. All skills still find the legacy "Job Search OS – Settings" page.
- New-user workspaces follow the Life OS layout: **A. Check** (Career Check-ins, Aspirations, My Experiences), **B. Change** (Discussions, Networks, Job Pipeline) and **C. Concentrate** (Profession, Voluntary, Creations). Sections not yet automated are created as placeholder pages.
- If a user already has a Check / Change / Concentrate structure, setup builds inside it instead of creating a parallel one.
- New Life OS catalogue README; the Career OS README explains the three parts and the roadmap.

### Added
- Optional Settings IDs for the check-ins database and the Aspirations, Discussions, Networks, Profession, Voluntary and Creations pages.

### Removed
- The `job-search-os` plugin name and `job-search-os` marketplace name (replaced as above).

### Upgrade notes
- Remove the old Job Search OS plugin and install `career-os@life-os`. GitHub redirects the old repo address. Existing Notion data, settings and scheduled tasks keep working.

## Job Search OS 0.2.2 (2026-11-11)

### Changed
- The default schedule is now **one run each weekday** (about 7:37am, Monday to Friday, no weekends). It does the email status check, then drafting, then the story tidy, which keeps inside per-day caps on some plans.

### Added
- A "Which Claude plan do I need?" section in the README (Free versus Pro for on-demand use, automatic runs, Claude in Chrome and usage).

## Job Search OS 0.2.1 (2026-11-11)

### Changed
- Users choose their own schedule during setup: times, days, frequency, which jobs run automatically, or none at all.
- "Change my schedule" updates or pauses existing scheduled tasks instead of creating duplicates. Task IDs are recorded in Settings.

### Fixed
- The Claude Code install commands in the README.

## Job Search OS 0.2.0 (2026-11-10)

### Added
- **Use your own Word resume as the template** (the new default):
  - `analyse_template.py` inspects a user's .docx and flags layouts that can't be refilled reliably (tables, text boxes, columns);
  - `fill_template.py` refills it with new content while keeping fonts, spacing, shading, header and footer;
  - address-block tables in cover letters are supported;
  - hard-coded "1/3"-style page totals become live page counts;
  - empty example paragraphs keep the template's font.
- Template modes in Settings: `own`, `builtin` and `script` (legacy).

### Changed
- Setup asks which look the user wants (their own Word file, a clean standard layout, or a match for their PDF) and shows their original and the result side by side before saving.

## Job Search OS 0.1.0 (2026-11-10)

### Added
- First release, with four skills:
  - `job-search-setup`: builds the Notion workspace (experience library, 13-status job pipeline, templates, settings, how-to page), reads old resumes into draft stories, and creates scheduled runs;
  - `story-interviewer`: live interviews, write-ups of pasted transcripts, finishing draft stories, and background tidy;
  - `job-application-drafter`: job ad capture, company and industry research (regulators by country; optional library databases through the user's own signed-in browser), and a tailored resume and cover letter attached in Notion;
  - `pipeline-status-tracker`: reads email and moves jobs through the pipeline with a logged reason, never sending or deleting anything.
- `build_docs.py`, a clean ATS-friendly resume and cover letter builder (A4 or Letter).
- Country-neutral settings: currency, spelling, page size, age-bias rules, writing rules.
- MIT licence.
