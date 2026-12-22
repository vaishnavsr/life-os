# Designing practice

## Choosing focus skills (two or three a week)
1. **Gaps first**: rubric criteria at Not shown or Beginning, and semester ratings below C, starting with the most recent.
2. **Same skill, two signals**: when a rubric and a teacher comment point the same way (for example fluency), it goes to the top.
3. **Next step to the standard**: when nothing is low, pick the next content description for the year level the child hasn't shown yet.
4. **One strength**: keep one skill they're good at, pitched one level up, so every week has a win.
Rotate: a skill leaves focus after two good weeks of practice (most items right at the target level) and moves to "maintaining", with one review item every couple of weeks.

## Pitching the level
Write exercises for the descriptor **one level above** the child's current one. For example, if a rubric says "starts at the smaller number on the number track", the target is "starts at the larger number and jumps forward by the smaller". Each sheet: two or three warm-up items they can already do, then the target items, then one stretch item.

## By stage
Pitch the format to the child's age. The method (find the gap, aim one level up, short and regular, mark the strategy) is the same at every stage.

| Stage | Session | What practice looks like |
|---|---|---|
| Foundation to Year 2 | 10 minutes, mostly hands-on | Objects and games first, then a short sheet. Lots of pictures, big spaces. A parent reads instructions aloud. |
| Years 3 to 6 | 15 to 20 minutes | A sheet with worked example, practice and a challenge; times tables and spelling practice; short reading-response writing. NAPLAN-style formats (online, adaptive) in the months before Years 3 and 5, so the format isn't a surprise. |
| Years 7 to 10 | 20 to 30 minutes, 3 to 4 times a week | Topic practice from the current unit (from Compass learning tasks), mixed revision of older topics, short written responses with a marking guide; NAPLAN-style practice before Years 7 and 9. The student marks first, then the coach checks. |
| Years 11 and 12 | Built around the assessment calendar | For each subject: the next SAC or internal assessment and the exam. Past-paper questions under timed conditions, marked against the official marking guide or examiners' report; a log of errors by topic; a revision plan that works back from each assessment date in Compass. |

For older students, talk to the student directly in the plan, and agree goals with them, not only the parent.

## Exercise patterns (early primary; adapt for older children)
- **Counting on**: "Start at 7. Jump 3 more. Where do you land?" with a drawn number track; "What's 8 + 2? Start at the bigger number."
- **Subtraction**: take-away stories ("9 Lego bricks, 4 fall off the table…"), counting back on a number track, "how many more to make 10?".
- **Equal sharing and early division**: "Share 12 strawberries between 3 plates. Draw the dots. 12 shared between 3 is __ each."
- **Place value**: "Show 23 on two ten frames", "Which is bigger, 41 or 14?", ordering numbers to 120.
- **Patterns**: "Continue: red, blue, blue, red, blue, blue, __", then "Label it with letters (ABB)".
- **Reading fluency**: a short passage read three times across the week; tick each time it sounds more like talking. Star words read for speed.
- **Writing**: one sentence about a picture, with a three-box checklist (capital letter, finger spaces, full stop); then add a "where" or "when".
- **Spelling**: dictate four words with the week's sound (for example CCVC words like *frog*, *step*), then use one in a sentence.
- **Science and STEAM**: observe something for a minute and write two describing words and one number; build something and say the steps (first, then, last).
Make story problems about the child's interests (from settings).

## Make it look like fun
Younger children engage far more with a sheet that looks like a game. Use `make_practice_sheet.py`'s visual items: a looped `race_track` (or a `number_track` with a car on it) for counting on and back, `objects` rows of bricks, strawberries or stars to count and cross out for takeaways, `share` piles with plates or cars to share them onto, `ten_frame`s, `mobile` balance puzzles for early algebra (after SolveMe Mobiles) and `tick_boxes` checklists. Pick a `theme` (race, space, garden) from the child's interests, and put the child's own words for things in the sheet: if they call subtraction "takeaways", say "takeaways" (alongside "subtraction" once, so they meet the school word too). Older students get the `plain` theme and fewer pictures.

## Check every sheet before it goes out
A child takes a sheet literally, so one mismatch spoils the activity. Before saving a sheet, render it (`pdftoppm -r 60 -png sheet.pdf preview`) and look at every page, checking:
- **Pictures match the question.** If the task is to give something to a picture, the picture mustn't already have it: share wheels onto cars drawn *without* wheels (`car_body`), share food onto plates in front of children (`child`) rather than bare plates, so "share so nobody is sad" makes sense.
- **Counts match.** The number of pictures drawn equals the number in the question (8 wheels means 8 wheels drawn), and the answer works out exactly (12 shared between 3, not 13).
- **Words match pictures.** "The red car is on 9" only if a red car is drawn on 9; don't mention a pit, a ball or a colour that isn't there.
- **Mobiles balance.** Both arms weigh the same, every shape has a whole-number value, and the same shape always has the same value.
- **The answer is reachable.** A number track or race track includes the landing square.
- **Layout.** Each question stays on the same page as its pictures; nothing overlaps the text.
- **Level.** Warm-ups first, then the target items, then one stretch item.
Fix the plan and rebuild until every check passes.

## Games and everyday practice
Board games with number tracks; card games (make 10, snap with sums); shopping with coins; cooking (measuring, halving); counting steps on a walk; reading road signs; Lego builds with a count of bricks by colour. Offer one each week.

## Exercise patterns (secondary)
- **Mathematics**: three worked examples at the current level, five practice questions one level up, one problem-solving question; for seniors, a timed past-paper section.
- **English and humanities**: a paragraph response to a short text or prompt, marked against the rubric's criteria (for example TEEL structure, use of evidence); for seniors, a timed essay plan and one full paragraph.
- **Science**: interpret a graph or data table; explain a result using the key terms; design a fair test.
- **Languages**: vocabulary recall, a short translation, a short spoken response recorded and played back.

## Marking
- Count items correct out of total for the target items only; warm-ups don't count towards the level.
- For written responses, mark against the school's own rubric criteria where Compass has them, or the official marking guide (seniors), and say which criterion each comment relates to.
- Level estimate (unofficial): most target items right on their own → the target level; about half → still at the current level, moving; few → stay at the current level and make next week easier.
- Look for the *strategy*, not just the answer (for example, counted all from one versus counted on). Note it; it's what the next sheet targets.

## Keeping it positive
Ten minutes, then stop. Finish on something they can do. Praise effort and strategy ("you started at the bigger number!"), not being "smart". If the child is upset, stop and try a game version another day.
