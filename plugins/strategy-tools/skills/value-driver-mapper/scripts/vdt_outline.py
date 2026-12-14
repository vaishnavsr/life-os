"""Shared helpers for value driver tree outlines (JSON).

Outline format (schema "vdt-outline/1"):

{
  "schema": "vdt-outline/1",
  "title": "How <company> makes money",
  "company": "...", "country": "AU", "currency": "AUD",
  "scope": "company" | "focused",
  "variant": "commercial" | "funding",          # funding = not-for-profit / government
  "driving_variable": {"chosen": "...", "why": "...",
                       "rejected": [{"candidate": "...", "reason": "..."}]},
  "locator": ["Company EBIT", "Segment", "Focused root"],   # focused trees only
  "key": {"CTA": "cost to acquire"},                         # abbreviations
  "benchmark": BENCHMARK,                                    # see below
  "root": NODE
}

NODE:
  label      text without operator, brackets or unit
  op         "", "+", "-", "X" or "/"   (first child of a parent has ""; the root has "")
  unit       text for the brackets, e.g. "$", "#", "$ / MWh" ("" if none)
  open/close true if the label starts "[ " / ends " ]" (groups terms in a formula)
  kind       "metric" (default) | "prop_to" | "lever" | "question" | "stub"
             lever / question / prop_to nodes never take part in a formula
  key_driver true for the key volume driver (drawn bold italic)
  highlight  {"rank": 1, "why": "..."}  for the 3 to 5 biggest drivers
  fill       optional hex colour that groups revenue or cost types
  value, source, status ("reported" | "derived" | "estimated"), formula, note
  children   list of NODE

BENCHMARK (see references/benchmarking.md for the method):
  period         "FY2023 to FY2025"
  peers          [{"name": "...", "why": "why it is comparable", "caveat": "size, mix or definition gap"}]
  metrics        list of METRIC (2 to 4: the per-unit result and the biggest drivers)
  sources_tried  list of sources searched, kept even when they found nothing
  not_possible   text: why no benchmark could be done at all (use instead of metrics)
  partial        text: what is missing when only part could be done

METRIC:
  label, unit    e.g. "Restaurant-level profit / restaurant", "US$ k"
  node           label of the tree node it measures (so the reader can find it)
  better         "higher" | "lower"
  definition     the formula every company's figure follows, e.g. "AUV X restaurant-level margin"
  comparability  any difference in definition, period or currency between companies
  company        list of FIGURE, one per year (3 to 5 years)
  peers          {"Peer name": [FIGURE, ...]}  (at least the latest year)

FIGURE: {"year": "2025", "value": 788, "source": "...", "status": "reported" | "derived" | "estimated",
         "formula": "for derived figures", "note": "optional"}
"""
import json
from statistics import median

SCHEMA = "vdt-outline/1"
OPS = ("+", "-", "X", "/")
KINDS = ("metric", "prop_to", "lever", "question", "stub")


def load(path):
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    if d.get("schema") != SCHEMA:
        raise SystemExit(f"{path}: expected schema {SCHEMA!r}")
    return d


def node_text(n):
    """Display text of a node: operator, bracket, label, unit, bracket."""
    s = ""
    if n.get("op"):
        s += n["op"] + " "
    if n.get("open"):
        s += "[ "
    s += n.get("label", "")
    if n.get("unit"):
        s += f" ({n['unit']})"
    if n.get("close"):
        s += " ]"
    return s


def value_text(n):
    if not n.get("value"):
        return ""
    # The picture shows the value and its status; the source stays in the JSON and the .mm note.
    tag = n.get("status") or ""
    return f"= {n['value']}" + (f" ({tag})" if tag else "")


def walk(n, depth=0):
    yield n, depth
    for c in n.get("children", []):
        yield from walk(c, depth + 1)


def in_formula(n):
    return n.get("kind", "metric") == "metric"


def _per_unit_split(n):
    """True if n = number of units X result per unit (in either order)."""
    kids = [c for c in n.get("children", []) if in_formula(c)]
    if len(kids) != 2 or kids[1].get("op") != "X":
        return False
    per = [k for k in kids if "/" in k.get("label", "") or " per " in f" {k.get('label', '').lower()} "]
    return len(per) == 1


