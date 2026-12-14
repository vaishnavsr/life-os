# Your Career OS board on your phone (AppSheet)

AppSheet is Google's no-code app builder. It turns your Career OS **Pipeline** sheet into a phone app with a board of jobs grouped by status, a form for adding jobs, and tappable links to each job's files. It's free for personal use. Claude can't build AppSheet apps for you, so this takes about 10 minutes of clicks, best done on a computer. Claude can guide you through it live: say "help me set up my board".

Tested in December 2026 on Android, with a test copy of the Pipeline sheet, then on a real Pipeline of about 170 jobs.

## 1. Create the app
1. Open your **Pipeline** sheet (in the Career OS folder in Google Drive) on a computer.
2. Choose **Extensions → AppSheet → Create an app**. AppSheet opens and reads your columns.
   - Phone only? In Chrome, go to appsheet.com, sign in with the same Google account, then **Create → App → Start with existing data → Google Sheets**, and pick the Pipeline sheet. The editor is cramped on a phone, but it works.

## 2. Fix the columns (Data → Pipeline → columns)
AppSheet guesses each column's type. Change these:

| Column | Set |
|---|---|
| **JOB ID** | Tick **KEY?** (and untick it on ROLE, which AppSheet picks by default; two jobs with the same title would clash). Click the pencil ✏️ and set **Initial value** to `UNIQUEID()`. Untick **Show?** |
| **STATUS** | **Type: Enum** (not EnumList, which would allow several statuses at once). Click ✏️, then set **Valid If** to `Lists[STATUS]` (add the Lists tab as a table first: **Data → +**, then the suggested **Add Table "Lists"** button; set it to **Read-Only**), or paste the list below. The pasted list is simpler; `Lists[STATUS]` picks up statuses you add later. Set **Initial value** to `"00 - INBOX"`, with the quotes. Tick **Allow other values** to clear AppSheet's warning about an empty values list; Valid If still blocks anything that isn't a real status. |
| **JOB FOLDER**, **RESUME**, **COVER LETTER**, **URL** | **Type: Url** (usually already set). Tapping one opens the file or folder. |
| **CURRENT** | **Type: LongText**. It holds a one-line summary, but notes can run longer. |
| **APP. DUE**, **ADDED** | **Type: Date** |
| **LAST UPDATED** | **Type: Date** |
| **STATUS LOGGED**, **NOTION PAGE** | Untick **Show?** These are for Career OS, not for you. |

The status list, if you'd rather paste it than add the Lists table (Valid If):
```
LIST("SUGGESTED","00 - INBOX","01 - DRAFT","02 - SUBMITTED","03 - INT SCREEN","04 - INT FIT","05 - INT CASE","06 - INT FINAL","07 - NEGOTIATION","08 - ACCEPTED","09 - REJECTED - FIRM","10 - REJECTED - ME","11 - ARCHIVED","12 - EXPIRED")
```
If you've renamed any statuses, use your own names.

Click **Save** (top right).

## 3. Settings
In the editor's search box (or the gear icon), find and set:
- **Locale**: your country, e.g. **English (Australia)**, so dates read 24/12/2026 rather than 12/24/2026. If the search doesn't find it, it's in the table's settings: on the Data page, the cylinder-with-gear icon next to "View data source".
- **Sync on start**: on, so jobs Claude adds appear when you open the app.
- **Automatic updates**: on.
- **Personal use only**: on. This keeps the app on the free plan.

Save again.

## 4. The board view
**Views** (the phone icon in the editor's left strip) **→ +** (new view), or edit the view AppSheet made for you:
- **View type**: Deck (or Card).
- **Group by**: STATUS, ascending. **Sort by**: APP. DUE, ascending. Because statuses start with numbers, live jobs (00–07) come first and closed ones (08–12) below; SUGGESTED sorts last.
- **Optional: live jobs only.** If your editor offers slices (**Data → +** or the ⋮ next to the table, "Add slice"; some versions don't show it), add a slice "Active jobs" with this row filter, and point the board at it. Keep a second view on the whole table, e.g. "All jobs" in the menu:
  ```
  IN([STATUS], LIST("SUGGESTED","00 - INBOX","01 - DRAFT","02 - SUBMITTED","03 - INT SCREEN","04 - INT FIT","05 - INT CASE","06 - INT FINAL","07 - NEGOTIATION"))
  ```
  No slice option? Skip it; the grouping above already puts live jobs first.
- Show ROLE as the main text and EMPLOYER, APP. DUE and CURRENT underneath.
- Optional: a **format rule** (Views → Format rules) that colours jobs whose APP. DUE is within 3 days: condition `AND(ISNOTBLANK([APP. DUE]), [APP. DUE] - TODAY() <= 3)`.

AppSheet adds a form for new jobs automatically (the + button). It shows the visible columns; ROLE, EMPLOYER, URL and STATUS are the ones that matter.

## 5. Put it on your phone
Install **AppSheet** from the Play Store or App Store, sign in with the same Google account, and open your app. Or open the app's link in your phone's browser and add it to your home screen.

Tell Claude the app's links so it can save them in your Settings: the **person+ (Share) icon** at the top of the editor shows the app link (`https://www.appsheet.com/start/…`, saved as `board.url`), the editor link (`editor_url`) and an install link for phones (`https://www.appsheet.com/newshortcut/…`, `install_url`). Open the install link on your phone to add the app.

AppSheet may also add a **Statistics** view; keep it or delete it under Views.

## How it behaves (what the test showed)
- **Changes you make in the app reach the sheet straight away.** Move a job to **00 - INBOX** and the next Career OS run drafts it. Moves you make are logged in the job's Job details doc at the next run.
- **Jobs Claude adds appear the next time the app syncs**: when you open it (with Sync on start), when you pull to refresh, or automatically about every 30 minutes.
- **Links open in Google Drive.**
- **If you use the Notion mirror**, move jobs in the app (or the sheet), not in Notion: Notion is only a copy, and a card moved there is put back at the next run.

## Something not right?
- **STATUS is a text box, not a dropdown**: the column is still Text or EnumList. Set it to Enum (step 2).
- **"Column 'STATUS' … should have a list of allowed values"**: tick **Allow other values** on STATUS, or type the statuses into its Values list.
- **Dates look American**: set the Locale (step 3).
- **A new job doesn't show up**: pull down to refresh, or close and reopen the app.
- **Warnings that hidden columns are "unsearchable"**: harmless. They only mean you can't search on JOB ID, STATUS LOGGED or NOTION PAGE, which is intended.
- **SAVE stays greyed out with an error**: if STATUS's Valid If says `Lists[STATUS]` but there's no Lists table under Data, either add the table or paste the `LIST(...)` line instead.
- **The ⋮ menu next to the table shows Delete**: don't use it; that removes the table from the app (your sheet is untouched). Press Esc to close the menu.
