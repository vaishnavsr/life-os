# Worked examples

Five value driver trees built by hand by an experienced strategy practitioner, published as examples of **what a good tree looks like**. They calibrate quality; they are not templates, and they cover only a few industries. Build every new tree from the rules in `../vdt-rules.md`, not by adapting one of these.

All five are **structure only** (no figures), and all names of clients, sister companies, products and states have been removed. Each has a picture (`.png`, `.svg`), an editable Freeplane map (`.mm`) and the outline (`.json`) the skill's scripts read.

Tidy-ups made when these were published: units written consistently (MWh, not MwH); demand charges shown per kW of peak demand rather than per MWh; a node labelled "CAPEX" that held rent, staffing and overheads relabelled "Fixed costs" (with its parents renamed to match); the sign on risk equalisation shown as +/-; thresholds that change with the rule marked as illustrative; a stray closing bracket removed; abbreviations spelled out in a key. The original trees did not record which driving variables were rejected; the `rejected` lists in the outlines were added when the examples were published, so each example passes its own self-check. Being anonymised and structure only, the examples have no figures, so each outline's `benchmark` block says the benchmark isn't possible.

## 1. Energy retailer, electricity and gas (`energy-retailer-electricity-gas`)
**Business.** An Australian energy retailer selling electricity and gas to households and small business.
**Driving variable.** Number of customer connections (supply points to customers' premises), by segment and fuel.
**What makes it good.**
- Consumption per customer connection drives both revenue and cost of goods sold, so it is shown in both branches and explains exactly why usage changes margin.
- Each tariff component (fixed, standard, demand, solar) is its own revenue minus cost, which isolates the margin on each; colour groups them.
- Opex is split into cost to acquire, cost to serve and bad debt, the three levers a retailer manages.
- The customer connection count is split by tariff type (standing offer, discounted, legacy, acquired), which shows how mix moves margin.
- Assumptions are written on the tree as open questions. SME segments are stubs, so depth goes only where it matters.

## 2. Gas retailer in one state (`energy-retailer-gas-one-state`)
**Business.** The gas side of the same retailer, for a single state.
**Driving variable.** Number of customer connections (gas).
**What makes it good.** It shows a tree being reused and tailored for one market: the same structure, with tariff steps for gas price and consumption, the opex branch expanded, and a stub for a new product line. This is rule 7 and the "start from your own earlier tree" step in action.

## 3. Metering services provider (`metering-services-provider`)
**Business.** A company that sells, installs, maintains, reads and decommissions electricity meters. Built for a case study on what a shift to digital meters does to the economics.
**Driving variable.** A different unit for each revenue stream: meters sold, installs, meters maintained, reads and data-provision meter-years, meters decommissioned.
**What makes it good.** It is a **focused tree** that answers one question in two or three layers per branch. The volume driver changes with the stream so each stream scales correctly, and hypotheses ("digital meters have lower O&M per meter") sit beside the leaves they would move.

## 4. Signage printer (`signage-printer`)
**Business.** A printer of vehicle and outdoor signage with three business units (fleet, commercial, digital).
**Driving variable.** Square metres printed.
**What makes it good.**
- **Market size is built from countable things:** vehicles or outdoor surfaces in target markets X print penetration X print area per surface / print lifecycle (itself "prop. to." print lifespan and frequency).
- Volume is then market share capture = share of voice X sales conversion.
- Levers are tied to specific cost lines, and trade-offs between levers are visible (a more portable finished product cuts transport cost but raises install time).

## 5. Private health insurer (`private-health-insurer`)
**Business.** A private health insurer, with operational and investment earnings.
**Driving variable.** Number of policies.
**What makes it good.** Three layers show the whole business. Premium growth is tied to the regulator's approved increase. Volume is **stock and flow with a marketing funnel**: current + new - churn - closures, with new policies built from an addressable market X awareness X interest X conversion, and the addressable market tied to the policy rule that creates demand (the levy surcharge).
*Note: rebuilt from the original Freeplane file and anonymised. The regulator, the levy surcharge and the risk equalisation scheme are named generically. Premium growth is shown as X (1 + approved increase) because the original added a percentage to a dollar amount; the two tidy-ups are the unit fix and the +/- on net risk equalisation. As with the other examples, the rejected driving variables were added at publication.*
