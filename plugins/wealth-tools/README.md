# Wealth Tools

Part of [Life OS](../../README.md). Tools for looking after your money, starting with your home loan.

## Mortgage Rate Monitor
> "Run the mortgage rate monitor."
> "Run the mortgage rate monitor but don't create drafts."

Once a month, it reviews your Australian home loans against the market:
- **Your loans.** Reads lender emails in Gmail to work out your current rates and any negotiations under way. If PocketSmith is connected, it also reads balances and the rate you're actually being charged.
- **The market.** Pulls advertised rates, cashback and fees from Open Banking public data, then confirms the best ones on lenders' websites.
- **A decision for each property.** Stay, negotiate, refinance candidate, pending verification or reject.
- **A negotiation email** in Gmail Drafts, when it's worthwhile, for you to review and send.
- **Exit costs.** Tracks what each lender charges to leave in a private Google Sheet.

### How it judges a refinance
The new rate must be lower, and confirmed cashback must cover every switching cost plus $250 per property (you can change this). Interest savings are never used to justify a switch, and the cost of leaving the new lender is checked first.

## Install
1. In Claude, connect **Gmail**, **Google Drive** and **Google Sheets**. **PocketSmith** is optional.
2. Add the marketplace `vaishnavsr/life-os` and install **wealth-tools**. In Claude Code, run:

   ```
   /plugin marketplace add vaishnavsr/life-os
   /plugin install wealth-tools@life-os
   ```
3. Start a new chat and ask for a dry run first. It can then run monthly, if your Claude plan includes scheduled tasks.

## Your data
Loan details stay in your Gmail, your Google Sheet and your own scheduled task. Nothing personal is stored in this plugin. The skill's `references/private-context.example.yaml` shows the optional hints you can put in the scheduled task; never commit a filled-in copy.

## Safety by design
It never sends email, contacts a lender or commits you to anything. PocketSmith is used read-only.

## Limits
Australian home loans only, and the government fee notes are written for Victoria. Lender data can contain errors, so check figures with your lender. This is a personal automation tool, not financial advice.

## Tests
`python3 -m pytest -q plugins/wealth-tools/tests`

## Licence
MIT.
