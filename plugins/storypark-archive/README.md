# Storypark Archive

Part of [Life OS](../../README.md). For families whose childcare, kinder or preschool uses **Storypark**.

> "Get the new Storypark photos."
> "Update the kinder record."
> "Include the group stories from November."

## What it does
It uses your own signed-in browser to save your child's stories, with their original photos and Storypark's MP4 videos, into dated folders in Google Drive. Each story keeps its write-up as a page you can open offline. After the first run, it only fetches new stories.

- **Saved by default:** stories written about your child, and group stories that name them.
- **On request:** the other group stories they're tagged in, by date range. These can run to many gigabytes.

It doesn't identify children by their faces. To find your child in group photos, use face grouping in your own photo app.

Only need a one-off copy? Storypark has its own export for family admins: Edit beside your child's name, then Export.

## Install
1. Install **Claude in Chrome** (or use Claude's built-in browser), the Claude desktop app and **Google Drive for desktop**.
2. Add the marketplace `vaishnavsr/life-os` and install **storypark-archive**. In Claude Code, run:

   ```
   /plugin marketplace add vaishnavsr/life-os
   /plugin install storypark-archive@life-os
   ```
3. Start a new chat and say **"set up Storypark Archive"**.

**Recommended:** keep the archive in a Google account in your child's name, shared with the parents. Drive makes whoever uploads a file its owner, so the skill writes through that account's own drive.

## Safety by design
- It never types or stores your password.
- It only reads Storypark: it never posts, comments, edits or deletes there.
- It skips anything the centre has marked as not saveable.
- Group photos include other people's children. Keep the archive private to your family.
- Your child's details stay in your own accounts. Nothing personal lives in this repository; please keep it that way in issues and pull requests.

## Limits
- Early version. Finding and downloading stories has been tested on a real account; filing them in Drive hasn't been tested end to end.
- It relies on how Storypark's website works today, which can change without notice.
- Your computer must be on, with the browser open.
- Storypark is a trademark of its owner. This is an independent tool, not affiliated with or endorsed by Storypark. Check Storypark's terms and your centre's photo policy.

## Tests
`node plugins/storypark-archive/tests/test_storypark.js`

## Licence
MIT.
