# Compass Assistant changelog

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
