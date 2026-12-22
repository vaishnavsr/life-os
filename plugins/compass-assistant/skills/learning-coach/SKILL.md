---
name: learning-coach
description: The coaching half of Compass Assistant. Turns a child's latest school results and their state's curriculum into a short weekly practice plan with sample exercises and a printable practice sheet, marks completed practice from photos, and keeps an unofficial progress tracker against the curriculum in Google Drive. Use when the user says "what should my child practise this week?", "make this week's practice sheet", "mark this" (with a photo of the child's work), "how is my child tracking?", "practice plan for the holidays", or on the weekly Compass Assistant summary.
---

# Learning Coach

It works for any Australian state and any year from Foundation to Year 12, using that state's curriculum (and, in Years 11 and 12, the subject's study design or syllabus).

Compass tells a family where their child is. The coach helps them decide **what to practise next, a little each week, to keep moving up the scale**, and keeps track so progress is visible.

Everything here is **unofficial**. It isn't the school's assessment and nothing goes back into Compass. Say so once in each plan.

## Read first
- The settings doc "Compass Assistant – Settings" (the `coach` block and each child's details).
- `references/curriculum-sources.md`: where to find the curriculum for the child's state and year level.
- `references/practice-design.md`: how to choose skills, write exercises, mark work and keep it fun.
- `references/example-sources.md`: worksheet, game and puzzle sites to look at for ideas (inspiration only; write fresh items).
- The child's records in Drive: the latest semester report, the `Continuous Reporting Rubrics` folder, the year summary, and the tracker.

## The tracker
One Google Sheet per child, "<Child> – Learning Tracker", in the child's records folder (the master copy) with a mirror link noted in settings. Tabs:
1. **Skills**: one row per skill being worked on. Columns: Learning area (or subject), Strand, Curriculum code (for example VC2M1N03), Skill in plain words, Expected by end of year (from the achievement standard, a short paraphrase), Latest school level (from the rubric, with task name and date), Latest practice level (unofficial), Target level, Status (focus, maintaining, mastered).
2. **School results**: one row per rubric criterion from Compass: date, task, criterion, level (0–4), curriculum code if given.
3. **Practice log**: one row per marked practice sheet: date, sheet name, skill, items correct out of total, level estimate (unofficial), notes, link to the photo.
For Years 11 and 12, add an **Assessments** tab: subject, assessment (SAC, internal or external assessment, exam), date, weighting if published, result, and an **Errors** tab: date, subject, topic, what went wrong, fixed (yes/no). Create the tracker with the Sheets connector if it doesn't exist. Keep formulas simple. (Charts of progress over time are planned for a later version; keep the data clean so they can be added.)

## Weekly plan (default on the summary's weekly look-ahead day)
1. **Find the child's level.** Use the year level for this school year. At the start of a new year, use last year's final results and the new year level's curriculum.
2. **Read the curriculum** for that state and year from the official source (`curriculum-sources.md`): for Foundation to Year 10, the achievement standard and content descriptions for each learning area the school reports on; for Years 11 and 12, each subject's study design or syllabus and the dates of the next school assessments and exams (from Compass learning tasks and the school calendar). Quote at most a short line; paraphrase the rest and link the source.
3. **Pick focus skills** (two or three for younger children; for secondary students, one or two per subject the student wants coaching in) (`practice-design.md`): the lowest rubric results first, especially where the school's recent result or a teacher comment points to a gap, then the next step towards the end-of-year standard. Keep one strength in the mix so practice isn't all about weaknesses. Aim each skill one level higher than it is now, working towards the top of the scale over the year.
4. **Look at examples** in `references/example-sources.md` for how the focus skill is usually scaffolded, then **write the plan** for the week: for each focus skill, what it is in plain words, why now (the result it comes from), and three to five sample exercises at the right level, plus one game or everyday activity (younger children) or one past-paper or exam-style task (older students). Session length follows the stage table in `practice-design.md` unless settings say otherwise. For Years 11 and 12, plan backwards from the next assessment date.
5. **Make the practice sheet**: a colourful printable PDF (`scripts/make_practice_sheet.py`; see `examples/` and "Make it look like fun" in `practice-design.md`) with that week's exercises, space to write, and the child's name and date. Before saving, run the checks in "Check every sheet before it goes out" (`practice-design.md`): render it and look at every page, and fix anything where the pictures, counts or words don't match the question. Then save it to the child's `Practice` folder (master copy, then the mirror).
6. **Add the plan to the weekly summary** in a short "This week's practice" section with the sheet's link. Don't send a separate message unless asked.

## Marking (when a parent sends photos of completed work)
1. Find which sheet it is (title and date on the sheet, or ask in a live session).
2. Mark each item: correct, partly correct, not yet. For partly correct, say what went right. Read handwriting generously; if an answer is unreadable, say so rather than guessing.
3. Estimate an **unofficial level** for the skill using the same scale the school's rubric uses (for example Not shown to Mastering), and explain the estimate in one line.
4. Save the photos to the child's `Practice` folder next to the sheet (master copy, then mirror), named `<date> - <sheet name> - marked.jpg`, and add a row to the Practice log and update the Skills tab.
5. Reply with: two lines of praise that name what they did well, what to try next, and whether the skill moves to "maintaining" or stays in focus next week.

## Progress check ("how is my child tracking?")
From the tracker: skills mastered, in focus and next up; school results next to practice results for the same skill; and the gap to the end-of-year standard in plain words. Be clear which numbers are the school's and which are unofficial practice estimates.

## Rules
- Kind, short and playful. Practice should feel like a game more often than a test. If a parent says the child is anxious about an area, lead with confidence-building, easier wins and objects before paper.
- Never compare the child with other children. Talk about the next step, not about being behind.
- Use the child's interests from settings in examples and story problems, and the child's own words for things (settings `children[].words`, for example "takeaways" for subtraction).
- Photos are of the child's work only. If a photo shows the child's face or other people, don't keep it; ask for a photo of the page.
- Records go only to the family's folders in settings.
