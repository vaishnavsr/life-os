# Compass Assistant changelog

## 0.5.0 (2026-12-22)

### Added
- **Example sources for the coach** (`learning-coach/references/example-sources.md`): Bridges Intervention (Math Learning Center), Math in English, SolveMe Mobiles, Love Maths, the free browser worksheet generator, Beast Academy, CEMC Waterloo, Art of Problem Solving, Mathematics Hub and House Learning, each with what it's good for, the stages it suits and how it fits Australian curricula. Used for inspiration only; the coach writes fresh items and links sources rather than copying them. CTC Math is noted as a paid program, not a sheet source.
- **Balance mobile puzzles** on practice sheets (`mobile` item): a hanging mobile with a total weight and balanced arms, for early algebraic thinking, with a check that every mobile balances with whole numbers.

---

## 0.4.2 (2026-12-22)

### Fixed
- Sharing questions no longer contradict their pictures: wheels are shared onto race cars drawn without wheels (`car_body`), and food onto plates in front of children's faces (`child`, with optional names), so "share so nobody is sad" makes sense.
- Questions stay on the same page as their pictures, section headers stay with their first question, and a car on a number track no longer overlaps the question text.

### Added
- A pre-send check for every practice sheet: render it, look at every page, and confirm that pictures, counts and words match each question and that every answer is reachable.

---

## 0.4.1 (2026-12-22)

### Changed
- **Practice sheets look like a game.** Colour themes (race, space, garden, plain), a header picture and star chart, a looped race track with numbered squares and a start/finish line, pictures to count and cross out (bricks, strawberries, apples, stars), sharing piles with plates or cars, tick-box checklists and a game-of-the-week panel.
- The coach uses the child's own words for things (for example "takeaways" for subtraction), set in `children[].words`.
- Two example plans: Race Week and Takeaways and Sharing.

---

## 0.4.0 (2026-12-22)

### Added
- **Every Australian state, Foundation to Year 12.** The coach's curriculum sources now cover Victoria (Victorian Curriculum F–10 Version 2.0), NSW (NESA syllabuses, by stage), Queensland, South Australia, Tasmania, the ACT and the NT (Australian Curriculum, with each state's version notes), and Western Australia (WA Curriculum); and for Years 11 and 12 the VCE, HSC, QCE, SACE/NTCET, WACE, TCE and ACT course documents, with past exams.
- Practice by stage: hands-on for Foundation to Year 2, sheets with worked examples for Years 3 to 6, unit-based practice and NAPLAN-style formats for Years 7 to 10, and assessment-calendar revision with timed past-paper questions for Years 11 and 12.
- Senior trackers get Assessments and Errors tabs. Secondary tasks graded by percentage or grade are read straight from Compass's task list.
- An example weekly plan (`skills/learning-coach/examples/`).

---

## 0.3.0 (2026-12-22)

### Added
- **Learning coach** (new `learning-coach` skill). Each week, from the child's latest Compass results and the state's curriculum (Victorian Curriculum F–10 Version 2.0 in Victoria; sources for other states listed), a plan of two or three focus skills with sample exercises, a game, and a printable practice sheet (`scripts/make_practice_sheet.py`), pitched one level above where the child is now. Photos of completed sheets are marked with an unofficial level and filed in Drive. A per-child Google Sheet tracker keeps school results and practice results side by side, ready for progress charts in a later version.
- **Child's timetable calendar.** Timetabled classes from Compass go into a calendar of the child's own (shared with their account), never the parents' calendars.
- School council, staff meetings, information sessions, public holidays and term dates are added as calendar entries (meetings as "for your information").
- Setup asks for the school's state, coaching preferences, the child's interests and any areas to start gently.

### Upgrade notes
- 0.2.0 settings still work, without coaching or the timetable. Say "update my Compass Assistant settings" to add `state`, `coach` and the timetable calendar.

---

## 0.2.0 (2026-12-22)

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

## 0.1.0 (2026-12-22)

### Added
- First release: `compass-setup` and `compass-assistant` skills.
- Check mode: reads new Compass notices from Gmail in the parent's signed-in browser, reports actions and dates, adds calendar events (dress-up days, pupil-free days, excursions and more).
- Learning tasks: reads each assessed rubric from the page (`scripts/extract_rubric.js`), saves one PDF per task (`scripts/make_rubric_pdfs.py`) to the parent's Drive and optionally the child's own Google account.
- Digest mode on chosen days; backfill mode with a year summary.
- Teacher catch-ups: Gmail drafts only when a threshold is met; meetings booked from teacher replies with an agenda.
