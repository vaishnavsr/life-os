# Value driver tree rules

A value driver tree (VDT) depicts the economic model of a business. It follows cause and effect, and is one-to-many from one layer to the next, like any tree diagram. It is also **mathematical**, and it expresses deeper layers **as a function of a driving variable**.

Most "VDTs" found online are not VDTs. A P&L broken into boxes is only a mathematical logic tree (there is no driving variable). An issue tree, 5 whys or root cause tree is not mathematical at all. Do not copy or adapt trees found on the web, however good they look. Build each tree from first principles: research the business, then apply the rules below. Use the web for facts (annual reports, regulator data, industry metrics), never for tree structure.

## The rules every tree must follow
1. **Mathematical.** Each parent is computed from its children through a known accounting or operational definition, e.g. gross margin = revenue - COGS, or cycle time = touch time + wait time. Where the exact relationship isn't known but one variable clearly drives another, use dependent = correlation factor X independent, shown as "prop. to." and say so.
2. **Per unit of a driving variable.** Each segment is EBIT per unit X number of units, where the unit is the variable that best describes how both revenues and costs scale (per account, per km of network, per m² printed, per policy). A business can use a different unit for each revenue stream when they scale differently (per meter sold, per install, per read).
3. **Choose the driving variable deliberately.** This is the main decision in every tree. Test two or three candidates and keep the one that best explains how each part of the tree scales. Record why the others were rejected. Example: for an electricity distributor's operating costs, number of homes and consumption per meter were rejected; total network length was chosen, because poles, wires, substations and transformers scale with length.
   - **Settle who earns what first.** In a franchise, licence, agency or dealer model, the store's margin is earned by the operator (the franchisee), who pays the brand owner a fee: a royalty, a rent, or a share of gross profit. The brand owner's tree counts the fees it receives per franchised store, and the full store P&L only for the stores it runs itself. Where both exist, split them, because they make money differently.
   - **Split formats that run on different economics** into segments (e.g. fuel sites and non-fuel stores; drive-throughs and food-court sites), each with its own per-unit tree.
   - **The top unit is the one management allocates capital by** and the industry reports (per store, per restaurant, per site), so it can be benchmarked. Size differences between units are handled one layer down.
   - **Nested units.** Below the top unit, a branch may use a different physical driver where it explains differences between units better: rent per store = m² X rent per m², labour per store = crew hours X wage, covers per restaurant = seats X turns. Each layer still multiplies back up, so the tree adds up to EBIT at the root.
4. **Root on the left, branching to the right.** The most dependent variable is the root; each layer expands to the right, down to the most independent variables (the leaves).
5. **Only as deep as useful.** Two or three layers are usually enough to show where the biggest differences are. Go deeper only on the branches where it changes the conclusion, and leave unimportant segments as stubs.
6. **Segments are a design choice.** Split by customer segment and product, by business unit, or by revenue stream; or use separate trees when the economics differ.
7. **Fit the country, the industry and the company.** Use the company's own terms and the metrics its local industry and regulators actually use. The same industry can run on different economics in different countries.
8. **Soft drivers link to hard ones.** Non-financial drivers (employee retention, customer satisfaction, safety, quality, rework) appear only where they connect through a stated relationship to a financial node, e.g. retention -> replacement cost per employee -> cost per employee.
9. **Volume is built, not assumed.** Build the number of units from a funnel (market size X awareness X interest X conversion) or from stock and flow (current + acquired - churned - closed). Build market size from things you can count (e.g. vehicles X penetration X print area / print lifecycle).
10. **Levers are not maths.** Improvement ideas, hypotheses and open questions attach to the leaf they would move, in a distinct style, and never take part in a formula.

## Scope: whole company or a focused tree
- **Company** (default): root at EBIT, split by segment, then each segment as EBIT per unit X number of units.
- **Focused**: root at a lower node that one part of the business owns (cost to serve per account, opex per km of network, collections cost per customer, revenue per chair), or to answer one question. Show where the focused root sits in the company tree (the `locator`), so the reader never loses the link to profit.

## Not-for-profits and government: the funding variant
Use "how it funds itself and where the money goes". The root is the surplus or deficit (or net funding position) rather than EBIT. Funding is per client, service unit or unit of the thing the money follows (per container, per student, per bed-day); cost is per service; and the outcomes the funder measures sit beside the money as measured outcomes, linked to the cost nodes they depend on (rule 8). Money that only passes through (e.g. a refund collected and paid on) is shown, but labelled as pass-through so it isn't mistaken for margin. Set `"variant": "funding"` in the outline.

## Self-check before output
Run `scripts/check_outline.py` for the mechanical checks, then review the tree against the rules yourself. Reject and rebuild if:
- any parent can't be written as a formula of its children, or a node is missing its operator or unit;
- the root (or, with segments, each segment) doesn't split first into number of units X EBIT per unit, with the per-unit result then broken into its drivers (e.g. EBIT = restaurants X EBIT / restaurant, not restaurant-level profit minus head-office costs at the top);
- there is no driving variable, or it wasn't tested against alternatives;
- it is really a P&L, issue tree or KPI list in tree form;
- a label doesn't match its contents (e.g. "CAPEX" holding rent and staffing), a unit is wrong (e.g. a demand charge in $/MWh), or an item that can go either way (e.g. net risk equalisation) has a fixed sign;
- a focused tree has lost its link to company profit;
- it is deeper than needed, or the biggest drivers aren't obvious at a glance.
- there is no benchmark, or it says "not possible" without listing the peers and sources tried.

## Evidence rules
- Every figure has a source and a year, and is marked **reported** (as published), **derived** (with the formula) or **estimated** (with the method).
- Forecasts are labelled as forecasts. Conversions show the rate and year.
- Never invent a number. A tree with structure only is still useful.
- Where data is thin, say what is missing and how any estimate was made.
- Licensed databases (IBISWorld and similar): summarise only, through the user's own signed-in session, and never save exports unless the user's licence allows it.

## Benchmarking: own history and peers
Compare the company two ways, because they tell different stories: against its own history (the same per-unit metrics over the last three to five years) and against peers (the same metrics for comparable companies in the same market). The method (choosing metrics and peers, where to find the figures, making them comparable, the minimum data for a quadrant) is in `benchmarking.md`.

| | Better than peers | Worse than peers |
|---|---|---|
| **Improving on its history** | Leading and improving: protect the lead. | Turnaround in progress: likely better management; directionally positive and may keep improving. |
| **Worse than its history** | Ahead of the pack but slipping: either the whole sector is being disrupted (check whether peers are slipping too), or there is real room to improve despite leading. | Under pressure on both counts: the hardest story. |

State which quadrant the company is in for its key per-unit metrics and what that suggests. Where figures aren't available (common for private companies, and for the first year of a new scheme), say that the benchmark couldn't be done, or could only be done in part, and why. Peers' figures must be on the same definition and period; if they are not, say so.
