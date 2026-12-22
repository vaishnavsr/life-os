---
name: mortgage-rate-monitor
description: "Monthly review of the user's Australian home loans. Reads lender emails in Gmail, compares rates with verified market rates (Open Banking data plus lender sites), estimates savings net of switching costs, saves a negotiation email to Gmail Drafts (never sends) and reports. Use for mortgage rate checks, refinancing or rate-negotiation requests, or when the user says \"run the mortgage rate monitor\"."
---

# Mortgage Rate Monitor

Monthly check of the user's Australian home loans against the market. Reads lender correspondence in Gmail, pulls current advertised rates from Open Banking (CDR) public data, verifies the strongest comparables on lender websites, works out indicative savings net of switching costs, and — only when it is worthwhile and not a duplicate — saves a negotiation email to the user's **Gmail Drafts**. Ends with a short report.

## Hard rules (never break these)

1. **Never send email.** Use `create_draft` / `update_draft` only. Never call `send_message`, `reply`, `forward`, or any tool that transmits mail. Never contact a lender by any other channel.
2. **Never make or imply a financial commitment** in a draft (no "I will refinance", no accepting offers, no signing). Drafts *ask*; the user decides.
3. **Never delete, label, archive or alter** existing emails. The only drafts you may update or delete are ones this skill created (body ends with the `[MRM]` marker in rule 5) and only to replace a stale version of the same request.
4. **Never invent figures.** Every competitor rate in a draft must come from a lender-published source checked this run — the lender's website, the lender's own Open Banking (CDR) product feed, or a lender's email to the user — quoted "as at <date>". Prefer website confirmation (it shows conditions and change notices); if only the CDR feed is available, say so in the report. Comparison-site figures and anything unconfirmed are labelled *unverified* in the report and kept out of the draft.
5. Every draft this skill creates gets an internal marker so future runs can find it: put `[MRM]` at the very end of the plain-text body on its own line (the user can delete it before sending; it is harmless if left). Do not put it in the subject.
6. Do not write loan balances, account numbers, addresses or email contents to any file that leaves the session (no GitHub, no public pages). The report goes to the user only.
7. Do not ask for, or try to guess, passwords for protected PDFs (many lenders lock letters of offer with the borrower's date of birth). Use the email bodies instead and note the gap.

## The user's refinancing rules (these override any older decision rule)

The objective is the lowest competitive rate **without financial lock-in**: discharge fees, government charges and refinancing costs must never make it uneconomic to leave an uncompetitive lender. Never optimise on the advertised rate alone.

A refinance is acceptable only if **all** of these hold:

1. **Lower rate.** The new rate is lower than the existing lender's rate for an equivalent product: same purpose (owner-occupied/investment), repayment type (P&I/IO), rate type (variable/fixed), with offset/redraw and ongoing fees taken into account. More cashback never justifies a higher rate.
2. **Cashback covers 100% of switching costs.** Count: old lender's discharge, legal and settlement fees; government discharge and new-mortgage registration; any other levies or lodgement charges; new lender's application, valuation, establishment, legal and settlement fees; broker fees; cashback clawback owed to the old lender; anything else unavoidable. Don't double-count government fees quoted by more than one party. Count a fee waiver or incentive only when its dollar value is confirmed.
3. **At least `min_net_cash_per_property` ($250) left per refinanced property**: `net refinancing incentive = confirmed cashback + confirmed monetary incentives − total switching costs ≥ min_net_cash_per_property × properties`.
4. **Interest savings never recover switching costs.** No break-even arguments (6, 12 or 24 months). Interest savings are reported separately as an extra benefit. If cashback doesn't cover all costs plus `min_net_cash_per_property`, reject even when interest savings are large.
5. **Preserve the ability to refinance again.** Before recommending a lender, assess what it would cost to leave it later (discharge, settlement, legal, lodgement, per-title or production fees, clawback, minimum holding periods, fee-variation clauses, fixed-rate break costs). Flag unusually high exit costs even when rules 1–4 pass. Future exit costs are a lender-selection risk, not a cost payable today; don't add them to rule 2.

**Properties are separate decisions.** Assess each property on its own. A combined (portfolio) incentive is assessed as a package separately: it must pass rule 1 on **every** loan and rule 3 in total (`min_net_cash_per_property` × number of properties). Never invent a per-loan split of a combined cashback, and never assume a combined cashback is payable if only one loan proceeds.

**Negotiate before refinancing.** When the current lender is uncompetitive: find better comparable rates, check eligibility, check whether any alternative meets the rules, establish a credible rate to ask for, and draft a retention request. Reassess refinancing only if the lender refuses. A competing offer that fails the cashback rules can still be used as market evidence, but distinguish a competitive advertised rate from a viable alternative the user would accept. Never claim the user will refinance unless doing so meets these rules.

**Independence and accuracy.** Act in the user's interest, not lenders', brokers' or comparison sites'. Advertised cashback is not confirmed eligibility; a lender's written confirmation is. Don't present estimated or out-of-date rates as current. Record assumptions, and separate lender-confirmed terms from advertised terms. For investment loans, flag that cashback and refinancing costs may have tax implications and suggest checking with an accountant; never state a tax treatment. You are not a licensed financial adviser; say so when giving a recommendation.

## Private context

The invoking prompt (for example a scheduled task) may supply private hints: properties, approximate balances, lender names, relationship-manager emails, thresholds. Treat these as **starting hints only**; Gmail is the source of truth and wins when it is newer. If no hints are given, discover everything from Gmail. `references/private-context.example.yaml` shows the shape; never save a filled-in copy in this plugin.

Default thresholds (override from the prompt if given):

| Setting | Default |
|---|---|
| `negotiate_gap_pct` — rate gap vs a credible comparable that justifies asking | 0.15 % p.a. |
| `negotiate_min_saving` — or annual saving at least | $500 |
| `min_net_cash_per_property` — confirmed cashback minus all switching costs, per refinanced property (refinance rule 3) | $250 |
| `exit_cost_sheet` — Google Sheet used as the Exit Cost Monitor | `Mortgage Exit Cost Monitor` (found by Drive title search) |
| `cooldown_days` — no new request to the same lender after a negotiation email | 60 days |
| `followup_business_days` — polite follow-up if the lender hasn't replied | 7 business days |
| `assumed_lvr` — when the real LVR is unknown | 0.80 (conservative) |

## Workflow

Create a task list with these steps when tasks are available. The person is usually not watching (monthly scheduled run): do not ask questions; take the most reasonable reading, say so in the report, and carry on.

### Step 1 — Establish each loan's current position (Gmail)

Search broadly, then read the relevant threads in full with `get_thread` (search previews show only the oldest messages). Useful queries (adjust to the lenders found):

- `(mortgage OR "home loan" OR refinance OR "interest rate" OR "rate change" OR discharge OR settlement) newer_than:12m`
- `from:(<lender domains>) newer_than:12m` and `to:(<lender domains>) in:sent newer_than:12m`
- `subject:("interest rate" OR "rate change" OR "statement")`

For each loan record (PocketSmith in Step 1b can supply the exact balance, LVR and actual rate): security property (suburb only), purpose (owner-occupied / investment), repayment type (P&I / interest-only, and IO expiry if stated), lender, product, current rate and its effective date, approximate balance, LVR if known, offset/package, fees, relationship-manager contact, and the evidence (sender, date, Gmail link).

Status rules:
- **Settled** only when there is evidence the loan funded: settlement confirmation, a first statement/welcome with account number, or a discharge completed by the old lender. Signed documents and a booked settlement date are *pending*, not settled.
- Until settlement, the old lender is still the current lender; show the new arrangement as *proposed (settlement <date>)*.
- **Rate precedence:** latest lender-confirmed figure (rate-change notice, statement, lender email) > letter of offer > the user's own description. Apply announced rate changes from their effective date (e.g. a "+0.25 % from 13 Nov" notice).
- If the current rate cannot be pinned down, say so and analyse with the best available figure, labelled *estimated*.

### Step 1b — Balances, LVR and actual rate from PocketSmith (if connected)

If a PocketSmith connector is available, use it **read-only** (list/get tools only — never create, update or delete anything in PocketSmith). Skip this step silently if it isn't connected.

1. `get_current_user` → `list_transaction_accounts`. Loan accounts have type `loans` or `mortgage`; match them to the Step 1 loans by institution and name. Take `current_balance` (negative = owed) and `current_balance_date` as the balance.
2. **LVR:** if there are `property` accounts the user has valued, match each to its loan (by name/suburb) and compute `LVR = balance / property value`. Label it "based on your PocketSmith valuation". Use it instead of `assumed_lvr` when running the fetcher.
3. **Implied rate:** pull the loan account's transactions for the last ~4 months (`list_transactions` with `transaction_account_id`, `start_date` and `end_date`). For each interest debit (payee like "Interest"), work out the balance for each day since the previous interest debit from the `closing_balance` values and repayment dates, then `rate = interest / average_daily_balance × 365 / days × 100`. Do this in Python.
   - Consistent months (within ~0.02 %) give the rate you can rely on. A month that's higher than the ones before it usually spans a rate change partway through. Estimate the effective date from how many days were at the new rate, and add any change announced since.
   - Fees and fee reversals (e.g. "LOAN A/C FEE" ±$8) aren't interest; ignore them. Offset accounts reduce the interest. If there's a linked offset with a balance, note that the implied rate is understated.
   - If the implied rate differs from the emailed rate by more than 0.05 %, flag it in the report as something to check.
4. New loans need one full interest cycle before an implied rate is meaningful. Until then, use the emailed rate.

### Step 2 — Negotiation history

For each current or proposed lender:
- Find the user's sent emails asking for a better rate, cashback or retention offer, and every lender reply. Note dates, what was asked, what was offered/declined.
- `list_drafts` (view `DRAFT_VIEW_FULL`) for drafts to that lender, especially ones ending `[MRM]`.
- Decide the **negotiation state**: `none` · `awaiting reply (sent <date>)` · `offer received (<rate>)` · `declined` · `cooling off until <date>`.

Duplicate guard — do **not** create a new request draft when any of these hold:
- an `[MRM]` draft (or any user draft) to that lender about rates already exists and is still accurate → leave it, mention it in the report; if its figures are now stale, `update_draft` it instead of creating another;
- the user emailed that lender about rates within `cooldown_days` and the lender has replied, unless the market has moved ≥ 0.25 % since, or the lender has since raised the rate;
- the user emailed within the last `followup_business_days` and there's no reply yet (too early for a follow-up).
If the user emailed and there has been no reply for ≥ `followup_business_days` — or a hard deadline (e.g. settlement) is 5 business days away or less — a short *follow-up* reply draft in that thread is allowed. Tell the user in the report when to send it (e.g. "send Monday if no reply by then").

### Step 3 — Market rates (structured data first, then verify)

**3a. Pull Open Banking data.** Run the bundled `scripts/fetch_cdr_rates.py` (in this skill's folder; use its full path) once per distinct loan profile, in parallel, writing the output to the working directory:

```bash
python3 <skill folder>/scripts/fetch_cdr_rates.py --purpose OWNER_OCCUPIED --repayment PRINCIPAL_AND_INTEREST --lvr 0.80 --loan 500000 --out oo_pi.json &
python3 <skill folder>/scripts/fetch_cdr_rates.py --purpose INVESTMENT --repayment INTEREST_ONLY --lvr 0.80 --loan 400000 --out inv_io.json &
wait
```

It queries the public CDR register (all banking data holders) and each lender's public product endpoint; no login, no personal data. Takes ~3 minutes. Output keys: `lowest_unrestricted`, `lowest_any`, `big4_lowest_unrestricted`, each row with `rate_pct`, `comparison_pct`, LVR band, `restricted_hint`, `unspecified_terms`, `lastUpdated`, `source`, plus:
- `intro_rate`, `intro_months`, `revert_rate_pct`, `effective_2yr_pct` and `ranking_rate_pct`. Rows are ranked on `ranking_rate_pct`, which for an introductory or honeymoon rate is the 2-year effective rate including the revert rate, so teaser rates don't top the list. Intro rates with an unknown revert rate are left out of `lowest_unrestricted`.
- `cashback`: a list of offers, each with `amount`, `first_home_buyer_only`, `mentions_refinance`, `info` and `uri`.
- `annual_fees` (ongoing fees per year; may include an optional package fee) and `upfront_fees` (establishment and application fees).

If the shell cannot reach the internet, skip to 3b and use WebSearch/WebFetch only (say so in the report).

**3b. Check rate-cycle timing.** WebSearch the latest RBA decision and the effective dates lenders announced. If the cash rate changed recently, a lender's CDR `lastUpdated` (or the website's "rates effective" date) before its announced effective date means the figure is **pre-change**. Compare like with like: either adjust that comparable by the announced change (label it *adjusted*) or compare against the user's pre-change rate. Never compare a post-hike rate with pre-hike competitors without saying so.

**3c. Choose genuine comparables.** Same purpose, same repayment type, same or better-fitting LVR band, the user's loan size, variable rate (unless the user is fixed). Exclude: first-home-buyer, green/sustainable, construction, professional/staff/defence/essential-worker and other eligibility-restricted products; products with `unspecified_terms` unless the website confirms the terms. Prefer lenders the user could realistically use; note membership requirements for mutuals.

- **Revert rates:** compare an introductory or honeymoon rate on its `effective_2yr_pct` (or its `revert_rate_pct` if the intro period is unknown), never on the headline rate. In the report, show it as "X% for N months, then Y%". In a draft, either leave it out or quote it the same way. Confirm the revert rate on the lender's site, because some lenders publish only the intro rate in their Open Banking data.
- **Cashback:** count a cashback offer only if it isn't first-home-buyer only, it applies to refinances, and the loan size qualifies (check `info` and the lender's page). Note minimum loan sizes, clawback periods and expiry dates. Open Banking data under-reports cashback, so for the 3–4 finalists also check the lender's site for current refinance offers.
- **Fees:** treat ongoing fees as extra rate: `fee_drag_pct = annual_fees / balance × 100`. Compare on `rate + fee_drag_pct`, noting when a fee is an optional package.

