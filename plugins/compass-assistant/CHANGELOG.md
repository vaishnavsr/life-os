# Compass Assistant changelog

## 0.1.0 (2026-12-22)

### Added
- First release: `compass-setup` and `compass-assistant` skills.
- Check mode: reads new Compass notices from Gmail in the parent's signed-in browser, reports actions and dates, adds calendar events (dress-up days, pupil-free days, excursions and more).
- Learning tasks: reads each assessed rubric from the page (`scripts/extract_rubric.js`), saves one PDF per task (`scripts/make_rubric_pdfs.py`) to the parent's Drive and optionally the child's own Google account.
- Digest mode on chosen days; backfill mode with a year summary.
- Teacher catch-ups: Gmail drafts only when a threshold is met; meetings booked from teacher replies with an agenda.
