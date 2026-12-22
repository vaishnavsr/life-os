# Checker

Part of [Life OS](../../README.md). Checker goes through your Gmail so bills, deadlines and replies don't slip past you.

> "Run checker."
> "What's due?"
> "Who do I need to reply to?"

## What it does
- **Bills and deadlines** go on your Google Calendar, with reminders before they're due. It opens PDF bills when the due date isn't in the email, and leaves out anything already paid or on direct debit.
- **Confirmed appointments** go on your calendar, with the right family members invited if you set that up.
- **Replies you owe** are kept in a running list, and ticked off once you've replied.
- **Your corrections stick.** Tell it "that's on direct debit" or "ignore these", and it follows that next time.

You get one short summary: what's urgent, what was added, who's waiting on you, and what it couldn't work out.

## Install
1. In Claude, connect **Gmail**, **Google Calendar**, **Google Drive** and **Google Sheets**.
2. Add the marketplace `vaishnavsr/life-os` and install **checker**. In Claude Code, run:

   ```
   /plugin marketplace add vaishnavsr/life-os
   /plugin install checker@life-os
   ```
3. Start a new chat and say **"set up Checker"**. It proposes settings from your calendar and recent bills, asks about the gaps, and does the first run with you. It can then run on a schedule, if your Claude plan includes scheduled tasks.

## Your data
Your settings, reply list and bills are kept in a private Google Sheet called "Checker" in your own Drive. Nothing personal is stored in this plugin.

## Safety by design
Checker never sends, archives or deletes email, never pays anything, and never changes calendar events it didn't create. It flags bills that look like scams instead of adding them.

## Limits
Only Gmail is covered for now. Alerts that other services send to Gmail are picked up, but WhatsApp, text messages and marketplace inboxes aren't read directly.

## Licence
MIT.
