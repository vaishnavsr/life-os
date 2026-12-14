# Role impact hypothesis

## Why
A candidate should understand quickly how the role contributes to the company's financial performance and strategy, and go into the interview with a hypothesis to test. Without that view they are in a weak position, especially for ambiguous roles such as strategy, transformation and commercial roles. Every role, however far it seems from the finances, ultimately affects a financial outcome.

This is always a **hypothesis**, built from public information and the job ad. It is never presented as fact.

## Who does what
- **value-driver-mapper** (in the separate Strategy Tools plugin) builds the general company tree and its JSON outline. It knows nothing about the job.
- **Career OS** (this method) interprets that tree for the role. It finds where the role sits, builds a focused tree for the hiring manager's area, and tells the story of how the role moves those drivers through to the company's financial outcomes and strategy.

## Settings
`role_impact` (settings without the block behave as the default):
```json
"role_impact": {"enabled": true, "depth": "auto"}
```
- `enabled: false` skips this whole method.
- `depth`: `"auto"` scales with how ambiguous the role is (see step 5). `"full"` or `"brief"` force one depth for every job.

## Finding the value-driver-mapper skill
Use the first that works:
1. The installed skill `strategy-tools:value-driver-mapper`: invoke it.
2. A clone of the life-os repository in the run (scheduled runs often clone GitHub main): follow `plugins/strategy-tools/skills/value-driver-mapper/SKILL.md` and run its scripts from that folder.
3. Neither: write the role impact story **in words only**, from the company research, with no pictures. Add one line to the report: "Role impact written without pictures; install the Strategy Tools plugin (`strategy-tools@life-os`) for driver trees." Say this once per run, not per job.

