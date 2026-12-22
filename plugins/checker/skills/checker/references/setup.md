# Checker setup

Run this when there is no Checker sheet, when its Settings tab is empty, or when the user asks to change settings.

## On a scheduled run with no settings

Don't ask questions and don't create events or invites. Send one line: "Checker isn't set up yet. Open a chat and say 'set up Checker'."

## With the user in the chat

1. **Check the tools.** Gmail, Google Calendar, Google Drive and Google Sheets. If one is missing, say which to connect.
2. **Find what you can yourself.** Read the calendar list, and the last 45 days of bill emails, to propose the calendars, billers and automatic payments. Use what the user has already told you.
3. **Show the proposed settings and ask only about the gaps**, in one short group:
   - Is anything on direct debit or already in your calendar, so it should be left out?
   - Who should be invited to which events? For example, both parents on anything for a child.
   - Do other tools already handle some emails, such as job applications or school notices?
4. **Create the sheet** with the tabs below, and fill in Settings.
5. **Do the first run together.** Show what would be added to the calendar and ask before adding it. Save corrections to Rules.
6. **Offer a schedule**, for example once every morning. Tell the user each scheduled run starts a new chat, but the sheet carries everything over. Create it only if they say yes.

## Tabs

| Tab | Columns |
|---|---|
| Settings | Setting, Value |
| Rules | Rule, Added on |
| Reply list | Thread ID, From, Subject, What they want, Received, Reply by, Status (OPEN / DONE / IGNORE), Link, Notes |
| Bills and deadlines | Message ID, Item, Property or person, Amount, Due date, How it's paid (MANUAL / AUTO / UNKNOWN), Status (OPEN / PAID / IGNORE), Calendar event ID, Notes |
| Log | Run time, Covered up to, Events added, Problems |

## Settings

| Setting | Meaning | Default |
|---|---|---|
| timezone | For dates and the summary | The calendar's time zone |
| language | Spelling and currency, e.g. "Australian English, AUD" | The user's own |
| deadlines_calendar | Calendar for bills and deadlines | Main calendar |
| appointments_calendar | Calendar for bookings | Main calendar |
| reminder_days | Days before a due date to remind | 3, 1 |
| video_links | Add a video-call link to events | false |
| properties | Short names, e.g. "Home", "Rental" | none |
| billers | Companies that send bills | Found from email |
| auto_paid | Bills on direct debit | none |
| skip | Things to leave out completely, e.g. a mortgage already in the calendar | none |
| invites | Kind of event → email addresses, e.g. "anything for a child → both parents" | nobody |
| handled_elsewhere | Senders or topics another tool covers | none |

The sheet holds personal details, so keep it private: never share it, or copy its contents anywhere public.