**3d. Verify on the lender's website.** For the 3–4 best comparables per loan **plus** the lowest major-bank (ANZ, CBA, NAB, Westpac) rate, `WebFetch` the product page and confirm rate, comparison rate, LVR band, purpose/repayment, fees, refinance-only or other conditions, and any rate-change notice. Record URL and date. If a site cannot be fetched, try the lender's rates page or a recent reputable comparison site (Canstar, RateCity, Finder, Savings.com.au); mark anything still unconfirmed *unverified* and keep it out of drafts.

Browser automation (Claude in Chrome) needs the user's computer to be on; scheduled runs are in the cloud, so do not rely on it. Use it only in an interactive session when a needed page cannot be read any other way.

### Step 3e — Exit Cost Monitor (Google Sheet)

Find the sheet named in `exit_cost_sheet` with Google Drive search (`title contains 'Mortgage Exit Cost Monitor'`); create it if it's missing, with tabs **Exit costs**, **Government fees** and **Change log**. The **Exit costs** columns are: Lender | Mortgage product | Relationship (current / proposed / market comparison) | Discharge fee | Settlement fee | Legal fees | Lodgement fees (lender's, excluding government) | Total lender exit cost (formula summing the four) | Government charges (formula referencing the Government fees tab) | Cashback clawback | Fee variation clause | Last checked | Official source | Confidence (Confirmed / Published / Estimated / Unknown) | Notes. Government fees hold the state's current registration and discharge fees with their source.