## Reuse company trees
Building a company tree is the slow part, so reuse one where it still fits:
- **Google storage**: look in `Driver trees/` (`storage.driver_trees_folder_id`) for `<Country>/<Industry>/<Company> - <YYYY-MM>`, a folder holding `outline.json` and the picture. Reuse a tree for the same company made in the last 12 months, after checking for newer results or major news. For a different company in the same industry and country, start from that tree and rebuild it for the new company (the mapper's rule 7). Save every new company tree there.
- **Notion storage**: use `local_folder` `Driver trees/` if it's enabled; otherwise build afresh each time.
- If the Pipeline has several jobs at the same employer in one run, build the company tree once.

## Method
1. **Read the role**: responsibilities, stated KPIs, who it reports to, the team and budget, and the words the ad uses about strategy or problems to solve.
2. **Get the company tree.** Reuse one (above), or have value-driver-mapper build it with scope "company". For a brief role (step 5), a structure-only tree with figures only where they are quick to find is enough.
3. **Find the hiring manager's branch**: which node in the company tree the person the role reports to most likely owns. For example, a Head of Customer Operations owns cost to serve per account; a GM of a network region owns opex and reliability per km of network. Say how sure you are, and why (title, team, ad wording).
4. **Build the focused tree** for that branch: value-driver-mapper with scope "focused", rooted at that node, down to the drivers the role controls or influences, with a `locator` showing the path up to company profit. Mark the role on the tree with the outline's existing fields:
   - the 3–5 drivers the role most directly moves get `highlight` (rank 1 for the strongest), with `why` starting "This role: …" (the mapper's self-check expects 3 to 5; if the role really moves fewer, say why in the summary);
   - what the role would do to move them goes on `lever` nodes under those drivers ("Lever (this role): renegotiate the top 20 supplier contracts");
   - things to find out at interview go on `question` nodes;
   - title it "Role impact (hypothesis): <Role>" and put the employer in `company`. Keep the title under about 60 characters and the `locator` to 3 or 4 short labels: the renderer doesn't wrap the title or the path line, so long ones are cut off at the picture's edge. Look at the picture before saving it;
   - the picture's legend calls highlighted nodes "biggest drivers"; on a role impact tree they are the drivers this role moves, which the "This role:" notes make clear.
   Run the mapper's self-check on the focused outline, then render it.
5. **Pick the role pattern** and scale the depth to how ambiguous the role is (`depth: "auto"`):
   - **Defined "doing" roles** (dentist, surgeon, barber, tradesperson, nurse, driver): **brief**. The levers are throughput and quality per unit. Example: for a dentist in a large practice, profit per chair rises with patients treated per chair-hour and falls with rework (patients returning because the work wasn't right) and reputational damage. One paragraph, no focused picture needed.
   - **Delivery roles** (project or program management): delivering on time, on budget and to the required quality and safety, which enables a strategic objective, which raises revenue, lowers cost or both. Name the objective and the drivers it moves.
   - **Enabling roles with soft metrics** (culture, HR, internal communications, learning): link the soft metrics to hard ones. Examples: higher retention leads to lower replacement and onboarding cost per employee, so lower cost per employee; higher engagement leads to higher output per employee.
   - **Ambiguous roles** (strategy, transformation, commercial, performance, business improvement): **full**. Which strategic objectives and branches the role is likely meant to move, the rough size of those levers (from the tree's figures, labelled as estimates where they are), and what the mandate probably is.
6. **Trace the line of sight**, in one chain: role activities → the drivers they move → the hiring manager's node → company per-unit economics → financial outcome (EBIT, surplus, or cost to deliver the mission for not-for-profits and government), and which strategic objective it serves.
7. **Label it as a hypothesis.** Every output says plainly that it is a hypothesis from public information and the job ad, names the evidence it rests on (annual report, ad wording, regulator data), and gives a confidence level (high, medium or low) with one line on why. Never write "this role will" or "the company needs"; write "I'd expect", "it looks like", "probably".

## Outputs
1. **Role impact picture**, `Role impact tree (hypothesis)` as .png and .pdf (SVG if PNG and PDF can't be made). Full depth only, or when the user asks.
2. **Company driver tree picture**, `Company driver tree` as .png and .pdf, plus its half-page "How <company> makes money" summary from the mapper.
3. **"How this role creates value (hypothesis)"**: a short paragraph in full sentences telling the story from role to financial outcome and strategy, ending with the evidence and confidence line.
4. **Questions to test it at interview**: three to five, each naming the driver it tests. Example: "I'd assume this role is mainly judged on cost to serve per account. Is that how you'd see it, or is retention the bigger focus?"
5. **Story matches**: which of the user's experience stories show they have moved the same or similar drivers before, by story number and title, with one line each on the link. Only stories that are usable (not Retired or Stub; no "Do not use yet" figure relied on).

## Where outputs go
- **Google storage**:
  - pictures in the job's `refs/` folder;
  - the company tree's `outline.json` and picture in `Driver trees/` (see "Reuse company trees");
  - in **Job details**, two sections after the research brief: "How <company> makes money" (the mapper's summary) and "How this role creates value (hypothesis)" (outputs 3, 4 and 5, plus links to the pictures);
  - the picture links also go in **Links**.
- **Notion storage**: the same two sections in the job page's body after the research brief; attach the pictures to ADD. INFO.

## How other parts of Career OS use it
- **Cover letter**: the opening hook states the user's hypothesis about the business's key problem, informed by this work, in plain words and as their view ("It looks to me as if…"), never as a claim of inside knowledge. The "Why me" paragraph leans on the story matches.
- **Interview prep** builds its questions and talking points from it, and updates it after each debrief (see the interview-prep skill).
- **Never put the trees or the word "hypothesis" analysis into the resume.** They are the user's preparation, not application content.

## Checks before saving
- Every output carries the hypothesis label, the evidence and the confidence line.
- Every figure on a tree has a source and a status (the mapper's evidence rules); estimates say how they were made.
- The focused tree has a locator to company profit, and the role's drivers are marked.
- No figure from a story flagged "Do not use yet" appears in the story matches.
