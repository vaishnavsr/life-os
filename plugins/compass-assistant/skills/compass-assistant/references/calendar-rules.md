# Calendar rules

Add an event for anything, from a notice or from the Compass calendar, with a date that changes what the family or the child does. Create it on the running parent's calendar (`calendar.calendar_id`) and invite every parent, the child's own address if set, and `calendar.extra_invitees` (see "Who gets what" in SKILL.md). The child's invite matters: it's their reminder too, and their calendar becomes part of their school record. Add no video-call link unless `calendar.add_video_links` is true.

Before creating, search the calendar for the same title and date, and check the log for the Compass `guid`, so nothing is duplicated. If the school moves or cancels something, update or cancel the event and say so in the summary.

**Two kinds of calendar.**
- **School events** (everything in the table below) go on the running parent's calendar with every parent, the child (if they have an address) and `calendar.extra_invitees` invited.
- **The child's timetable** (their timetabled classes from Compass, `activityType` 1) goes only on the child's own **timetable calendar** (`children[].timetable_calendar_id`, a secondary calendar setup creates and shares with the child's account). Parents can show or hide that calendar in their own Google Calendar if they like, but classes never go on the parents' main calendar. Sync two weeks ahead on each check; title each class by its subject in plain words ("Italian", "PE", "Art", "Class with Ms Bullen") with the room as the location. Recurring patterns are fine but keep them in step with Compass. If the child has no address or no timetable calendar, skip the timetable.
Google Calendar works with phones, watches, smart speakers and displays, so a child can ask "what's on at school today?" without opening Compass.

Write titles a child can read: "Book Week: wear your costume", "Colour run: wear old white clothes", "No school today: pupil-free day". Put details for the parents (cost, what to bring, the consent deadline) in the description.

| Notice says | Event | Timing | Notes in the description |
|---|---|---|---|
| Pupil-free day, curriculum day, professional practice day, school closure | "No school – <child> (<reason>)" | All day | "Arrange care: OSHC / holiday program / family." Add a reminder one week before. |
| Dress-up, theme day, footy day, book week parade, colour run, crazy hair, free dress, gold coin | "<Theme>: wear <costume or clothes> – <child>" | All day | What to wear or bring, any cost. Reminders 5 days before (costumes take time) and the evening before. |
| Excursion, incursion, camp | "<Excursion> – <child>" | The stated times, else all day | Cost, consent and payment deadline (the parent does those), what to bring. Separate all-day reminder event on the consent deadline if one is given. |
| Swimming program, sports carnival, photo day | "<Event> – <child>" | Stated times | What to bring or wear. |
| Early finish, late start | "Early finish <time> – <child>" | At the finish time | Pick-up time. |
| Performances, assemblies parents are invited to, open days | "<Event> – <school>" | Stated times | Venue, tickets. |
| School council, staff meetings, information sessions, orientation sessions | "<Meeting> (FYI) – <school>" | Stated times | For information; no reminders unless the parent is a member or attending. Invitees as usual (the child can be left off if settings say `child_gets_meetings: false`). |
| Public holidays and term start and end | "<Holiday> – no school" / "Term <n> starts" | All day | Term dates help plan care; add a reminder a week before term starts. |
| Parent-teacher interviews, student-led conferences | "<Type> – <child>" | Booked time if known | Booking link location in Compass (no link tokens), plus the agenda if one was prepared. |
| Teacher catch-up the teacher confirmed | "Catch-up with <teacher> – <child>" | Confirmed time | Parents only (not the child, unless asked). The agenda from `reading-results.md`. If only proposed, mark it tentative. |

Don't add to the parents' calendar: the child's timetabled classes (they go to the child's timetable calendar). Don't add at all: routine newsletters, general reminders without a date, fundraising drives with no date that affects the family.

Where a date is ambiguous ("next Friday", "Week 2 of next term"), work it out from the notice date and the state's school term dates (search the education department's official term dates page), and say in the report which date you used.