Each run:
1. Read the sheet first.
2. Re-check the current and proposed lenders' exit fees: lender emails, the lender's Open Banking feed (fees with type EXIT or EVENT, e.g. discharge, settlement, production), and published fee schedules. Then check the major banks and any lender you are about to recommend. Each financial year, re-check the government fees (Land Services Victoria publishes them from 1 July).
3. Update cells in place, keeping formulas. For every changed value, add a **Change log** row: date, lender, field, old value, new value, and whether it is an **actual fee change** or a **correction of earlier information**, with the source.
4. Never invent a fee. Write "Unknown" and note that a formal quote or current schedule is needed.
5. **Alert** in the report (top of the report, marked as an alert) when: the user's lender raises a discharge or exit fee, a lender adds a new exit charge, an updated schedule changes refinancing costs, a lender changes cashback or minimum-holding conditions, or a previously competitive lender becomes more expensive to leave. Legislation restricts some exit fees, but it doesn't stop banks changing discharge fees, so never assume they can't.

**Future exit risk** for a lender is: **Low** if total lender exit cost ≤ $400 and published; **Moderate** if $401–$700, or charged per title/document so multiple titles push it up; **High** if above $700, or there's a clawback or minimum holding period longer than 12 months; **Unknown** if the fees aren't published or confirmed. Give the evidence.

