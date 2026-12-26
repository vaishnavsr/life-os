# Life OS

Claude plugins that run parts of your life on your own Google Drive (or Notion) and email. There's one plugin per life area, and each area follows the same pattern:

- **Check**: periodically measure progress against your long-term targets.
- **Change**: adjust course when a check shows you're off track.
- **Concentrate**: the everyday work, where about 80% of the effort goes.

## Plugins

| Plugin | Life area | What it does | Status |
|---|---|---|---|
| [**career-os**](plugins/career-os) | Contributions: career, voluntary work, creations | Experience library from old resumes and story interviews; new roles suggested from your job alerts; for every job you save, a strategy in a nutshell, a role impact hypothesis, and a tailored resume and cover letter; an application pipeline that updates itself from your inbox, with a board on your phone; interview prep and debriefs | Available (v0.9.1) |
| [**strategy-tools**](plugins/strategy-tools) | Contributions: strategy and company research | Value Driver Mapper: a one-page strategy in a nutshell, then a clear picture of how any company makes money, with the biggest drivers per unit in plain terms, benchmarked against its own history and its peers; works for any industry and country. Also one-page business concept maps and venture plans | Available (v0.2.1) |
| [**compass-assistant**](plugins/compass-assistant) | Relationships: family and school | Greatly reduces how often you need to log in to your child's Compass school portal: an end-of-day summary of what matters, school dates (dress-up days, pupil-free days, excursions) in the parents' and the child's calendars, reports and rubrics kept in Google Drive (master copy in the child's own account, if they have one), results explained, a weekly learning coach (practice plan and sheet against the state's curriculum, marked from photos, with a progress tracker), teacher emails drafted when it matters | Available (v0.5.0) |
| [**storypark-archive**](plugins/storypark-archive) | Relationships: family and childcare | Saves your child's Storypark stories, original photos and videos into dated folders in Google Drive (in the child's own account, if they have one), then only fetches what's new | Early version (v0.1.0) |
| [**checker**](plugins/checker) | Everyday life admin, across all areas | Goes through your Gmail: puts bills, deadlines and confirmed appointments on your calendar, and keeps a running list of the emails you still need to reply to | Available (v0.1.0) |
| [**wealth-tools**](plugins/wealth-tools) | Wealth: home loans | Mortgage Rate Monitor: a monthly check of your Australian home loans against the market, with switching and exit costs worked out, and a negotiation email left in Gmail Drafts when it's worthwhile | Available (v0.1.0) |

More areas (health, home, relationships, learning, legacy) may follow.

## Install
1. In Claude, open **Settings → Connectors** and connect **Gmail**, **Google Drive**, **Google Sheets** and **Google Docs** (plus **Google Calendar** for Checker and Compass Assistant, and **Notion**, if you want to use it).
2. In Claude's plugin settings, add the marketplace `vaishnavsr/life-os`, then install the plugins you want (start with **career-os**, or **strategy-tools** if you only want to map how companies make money). In Claude Code, run:

   ```
   /plugin marketplace add vaishnavsr/life-os
   /plugin install career-os@life-os
   /plugin install strategy-tools@life-os
   /plugin install compass-assistant@life-os
   /plugin install checker@life-os
   /plugin install wealth-tools@life-os
   /plugin install storypark-archive@life-os
   ```
3. Start a new chat and say **"set me up"**.

See the [Career OS README](plugins/career-os/README.md) for what setup does, the Claude plan you need, and day-to-day use. For Compass Assistant, say **"set up Compass Assistant"** instead; see its [README](plugins/compass-assistant/README.md). For Checker, say **"set up Checker"**; see its [README](plugins/checker/README.md). For Wealth Tools, say **"run the mortgage rate monitor"**; see its [README](plugins/wealth-tools/README.md). For Storypark Archive, say **"set up Storypark Archive"**; see its [README](plugins/storypark-archive/README.md).

## Credits
Career OS bundles **Interview Coach** by Noam Segal (https://github.com/noamseg/interview-coach-skill) under the MIT licence.

## Changes
See the [changelog](CHANGELOG.md) for what was added, changed or removed in each version.

## Safety by design
These plugins never send email, never submit applications or forms on your behalf, never pay or give consent for you, and never type or store your passwords. Your data stays in your own Google Drive or Notion; nothing personal lives in this repository.

## Licence
MIT.
