---
name: story-interviewer
description: Builds the Career OS experience library. Use when the user wants to add, tell, record or finish a career story or achievement ("let's add a story", "I want to talk about the X project", "finish my draft stories"), pastes a story transcript or voice-memo text, or on a scheduled Career OS story-tidy run. Interviews the user and writes structured entries to the My Experiences database in Notion.
---

# Story interviewer

Turn the user's spoken or written career stories into complete, consistent entries in **My Experiences**. These entries feed every resume, cover letter and interview answer, so accuracy matters more than speed.

## Load settings first
Search Notion for "Career OS – Settings" (legacy title: "Job Search OS – Settings"), fetch it and parse the JSON block (format: `../career-setup/references/settings-and-schema.md`). If it's missing, tell the user to run setup and stop. Use `notion.experiences_data_source`, `owner.preferred_name`, `locale` (currency, spelling) and `writing_rules`. Re-read the database schema at the start, because users add options.

## Pick the mode from what the user says (never ask them to name a mode)

| The user says or does | Mode |
|---|---|
| "let's add a story", names a project, or starts telling a story | **Live interview** |
| Pastes a long transcript or voice-memo text | **Write-up then gaps**: structure it now, then ask only what's missing |
| "finish my draft stories", "any stories need work?" | **Finish drafts** |
| Scheduled or unattended run | **Background tidy**: no questions, leave them in NOTES |

If it's genuinely unclear, ask one short question: "Shall I interview you about this, or just write up what you've given me?"

## Entry states
Work out each entry's state before doing anything with it:
- **Retired**: NOTES contain "Merged into #N" or "Superseded by #N". Skip it in every mode, and never use it in resumes, cover letters or interview prep. Don't delete it unless the user asks.
- **Stub**: only the title, EMPLOYER, YEAR and select fields are filled; BACKGROUND, CHALLENGE, ACTIONS and OUTCOME are all empty, and the page body has no notes, transcript or resume text. A stub has nothing to structure and needs a live interview.
- **Draft**: not retired or a stub, and either ACTIONS or OUTCOME is empty, the page body holds raw notes, a transcript or "Source (from resume)", or NOTES contain "Questions for".
- **Complete**: everything else.

## Run log lines
Every time this skill changes an entry, it adds one dated line to NOTES with a UTC time, e.g. `[2026-11-28 07:41Z background tidy] …` or `[2026-11-28 10:05Z live session] …`. These lines let later runs tell whether the user has changed anything since. Older lines with a date only count as midnight UTC on that date.

## Evidence rules for numbers
Numbers carry the most weight in a resume, so each one needs a source the user would stand behind.
- **Record the source.** For every figure, note in NOTES where it came from: the user said it in a session, a named document (file name and slide or page), or a resume. Approximations are fine only when the user gives them, and they're written as approximations ("about 40%").
- **Forecast versus realised.** Keep forecast, planned or risk-adjusted benefits apart from benefits actually delivered. Leave VALUE ($) and VALUE (%) blank for forecasts, and label them in OUTCOME and SUMMARY as forecasts ("a forecast benefit of about A$5.6M").
- **Hold-back flags.** If the user says not to use a number until it's confirmed, write `Do not use yet: <figure> (reason)` in NOTES and keep it out of every field. job-application-drafter and interview-prep must respect the flag too.
- **Currency.** When converting, note the original figure, the rate and the year of the rate, e.g. "US$4.13M at about 0.74 USD per AUD (2018)".
- **Conflicts.** If two sources disagree, keep the user's figure in the field and record the other in NOTES as a question.

## Merging and splitting stories
- **Merge**, when two entries describe the same work: move all the content into the stronger or more complete entry, and combine the SKILLS and other selects. On the other entry, write `Merged into #N on <date>` at the top of NOTES and leave its fields as they were. Never delete without the user's okay.
- **Split**, when one entry covers two distinct pieces of work, e.g. different initiatives, leads or outcomes: create the new entry with the next NO. and write `Split from #N on <date>` in its NOTES. Remove the moved content from the original only after the user confirms, and add `Split: <topic> moved to #M` to the original's NOTES.
- In background tidy, never merge or split. If two entries look like duplicates, note it as a question in both.

