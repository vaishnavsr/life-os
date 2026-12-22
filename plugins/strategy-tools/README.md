# Strategy Tools

Part of [Life OS](../../README.md). Strategy Tools doesn't need Notion or Gmail; install it on its own.

## Value Driver Mapper
Ask how a business makes money and get a clear picture.

> "How does Origin Energy make money?"
> "Map the value drivers for a UK electricity network."
> "Driver tree for the cost to serve at a dental group."

You get:
0. **Strategy in a nutshell**, the first page: what problem the company solves, for whom, when and where; why its customers think its offering is better; and how it keeps delivering that efficiently over time.
1. **A visual schematic** of the company's value driver tree, drawn in a consistent house style: root (profit) on the left, each segment as profit per unit X number of units, the biggest drivers highlighted, improvement levers and open questions in a separate colour. Every box reads "plain name (unit)" with a rounded value, money is always in $, and any term a newcomer wouldn't know is defined at the bottom.
2. **A half-page summary**, "how the company makes money": the driving variable and why it was chosen, the biggest drivers, how it compares with its own history and with peers, and what is happening now.
3. **A structured outline** (JSON) other tools can build on, and optionally an editable Freeplane map.

It is built for people getting up to speed on an unfamiliar business, with no background in its industry, such as a candidate preparing for an interview outside their own field. It works for any industry and country, uses the company's own terms and the metrics its local regulators publish, and never invents numbers: every figure has a source, a year and a status (reported, derived or estimated).

Every tree is built from first principles and a set of rules (`references/vdt-rules.md`), not copied from the web. Five anonymised worked examples show what a good tree looks like.

## Business Concept Map
> "Concept map Uber."
> "What forces drive demand for a toll road operator?"

One page on a whiteboard that answers: what makes this business grow or shrink, and why? It shows the business model, the market chart where price and volume settle, and an influence diagram of the forces on each side, with every arrow marked + or −. It covers the outside forces behind the numbers in a driver tree.

## One-Page Venture Plan
> "Help me plan my new venture on one page."
> "Let's do the quarterly review of my venture plan."

Claude interviews you, challenges weak answers, then builds one landscape page: the vision, a strategy grid (objectives, roadblocks, KPIs, 1 and 3 year targets, issues, what to do now) and a quarterly action plan. It reviews the plan with you each quarter.

## Setup
### Install
```
/plugin marketplace add vaishnavsr/life-os
/plugin install strategy-tools@life-os
```

### Requirements
For the Value Driver Mapper:
- Web access for research (annual reports, regulator data).
- Python 3. The SVG picture is always made.
- For PNG and PDF pictures: Chrome or Chromium (or, failing those, rsvg-convert or ImageMagick) on the machine that runs the scripts.
- To put the strategy in a nutshell page first in one PDF: pypdf, pdfunite or qpdf; without them you get two separate PDFs.

### Career OS
Career OS (0.8.1 and later) uses the strategy in a nutshell and the tree to work out how a role links to a company's economics (a "role impact hypothesis"), draws a focused "role impact" tree for each job, and falls back to words only when this plugin isn't installed. Company trees are saved by country and industry, so the next job at a similar company starts from them.
