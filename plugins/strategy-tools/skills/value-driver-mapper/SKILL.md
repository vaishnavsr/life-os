---
name: value-driver-mapper
description: Maps a company's value driver tree: a clear visual schematic of how it makes money, with the biggest drivers per unit of its natural driving variable (per account, per km of network, per tonne, per chair), benchmarked against its own history and its peers. Works for any industry and country, including not-for-profits and government. Use when the user says "map the value drivers for a company", "how does a company make money", "build a driver tree for a company", "driver tree for a department at a company", or wants to get up to speed on an unfamiliar business before an interview. Produces a picture, a half-page summary and a JSON outline.
---

# Value Driver Mapper

Build a value driver tree (VDT) for any company, from first principles, and explain it in plain language. The main reader is someone getting up to speed on an unfamiliar business who needs to understand the drivers and talk about them intelligently. A live model to enter numbers into is a nice extra, not the goal. This skill knows nothing about jobs or careers; other skills build on its tree.

## Read first
- `references/vdt-rules.md`: the ten rules, the self-check, the evidence rules and the benchmarking quadrant. These are the authority. Follow them exactly.
- `references/house-style.md`: how the tree is drawn.
- `references/driver-hints.md`: driving-variable candidates, as hints only.
- `references/examples/`: five anonymised trees showing what good looks like. **They calibrate quality; they are not templates.** Never copy or adapt a tree found on the web, and don't adapt an example to a company in a different industry.

## Inputs
- A company name (required). Optionally a URL, a country, and a scope.
- **Scope.** Company (default): root at EBIT, split by segment. Focused: root at a lower node one part of the business owns (cost to serve per account, opex per km of network), or built to answer one question. A focused tree must carry a locator up to company profit.
- If the country isn't clear, detect it from the company or ask. Use that country's currency, units, financial year, regulators, public datasets, peers and industry terms, and its industry classification (ANZSIC, SIC, NAICS), with GICS as a fallback.
- If the user has an earlier tree for the same industry and country (check `Driver trees/(country)/(industry)/` in their Career OS local folder, if they have one, or ask), start from it and rebuild it to fit the new company (rule 7).

## Method
1. **Identify the business.** Legal entity, country, ownership (listed, private, government, not-for-profit), industry, segments, business model. Not-for-profit or government: use the funding variant described in `vdt-rules.md`.
2. **Research facts** in order of trust: annual reports, results and investor presentations; regulator and government data for that country; industry bodies and published benchmarks; IBISWorld or similar through the user's own signed-in session only (summarise, never copy or save exports); news. Use the web for facts, never for tree structure.
3. **Choose the driving variable** (rule 3). Test two or three candidates per company and per revenue stream, keep the one that best explains how each part scales, and record why the others were rejected.
4. **Build the blueprint.** Top down: root -> segments -> EBIT per unit X units -> price and cost per unit; volume as a funnel or stock and flow. Bottom up: list the metrics the industry and its regulators actually use and place each by asking what it drives and what drives it. Two or three layers by default; stubs for unimportant segments.
5. **Add figures only where they exist.** Every figure carries source, year and status (reported, derived with the formula, or estimated with the method). Never invent a number; a structure-only tree is fine.
6. **Run the self-check** (see `vdt-rules.md`). Run `python3 scripts/check_outline.py outline.json` for the mechanical part, then review the tree yourself. Rebuild if it fails.
7. **Benchmark** against the company's own history (three to five years) and against peers on the same definition and period. State the quadrant for the key per-unit metrics. If the data isn't there (private companies, new schemes), say so rather than guess.
8. **Find the biggest drivers.** Rough sensitivities where figures allow, otherwise reasoned judgement, labelled as such. Mark the three to five that matter most, each with a one-line reason.
9. **Add levers and open questions** to the leaves they would move (rule 10), drawn from the company's strategy, results and industry practice, including trade-offs between levers.
10. **Connect to the present.** Map recent challenges and strategy (results, news, regulators) onto the tree, e.g. "margin per account down because acquisition cost per customer rose".

## Outputs
1. **Visual schematic** (the main output). Write the outline JSON (format at the top of `scripts/vdt_outline.py`; see `references/examples/*.json`), then run:
   `python3 scripts/render_tree.py outline.json OUTPUT_BASENAME --formats svg,png,pdf`
   The SVG is always made; PNG and PDF need Chrome, Chromium or rsvg-convert. Look at the picture before delivering it, and fix labels that wrap badly or overlap.
2. **Summary for people**, "How (company) makes money": half a page in full sentences covering the driving variable and why, the biggest drivers, the history-and-peers quadrant (or why it couldn't be done), and current challenges. Plain language, no jargon without a gloss.
3. **Structured outline** (JSON) so other skills can build on the tree without redrawing it.
4. **Optional, off by default:** a Freeplane map (`python3 scripts/write_mm.py outline.json out.mm`, add `--formulas` for a recalculating model) and a per-unit economics table (company over time and peers).

## Where outputs go
- Standalone: return them in chat and save files where the user asks.
- Called by another skill (e.g. Career OS): save into the folder that skill names and hand over the outline.
- If the user keeps a Career OS local folder, offer to save the tree under `Driver trees/(country)/(industry)/` so the next company in that industry starts from it.

## Rules
- Evidence rules: every figure has a source and a status; forecasts are labelled; conversions show the rate and year.
- No guessing dressed up as fact. Where data is thin, say what is missing and how any estimate was made.
- Keep personal details out of anything saved to a shared repository.