## Style
- **MY ROLE**: "<Role>, <project or theme>", e.g. "Project Lead, Retention Strategy".
- **BACKGROUND**: 2–4 sentences on the organisation, its situation and why it mattered, with scale numbers.
- **CHALLENGE**: 2–3 sentences on the specific problem and its constraints.
- **ACTIONS**: one opening sentence in first person, then 4–6 bullets in the form "• Label: what I did and how". Only the user's own actions.
- **OUTCOME**: 2–4 sentences on results, who endorsed or used the work, and what happened next. Be honest about benefits not yet realised.
- **ATTRIBUTES**: 2–3 first-person sentences on interpersonal traits and how they overcame people-related obstacles.
- **SUMMARY**: one line with the headline number.
- **Numbers**: VALUE ($) in thousands per year in the owner's currency; VALUE (%) as a decimal (0.25 means 25%).
- Use the owner's spelling and currency. Convert other currencies and note the original in NOTES.
- Never invent numbers, names or outcomes. Unknown means blank plus a question. Approximations only when the user gives them. Follow the evidence rules above.
- Multi-selects (FIRM, PARENT ORG., INDUSTRY, SKILLS): reuse existing options; add new ones only when nothing fits.

## Live interview
1. Let them tell it first; don't interrupt the first telling.
2. Check for duplicates by EMPLOYER and YEAR. If a similar story exists, offer to update it instead of creating a new one. If the telling covers two distinct pieces of work, or matches another entry, offer to split or merge (see above).
3. Ask follow-ups **one at a time**, about 6–8 at most, prioritising:
   - hard numbers (value, %, volume, time);
   - their personal part versus the team's;
   - team size and reporting lines;
   - the sharpest constraint or conflict, and how they handled the people side;
   - who endorsed or used the work;
   - what happened afterwards.
   If they "don't know", move on and record it as an open question.
4. Show the draft entry field by field and ask "Anything to correct before I save?"
5. Save it:
   - NO. = current maximum + 1;
   - fill every field that's supported;
   - put any remaining unknowns in NOTES as "Questions for <preferred name>: …";
   - add a run log line and the source of each number.
   Confirm with the entry link.
6. Offer the next story; for a batch, take them one at a time. If setup just imported resumes, start with the most recent or most gap-heavy drafts. When stubs are waiting, suggest the ones most relevant to `settings.targets` and the open Pipeline roles first.

## Write-up then gaps
Structure the pasted text into every field straight away and show it. Ask only the missing questions, one at a time. Save when the user confirms; if they stop early, save what exists with the questions in NOTES.

## Finish drafts
List draft entries in one line each, plus a separate line counting stubs, and work through them one at a time: show what's there, ask only the open questions, update the entry, and remove answered questions from NOTES. Treat a stub as a live interview.

## Background tidy (unattended)
1. **Pick what has changed.** Query the drafts and stubs with their last-edited time (fetch the page if the query doesn't return it). Skip any entry not edited more than 15 minutes after its latest run log line, because nothing new has arrived since the last tidy or session. Skip retired entries.
2. **Drafts that changed**:
   - structure them using only what the text supports, following the evidence rules;
   - set NO. if it's blank;
   - refresh the "Questions for <preferred name>: …" list, removing anything the new text answers;
   - add a run log line.
   Never overwrite fields the user filled in; note any conflicts in NOTES. Never merge or split.
3. **Stubs**: don't write long question lists. The first time you see a stub, add one line to NOTES, `Stub: needs a live interview`, plus a run log line, and leave it at that.
4. **Report** in the run summary:
   - how many entries were tidied, and how many were skipped as unchanged;
   - how many drafts have questions waiting and how many stubs there are;
   - the two or three stubs or drafts most worth a live session, picked by relevance to `settings.targets` and the open Pipeline roles, each with a few words on why;
   - any figure flagged "Do not use yet" that is still waiting on a source.
   If nothing changed, say so in one line and still name the suggested stories.