def _split_reached(n, depth=0):
    """The root, or every segment under it (up to two levels of + or - sums), splits into units X per unit."""
    if _per_unit_split(n):
        return True
    segs = [c for c in n.get("children", []) if in_formula(c)]
    return depth < 2 and bool(segs) and all(_split_reached(c, depth + 1) for c in segs)


def check(outline):
    """Mechanical part of the self-check. Returns a list of problems (empty if clean)."""
    problems = []
    dv = outline.get("driving_variable") or {}
    if not dv.get("chosen"):
        problems.append("no driving variable recorded")
    elif not dv.get("rejected"):
        problems.append("driving variable was not tested against alternatives (no 'rejected' list)")
    root = outline["root"]
    if outline.get("scope") == "focused" and not outline.get("locator"):
        problems.append("focused tree has no locator up to company profit")
    if outline.get("scope", "company") == "company" and not _split_reached(root):
        problems.append("the root (or each segment) should split first into number of units X EBIT (or result) "
                        "per unit, then break the per-unit result into its drivers (rule 2)")
    for n, depth in walk(root):
        kind = n.get("kind", "metric")
        if kind not in KINDS:
            problems.append(f"{n.get('label')!r}: unknown kind {kind!r}")
        kids = [c for c in n.get("children", []) if in_formula(c)]
        for i, c in enumerate(kids):
            op = c.get("op", "")
            if i == 0 and op and not c.get("open") and depth >= 0 and op in ("X", "/"):
                problems.append(f"{c.get('label')!r}: first child should not start with {op!r}")
            if i > 0 and op not in OPS:
                problems.append(f"{c.get('label')!r}: missing operator (child {i + 1} of {n.get('label')!r})")
        if kind == "metric" and n is not root and not n.get("unit") and n.get("children"):
            pass  # parents may omit a unit when it is obvious from the children
        if kind == "metric" and not n.get("children") and not n.get("unit") and not n.get("label", "").endswith("?"):
            problems.append(f"{n.get('label')!r}: leaf has no unit")
        if n.get("value") and not (n.get("source") and n.get("status")):
            problems.append(f"{n.get('label')!r}: value without source and status")
        if kind in ("lever", "question") and n.get("children"):
            problems.append(f"{n.get('label')!r}: levers and questions must be leaves")
        # brackets must balance within each sibling set
        depth_b = 0
        for c in kids:
            depth_b += bool(c.get("open"))
            depth_b -= bool(c.get("close"))
            if depth_b < 0:
                problems.append(f"{n.get('label')!r}: closing bracket without an opening one")
                depth_b = 0
        if depth_b:
            problems.append(f"{n.get('label')!r}: bracket opened but not closed")
    hl = [n for n, _ in walk(root) if n.get("highlight")]
    if hl and not 3 <= len(hl) <= 5:
        problems.append(f"{len(hl)} highlighted drivers; aim for 3 to 5")
    problems += benchmark_problems(outline)
    return problems


# ---------------------------------------------------------------- benchmarking

TOL = 0.01   # changes within 1% count as flat or level


def _series(figs):
    out = []
    for f in figs or []:
        try:
            out.append((str(f["year"]), float(f["value"])))
        except (KeyError, TypeError, ValueError):
            continue
    return sorted(out)


def _direction(latest, base, better):
    """+1 if latest is better than base by more than TOL, -1 if worse, 0 if within TOL."""
    if base == 0:
        return 0
    rel = (latest - base) / abs(base)
    if better == "lower":
        rel = -rel
    return 1 if rel > TOL else -1 if rel < -TOL else 0


def history_trend(figs, better):
    """Latest year against the average of the earlier years in the window."""
    s = _series(figs)
    if len(s) < 2:
        return None
    base = sum(v for _, v in s[:-1]) / (len(s) - 1)
    latest = s[-1][1]
    return {"dir": _direction(latest, base, better), "latest_year": s[-1][0], "latest": latest,
            "base": base, "change": (latest - base) / abs(base) if base else 0.0, "years": [y for y, _ in s]}


QUADRANT = {
    (1, 1): "Leading and improving: protect the lead.",
    (1, -1): "Ahead of the pack but slipping: check whether peers are slipping too (sector disruption) or the lead is eroding.",
    (-1, 1): "Turnaround in progress: behind peers but improving on its own history.",
    (-1, -1): "Under pressure on both counts: behind peers and worse than its own history.",
}


