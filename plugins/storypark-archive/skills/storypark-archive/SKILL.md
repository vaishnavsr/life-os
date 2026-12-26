---
name: storypark-archive
description: "Saves a child's Storypark stories, photos and videos from the family's own account and files them in a Google Drive archive. Use whenever the user mentions Storypark, or asks to download, back up, archive or update their child's kinder, daycare, preschool or childcare photos and stories, including \"get the new Storypark photos\", \"set up Storypark Archive\" or \"update the kinder record\"."
---

# Storypark archive

Keeps a lasting record of a child's childcare stories. For a parent or guardian using their own Storypark family account.

In the examples below, the child is called Mia.

## Settings
You need the child's name, the archive folder, whose Google account holds it, and who it's shared with. Use what the user has already told you. If the archive folder has an `archive-settings.txt`, read that. Otherwise ask once, then save the answers there. Never put them in this skill, because it is shared publicly.

## What gets saved

| Kind | Meaning | Default |
|---|---|---|
| `individual` | Stories written about the child | Yes |
| `named` | Group stories whose text names the child | Yes |
| `group` | Other group stories the child is tagged in | Only on request |

`named` means the write-up mentions the child (or another child with the same first name). It doesn't mean they're in every photo, and they may appear in `group` photos too. Don't work out who is in a photo from faces, even if given a reference photo. Say that plainly if asked, and suggest the parent uses face grouping in their own photo app on the `Group stories to sort` folder, then keeps the matches.

Group photos show other people's children, so keep the archive private to the family: never turn on link sharing, and share only with people the user names.

## Steps

### 1. Open Storypark
Use the user's signed-in browser (Claude in Chrome, or Claude's built-in browser). Open `https://app.storypark.com/`, open Menu, expand the child's name and choose Stories. If a child is listed twice, ask which one. If signed out, use the session's secure sign-in card or ask the user to sign in. Never type a password. Storypark may also email a 6-digit code.

Check the heading shows the right child before going on. After a sign-in, work in a new tab.

### 2. Scan
Read `scripts/storypark.js` and run its full text with the page's JavaScript tool, then run `SP.scan('Mia')` with the child's first name. It returns at once and works in the background, so check `SP.status()` every minute or so until `phase` is `scanned` (about 3 minutes for 200 stories). Then `SP.counts()` gives new stories, files and approximate MB for each kind.

The script lives in the page, so don't reload or leave it until step 6. Tool output can be cut at 1,000 characters and blocked if it contains media links, so print only the script's own short reports.

### 3. Say what is about to download
Tell the user the number of stories, files and MB. If they asked for a download or update, that covers the default kinds. Ask first for `group`, which can be many times larger: check it against the Drive account's free space (15 GB on a free Google account) and offer it a month or two at a time.

If there is nothing new, say so and stop. In a scheduled run with nobody there, report what's new and leave the download for when the user asks.

### 4. Download
```js
SP.run('Mia', ['individual','named'])                      // default
SP.run('Mia', ['group'], '2026-11-01', '2026-12-31')       // group stories, by date
```
Poll `SP.status()` until `finished`. Files arrive in Downloads as zips of about 300 MB each. If the browser asks to allow multiple downloads, the user has to allow it. Each story gets a dated folder with its photos, videos and a `story.html` holding the write-up.

`SP.failures()` lists what couldn't be saved. `HTTP 403` on a photo normally means an upload that never finished on Storypark's side, which nobody can view; the centre may still have the original. Photos are originals; videos are Storypark's MP4 version because it doesn't serve the original video. Files marked as not saveable are skipped on purpose. Leave them.

### 5. File them in Drive
Drive makes whoever uploads a file its owner, even inside a folder someone else shared. If the archive should belong to the child, it has to be written through the child's own account.

1. Find the archive account's drive in Google Drive for desktop. Each signed-in account has its own drive letter or folder; check it's the right one. If it's missing, give the setup steps below.
2. Ask once for access to Downloads (read only) and the archive folder.
3. If a shell on the computer is available, unzip straight into the archive folder. Otherwise copy each zip to the workspace, unzip it, and write the files back keeping their folders, within the file tools' limits. For anything too large, or if this isn't available, ask the user to extract the zip and pick the archive folder.
4. List the archive folder and check the file count matches the zips' total.

Never overwrite or delete anything already in the archive.

### 6. Mark as saved
Only after the count matches, run `SP.confirm()`. This makes the next run skip those stories. If the page was reloaded, or the count is short, don't confirm; the next run simply fetches them again. The record sits in this browser profile; `SP.reset()` clears it for a full re-download. Stories edited later aren't fetched again unless it is cleared.

### 7. Report
Two or three sentences: how many stories and files were added, for which dates, where they are, and anything that failed. Mention the zips in Downloads can be deleted; don't delete them.

## One-time setup (the user does this)
1. Choose whose Google account holds the archive. An account in the child's name means the record is already theirs when they're older.
2. In Google Drive for desktop, open Preferences, choose "Add another account" and sign in to it. Its drive appears beside any others.
3. In that drive's My Drive, create a folder, for example `Mia - Kinder and childcare`.
4. At drive.google.com, signed in to that account, share the folder with the parents, leaving General access on Restricted. New files inherit this.

## If the site has changed
If the scan errors or finds no stories, look at the requests the Stories page makes and compare them with the script (`/api/v3/children/{id}/stories`, `/api/v3/stories/{id}`). As a fallback, a family admin can use Storypark's own export on a computer: Edit beside the child's name, Export, Export portfolio. It emails a download link for everything at once.
