# Changelog: Strategy Tools

Newest first. Versions follow [Semantic Versioning](https://semver.org/). The full Life OS changelog is in the repository root.

---

## Strategy Tools 0.1.1 (2026-12-14)

### Fixed
- **Peer benchmarks now work.** The skill had no method for finding peers, so test runs left the peer half empty. A new `references/benchmarking.md` sets one out: pick two to four metrics and three to five peers (with reasons and rejected peers), look first for a regulator or industry dataset that covers every peer, otherwise search each peer separately by the industry's own KPI name, derive and align the figures (period, currency, scope), and only then call anything missing. Tested on a US restaurant chain against three peers (restaurant-level profit per restaurant, sales per restaurant, restaurant-level margin, FY2023 to FY2025), and the regulator route checked for a UK electricity network (Ofgem's annual electricity distribution report and data).
- **Benchmarks with thin data.** With one peer, or no company history (e.g. the first full year after an acquisition), `benchmark.py` and the picture used to show nothing. They now compare what they can and say why there is no quadrant.
- **Freeplane formulas.** With `--formulas`, a parent that had a lever, question or "prop. to." box attached got no formula, so most of a real tree didn't recalculate. Those boxes are now left out of the formula instead of blocking it, and stubs carry a value. Checked on all five examples and the test tree: every parent has a formula that points at real nodes and evaluates correctly.

### Added
- **Choosing the unit, made explicit** (`vdt-rules.md` rule 3, `SKILL.md` step 3, `driver-hints.md`): settle who earns what first (a franchisor earns fees from franchised stores; only stores it runs itself carry the full store P&L), split formats that run on different economics into segments, use the unit management allocates capital by at the top, and allow nested units below it (rent per store = m² X rent per m², and so on) as long as they multiply back up to EBIT. Tested on a US restaurant chain and an Australian fuel-and-convenience network.
- A `benchmark` block in the JSON outline: peers and why, metrics with definitions and which way is better, every figure with year, source and status, sources tried, and `partial` or `not_possible` with reasons.
- `scripts/benchmark.py`: compares the latest year with the average of earlier years and with the peer median for the same year, names the quadrant, counts peers improving and slipping, and can save a Markdown table.
- The picture now ends with a benchmark table (own history, peers, what it suggests) when the outline has a `benchmark` block.
- `check_outline.py` checks that a company tree (or each segment) starts as number of units X EBIT per unit before breaking the per-unit result into drivers (rule 2), and flags a missing benchmark, figures without source or status, derived figures without a formula, fewer than three years of history or fewer than two peers (unless `partial` explains why), and "not possible" without the sources tried.
- A plugin icon.

### Changed
- The five worked examples now record which driving variables were rejected and why (added at publication; the originals didn't record them), and say that a benchmark isn't possible for an anonymised, structure-only tree, so each passes its own self-check. Pictures redrawn.
- Units and closing brackets no longer split across lines in the picture, and the "Biggest drivers" footer drops the leading operator.

### Upgrade notes
- Nothing to do. Outlines written for 0.1.0 still render; `check_outline.py` will now ask for a `benchmark` block.

## Strategy Tools 0.1.0 (2026-12-13)

### Added
- **Value Driver Mapper** skill: maps the value driver tree for any company, in any industry and country, from first principles and the ten rules in `references/vdt-rules.md`. Company-wide or focused scope, a "how it funds itself" variant for not-for-profits and government, a self-check, and benchmarking against the company's own history and its peers.
- Outputs: a visual schematic (SVG, PNG, PDF), a half-page "how the company makes money" summary, and a structured JSON outline other skills can build on. Optional Freeplane `.mm` export, with live formulas on request.
- Scripts: `render_tree.py` (picture), `write_mm.py` (Freeplane), `check_outline.py` (mechanical self-check). Python 3 standard library only; PNG and PDF need Chrome, Chromium or rsvg-convert.
- Five anonymised worked examples (energy retail, gas retail, metering services, signage printing, private health insurance) with notes.

### Known limitations
- *(Fixed in 0.1.1.)* **Peer benchmarks are not yet working in tests.** In two test runs (a UK electricity network and a US restaurant chain), the skill built each tree and compared it with the company's own history, but no peer figures were found, so the peer half of the benchmark was left empty and flagged. Treat peer comparisons as unreliable until this is fixed.