def assess_metric(m):
    """Compare one metric with the company's history and with peers. Returns a dict for reports.

    Works with whatever exists: with one company year there is no history trend but peers can
    still be compared; with one peer there is a comparison but no median-based quadrant."""
    better = m.get("better", "higher")
    s = _series(m.get("company"))
    hist = history_trend(m.get("company"), better)
    res = {"label": m.get("label", ""), "unit": m.get("unit", ""), "better": better, "history": hist,
           "latest_year": None, "latest": None, "peer_year": None, "peer_median": None, "peer_n": 0,
           "peers_used": [], "position": None, "gap": None, "quadrant": None, "peer_trends": {}}
    if not s:
        return res
    year, latest = s[-1]
    res.update(latest_year=year, latest=latest)
    vals = {}
    for name, figs in (m.get("peers") or {}).items():
        ps = dict(_series(figs))
        if year in ps:
            vals[name] = ps[year]
        t = history_trend(figs, better)
        if t:
            res["peer_trends"][name] = t["dir"]
    if vals:
        med = median(vals.values())
        res.update(peer_year=year, peer_median=med, peer_n=len(vals), peers_used=sorted(vals),
                   position=_direction(latest, med, better),
                   gap=(latest - med) / abs(med) if med else 0.0)
    p, h = res["position"], (hist["dir"] if hist else None)
    if res["peer_n"] >= 2 and h is not None:
        if p and h:
            res["quadrant"] = QUADRANT[(p, h)]
        elif p == 0 and h:
            res["quadrant"] = "Level with peers, " + ("improving on its history." if h > 0 else "worse than its history.")
        elif h == 0 and p:
            res["quadrant"] = ("Ahead of" if p > 0 else "Behind") + " peers, flat against its history."
        else:
            res["quadrant"] = "Level with peers and flat against its history."
    elif p is not None:
        who = f"{res['peers_used'][0]} (the only peer with a figure)" if res["peer_n"] == 1 else "the peer median"
        side = {1: "Ahead of", 0: "Level with", -1: "Behind"}[p]
        hist_txt = ("; " + {1: "improving on", 0: "flat against", -1: "worse than"}[h] + " its history") if h is not None else "; no history to compare"
        res["quadrant"] = f"{side} {who}{hist_txt}. No quadrant: too little data."
    return res


def benchmark_problems(outline):
    """Mechanical checks on the benchmark block."""
    b = outline.get("benchmark")
    if not b:
        return ["no benchmark recorded: add benchmark.metrics, or benchmark.not_possible with the sources tried "
                "(see references/benchmarking.md)"]
    problems = []
    if b.get("not_possible"):
        if not b.get("sources_tried") and "worked example" not in b["not_possible"].lower():
            problems.append("benchmark.not_possible given without sources_tried: list what was searched")
        return problems
    metrics = b.get("metrics") or []
    if not metrics:
        return ["benchmark has no metrics and no not_possible reason"]
    if not b.get("peers"):
        problems.append("benchmark has no peers list (name and why each is comparable)")
    for m in metrics:
        lab = m.get("label", "?")
        if m.get("better") not in ("higher", "lower"):
            problems.append(f"benchmark metric {lab!r}: set better to 'higher' or 'lower'")
        if not m.get("definition"):
            problems.append(f"benchmark metric {lab!r}: no definition (the formula every company follows)")
        figs = list(m.get("company") or [])
        for pf in (m.get("peers") or {}).values():
            figs += list(pf or [])
        for f in figs:
            if not (f.get("source") and f.get("status")):
                problems.append(f"benchmark metric {lab!r} {f.get('year')}: figure without source and status")
            if f.get("status") == "derived" and not f.get("formula"):
                problems.append(f"benchmark metric {lab!r} {f.get('year')}: derived figure without its formula")
        if len(_series(m.get("company"))) < 3 and not b.get("partial"):
            problems.append(f"benchmark metric {lab!r}: fewer than 3 years of company history (say why in benchmark.partial)")
        r = assess_metric(m)
        if r["peer_n"] < 2 and not b.get("partial"):
            problems.append(f"benchmark metric {lab!r}: fewer than 2 peers with a figure for the latest year "
                            "(find more, or say why in benchmark.partial)")
    return problems
