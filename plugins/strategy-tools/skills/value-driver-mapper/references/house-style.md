# House style for drawing a tree

Follow these when drawing a tree. `scripts/render_tree.py` and `scripts/write_mm.py` already do.

1. **The root is EBIT, split by segment and summed.** Retail EBIT = residential electricity + residential gas + SME electricity + SME gas; group EBIT = fleet + commercial + digital; insurer EBIT = operational + investment. (Funding variant: the root is the surplus or deficit.)
2. **Each segment is "EBIT per unit X number of units".** The unit depends on the business.
3. **The per-unit side.** EBIT per unit = price or revenue per unit - variable cost per unit - fixed cost per unit, broken down further only where it matters.
4. **The volume side is a funnel or stock and flow.** Funnel: market size X awareness (share of voice) X interest (click-through) X sales conversion = new units. Stock and flow: current units + acquisitions - churn - closures. Market size is built up from countable things.
5. **The operator starts each node label: `+`, `-`, `X`, `/`.** The first child of a parent has none, so each set of children reads as a formula from top to bottom. `[ ... ]` groups terms, e.g. `[ energy + network + environmental + market + metering costs ] X consumption`.
6. **Every node shows its unit in brackets at the end:** ($), (#), (%), ($ / MWh), (m²), (hrs).
7. **Use the industry's own terms and abbreviations** (CTA, CTS, B&DDE, TOTEX, SoV), and spell each out once in a key.
8. **Highlight the key volume driver** in bold italics. In the energy trees, consumption per customer connection is bold italic because it drives both revenue and cost of goods sold, and it appears in both branches.
9. **"prop. to." marks a proportional (correlation) relationship**, in a grey box.
10. **Levers and hypotheses are separate from the maths.** Cyan-green boxes (dashed link, italic text) attached to the leaf they would move. They are ideas to test and never part of a formula.
11. **Open questions and assumptions sit on the nodes they affect**, in the same accent style, e.g. "Assume 55% of marketing spend is acquisition: is this consistent across all states?"
12. **Depth only where it matters.** Unimportant segments stay as stubs (dashed grey box); the branch being explored goes as deep as it needs. Default to two or three layers.
13. **Colour.** Either shades by layer (green root, then blues that lighten with depth), with optional extra colours grouping cost and revenue types (grey for fixed charges, pink for demand, yellow for solar, red for opex); or one colour per top-level branch. Levers always use the distinct accent colour.
14. **Biggest drivers.** The three to five that matter most get an orange outline and a number; the footer says why each matters.
15. **Focused trees** carry a locator: the path from the focused root up to company profit.
16. **Footer.** Legend, the driving variable and why, the biggest drivers, and the key to abbreviations.

## Outline format
Both scripts read the JSON outline described at the top of `scripts/vdt_outline.py` (schema `vdt-outline/1`). The `.json` files in `examples/` are working samples.

## Freeplane
`write_mm.py` writes Freeplane maps with the automatic layout and level colours. Add `--formulas` for a `Value` attribute per node and parent formulas that reference child node IDs, so the tree recalculates once leaf values are entered.