### Step 4 — Evaluate each opportunity against the rules

Run the numbers in code (Python), not mentally. For each property, and separately for any combined package, work through steps A–F:

- **A. Rates.** Is the replacement rate lower than the existing rate, like-for-like (per 3b and 3c, including fee drag `annual_fees / balance × 100`)? If not: **REJECT: new interest rate is not lower.**
- **B. Switching costs.** List every cost in rule 2 with its amount and status (Confirmed / Published / Estimated / Unknown). Use the Exit Cost Monitor and the lender emails. Don't double-count government fees.
- **C. Incentive.** The cashback or other monetary incentive actually available: minimum loan size, owner-occupied vs investment, interest-only eligibility, multi-property conditions, minimum holding period, settlement deadline, clawback, per loan vs per application vs per customer, and whether fees are genuinely waived or just added to the loan. A conditional or unverified offer is not guaranteed.
- **D. Net cash benefit** = confirmed incentive − complete switching costs. Below `min_net_cash_per_property` per property: **REJECT: insufficient net refinancing incentive.** If fees or eligibility are unresolved: **PENDING VERIFICATION: commercial terms require confirmation.** Also show the cashback needed to pass (`costs + min_net_cash_per_property × properties`).
- **E. Future exit risk** of the proposed lender (Step 3e). High or Unknown must be stated explicitly.
- **F. Interest savings, separately**, only for opportunities that pass A–D: annual and monthly saving, the differential in basis points, ongoing-fee differences and repayment-structure differences. For IO loans use `balance × differential`. For P&I loans, account for the falling balance and separate interest saving from principal.

