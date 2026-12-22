# Changelog: Strategy Tools

Newest first. Versions follow [Semantic Versioning](https://semver.org/). The full Life OS changelog is in the repository root.

---

## Strategy Tools 0.2.1 (2026-12-22)

### Fixed
- `value-driver-mapper`: the skill's description is now quoted. Without quotes, its header wasn't valid YAML, which could stop the skill loading.

---

## Strategy Tools 0.2.0 (2026-12-22)

### Added
- **Business concept map** (`business-concept-map` skill, moved from Career OS 0.9.0). A one-page map of how any business works: the business model, the market chart where price and volume settle, and a +/− influence diagram of the forces on each side, on a whiteboard. It pairs with the Value Driver Mapper, which covers the money side.
- **One-page venture plan** (`one-page-venture-plan` skill, moved from Career OS 0.9.0). Interviews a founder and builds a one-page plan for a new venture: vision, objectives, roadblocks, KPIs, 1 and 3 year targets, and quarterly actions. Also reviews an existing plan each quarter.

### Upgrade notes
- If you already saved these as personal skills in Claude, remove those copies after updating so you don't have two of each.

---

## Strategy Tools 0.1.2 (2026-12-14)

### Added
- **Strategy in a nutshell**, the first page of every company tree: three plain answers recorded in a new `nutshell` block in the outline. What problem does the company solve, for whom, when and where? Why do its customers think its offering is better? How does it keep delivering that, efficiently, over time? `render_tree.py` draws it as its own page (`<name> - strategy in a nutshell`) and puts it first in the PDF (merged with pypdf, pdfunite or qpdf). The check asks for it on company trees.
- **Definitions** replace the key: one plain sentence per term, one per line, so someone with no background in the industry can follow the tree. `definitions` in the outline (the old `key` still works).
- A note under each picture: figures are rounded, money is in $, "~" marks worked-out, estimated or rounded figures, and sources are in the outline.

### Changed
- **Simpler boxes.** Each box reads "plain name (unit)" with the value underneath, without the "(reported)" tag. Values are rounded for reading: two significant figures for small numbers ($0.13, not $0.1253), whole numbers from 100 to 9,999, and k, m or bn above that ($18m). Benchmark figures keep three significant figures so close peers stay distinguishable.
- **One money unit.** Money is always in dollars. The check rejects cents and scaled units such as $m (give the full number; the picture adds m or bn), and flags any abbreviation in a box that isn't in the definitions.
- Long titles and "path to profit" lines now wrap instead of running off the picture.
- House style and SKILL.md updated to match (plain words for a newcomer, single money unit, rounding, nutshell first). The five examples are marked `example` and re-rendered; one undefined abbreviation (FIT) was defined.

### Upgrade notes
- Outlines written before 0.1.2 still render. Company trees without a `nutshell` block, or with cents, $m units or undefined abbreviations, now get check warnings.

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
