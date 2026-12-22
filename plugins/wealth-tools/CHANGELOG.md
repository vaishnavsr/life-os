# Changelog: Wealth Tools

Newest first. The full Life OS changelog is in the repository root.

---

## Wealth Tools 0.1.0 (2026-12-22)

### Added
- **Wealth Tools**, a new plugin for looking after your money. Its first skill is **Mortgage Rate Monitor** (`mortgage-rate-monitor`), a monthly check of your Australian home loans against the market. It reads lender emails in Gmail, compares verified rates, works out switching and exit costs, and leaves a negotiation email in Gmail Drafts when it's worthwhile. It never sends email or contacts lenders.

### Upgrade notes
- If you already saved `mortgage-rate-monitor` as a personal skill in Claude, remove that copy once the plugin works, and check that any scheduled task uses the plugin's version.