**Decision status per property** (use these exact labels):
- **STAY:** the current lender is competitive, or no alternative meets the rules.
- **NEGOTIATE:** a credible lower rate exists (gap ≥ `negotiate_gap_pct` or saving ≥ `negotiate_min_saving` against a verified comparable); ask the current lender for a retention discount.
- **REFINANCE CANDIDATE:** all mandatory tests pass with sufficiently verified figures.
- **PENDING VERIFICATION:** a potentially suitable offer exists, but key fees, cashback eligibility or loan conditions are unconfirmed.
- **REJECT:** one or more mandatory rules fail.

Never present a refinance as approved or worthwhile while material costs are unknown. If an offer fails the rules, recommend staying and negotiating rather than refinancing.

**Calculation details** (use with steps B–F above):

- `gap = (current_rate + current fee drag) − (comparable rate + its fee drag)`, like-for-like per 3b. For an intro rate, use its 2-year effective rate as the comparable rate.
- `annual_saving ≈ balance × gap` (first-year interest saving; for P&I this slightly overstates later years — say "indicative").
- Also compute the gap to the best **major-bank** verified rate and to any written retention/competing offer the user already holds.
- **Switching cost estimate:** old-lender discharge fee + settlement/legal fee (use the actual figures from lender emails when available) + new-lender establishment/application fee (`upfront_fees`, confirmed on the lender's site) + government mortgage registration/discharge fees (≈ $130–$140 each in VIC, check if material) + any cashback clawback or break costs on fixed loans. Subtract any **eligible** cashback (per 3c) from the new lender, and say whether each cashback was counted and why.

### Step 5 — Draft the negotiation email (only if Step 4 says negotiate and the duplicate guard allows)

- Address it to the relationship manager or retention contact found in Gmail; if none, the lender's general contact found in Gmail, and say so in the report.
- If there's an existing thread with that person, create the draft as a reply (`replyToMessageId` = the latest message in that thread) so it threads correctly; otherwise a new draft with a clear subject, e.g. `Home loan rate review – <suburb> loan`.
- Plain text, under ~180 words, courteous and specific: loan(s) by suburb and approximate balance, current rate, 2–3 verified competing rates (lender, product, rate, "advertised as at <date>"), any written retention offer, a clear ask (a specific rate, or "match or beat X"), a response-by date when there's a real deadline. No threats, no commitments, no account numbers. Sign off with the user's first name. End with `[MRM]` on its own line.
- After `create_draft`, call `get_draft` with the returned id to confirm it exists and the body is right. Include the draft's Gmail link in the report.
- At most one draft per lender per run.
- **Time-critical decisions.** If a refinance already in progress (documents signed, settlement booked) now fails the rules, you may also draft the matching notices for the user to review. For example: to the incoming lender, saying the user can't proceed on current terms and asking for the missing confirmations; to the current lender, cancelling a discharge request and asking for the retention rate in writing. Word them as the user's decision only where the rules make it clear, never send them, and put them at the top of the report with the deadline.

### Step 6 — Report

Send it with `SendUserMessage` (it is also the final reply). Australian spelling, AUD, full sentences, concise and decision-oriented:

1. **Alerts** (only if any): exit-fee changes, a qualifying refinance, cashback about to expire on a qualifying offer, a rate that has become materially uncompetitive, deadlines.
2. **Mortgage Rate Monitor** table, one column per property:

| Metric | <Property 1> | <Property 2> |
|---|---|---|
| Existing lender | | |
| Current rate | | |
| Best eligible market rate | | |
| Rate differential | | |
| Potential annual interest saving | | |
| Best available confirmed cashback | | |
| Estimated total switching costs | | |
| Net refinancing cash benefit | | |
| Future exit risk of new lender | | |
| Decision | | |

   Add a combined-package line when a portfolio incentive is in play.
3. **For each REFINANCE CANDIDATE:** existing lender and rate; proposed lender and rate; rate improvement; total switching costs; confirmed cashback; **net cash benefit excluding interest savings**; separate annual interest saving; future discharge costs and contractual risks; recommended next action.
4. **Exit costs:** current lenders' discharge costs and any changes since last run (link the Exit Cost Monitor sheet).
5. **Negotiation status:** last request, reply/offer, drafts waiting (with links).
6. **Recommended next actions:** at most three, each concrete.
7. **Uncertain or unverified:** anything estimated, assumed (e.g. LVR) or unconfirmed, and any tax points to check with an accountant.
8. **Sources:** lender pages, Open Banking feeds and emails used, with dates.

Never claim a check happened unless it actually ran in this session. If nothing material changed and no action is needed, three lines are enough.
