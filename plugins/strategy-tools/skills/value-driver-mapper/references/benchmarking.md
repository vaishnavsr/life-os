# Benchmarking: against its own history and against peers

Every company tree is compared two ways, because they tell different stories: against the company's **own history** (the same per-unit metrics over three to five years) and against **peers** (the same metrics, same definition, same year, for comparable companies). This file is the method. Follow it in order; don't skip to "not possible" until step 6 says so.

Peer figures are almost always findable for listed companies and regulated industries. When a test finds none, the usual causes are: no peers were chosen, one search was run for all peers together, the search used the tree's own label instead of the industry's KPI name, or the metric needed deriving and nobody derived it. The steps below remove each of those.

## 1. Pick the metrics (two to four)
- The **per-unit result** of the tree (EBIT or margin per unit of the driving variable, or the nearest the industry publishes, e.g. restaurant-level profit per restaurant, opex per km of network, underwriting result per policy).
- **One or two of the biggest drivers** (e.g. sales per restaurant, restaurant-level margin; totex per customer, network length per customer).
- For each, write the **definition** as a formula of line items any company publishes, and say whether higher or lower is better. Each metric names the tree node it measures.

## 2. Pick the peers (three to five)
- Same country or market, same business model (company-operated versus franchised, regulated versus merchant, insurer versus broker), and a size within reason. Say why each is comparable and note any gap (size, mix, region).
- Write down companies you rejected and why (e.g. "mostly franchised, so its restaurant P&L isn't comparable"). This goes in `sources_tried`.
- Where the market has only one or two players, use the nearest comparable market (another country with the same regulation or model) and say so.

## 3. Look for one source that covers all the peers first
A regulator or industry body often publishes every company's figures on one definition. One such source beats five annual reports. Search for it by country and industry, for example:

| Industry | Examples of cross-company sources |
|---|---|
| Electricity and gas networks | Ofgem RIIO annual reports and regulatory performance data (UK); AER benchmarking reports and RIN data (Australia); FERC Form 1 and EIA-861 (US); Commerce Commission information disclosures (NZ) |
| Water | Ofwat performance data (UK); the Bureau of Meteorology's National Performance Report for urban water utilities (Australia) |
| Insurance and banking | APRA quarterly statistics by insurer and bank (Australia); PRA/FCA data (UK); NAIC statements, FDIC call reports (US) |
| Telecoms | ACMA and ACCC reports (Australia); Ofcom (UK); FCC (US) |
| Airlines and transport | BTS/DOT Form 41 (US); BITRE (Australia); CAA (UK) |
| Health, aged care, education | Government performance reports (e.g. the Productivity Commission's Report on Government Services in Australia); CMS cost reports (US) |
| Charities and not-for-profits | ACNC register (Australia); Charity Commission (UK); IRS Form 990 (US) |
| Retail, restaurants, consumer | No regulator dataset: use each company's own KPIs (step 4) |

These are starting points, not a complete list. Look up the right body for the country.

## 4. Otherwise, go company by company
- **Search for each peer separately**, never all peers in one query. Use the industry's own KPI name and the year: "CAVA fiscal 2025 AUV restaurant-level profit margin", not "Chipotle peers per restaurant profit".
- Read the annual report, results release, investor presentation or 10-K/20-F (fetch the page; snippets are often incomplete). Prior-year figures usually appear as comparatives in the next year's report, which saves searches.
- If one search misses, try the KPI's other names (AUV, average unit volume, average weekly sales, sales per store; opex per customer, cost to serve) or the extended search mode.

## 5. Make the figures comparable
- **Derive** the metric with the same formula for every company when it isn't published (e.g. average weekly sales X 52 = annual sales per restaurant; restaurant-level profit / revenue = margin). Mark it `derived` and write the formula.
- Align the **period** (financial years ending in different months: say so; use the nearest year and flag it), the **currency** (convert with the rate and its date), the **unit** and the **scope** (strip segments the company doesn't share with the peers, such as licensing income or overseas operations).
- If a peer's latest figure is from a different period (e.g. a trailing figure from the third quarter), use it and say so in the figure's `note`.
- Anything you can't align goes in the metric's `comparability` line, which is printed under the benchmark table.

## 6. Record it, run it, and only then decide what's missing
- Put everything in the outline's `benchmark` block (format in `scripts/vdt_outline.py`): period, peers with reasons, metrics with definitions, every figure with year, value, source and status, and `sources_tried`.
- Run `python3 scripts/benchmark.py outline.json`. For each metric it compares the latest year with the average of the earlier years (improving, flat or worse), and with the peer median for the same year (ahead, level or behind; changes within 1% count as flat or level), names the quadrant and counts peers improving and slipping. `check_outline.py` runs the same checks.
- Minimum for a quadrant: three years of company history and at least two peers with a figure for the latest year. Short of that, fill in `partial` with what is missing and what was tried. With thinner data the script still compares what it can (the company's latest year against a single peer, or against peers with no history) and says plainly why there is no quadrant. A one-peer comparison is a pointer, not a verdict: name the peer and the definitional gaps.
- Use `not_possible` only when no peer or no history could be found after steps 3 to 5, and list every source tried. Common real cases: a private company with no published accounts, a first year of a new scheme, a company with no listed or regulated peer anywhere.

## 7. Say what it means
The summary states the quadrant for the key per-unit metric and what it suggests:

| | Better than peers | Worse than peers |
|---|---|---|
| **Improving on its history** | Leading and improving: protect the lead. | Turnaround in progress: likely better management; directionally positive and may keep improving. |
| **Worse than its history** | Ahead of the pack but slipping: either the whole sector is being disrupted (check whether peers are slipping too), or there is real room to improve despite leading. | Under pressure on both counts: the hardest story. |

Use the peer trends to tell the "slipping" cases apart: if most peers are slipping too, it's the sector; if peers are improving, the lead is eroding. Name the comparability caveats that could change the reading. The script gives the numbers; the judgement is yours, in plain words.
