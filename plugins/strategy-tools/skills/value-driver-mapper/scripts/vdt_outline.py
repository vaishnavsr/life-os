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
"""
import json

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
    return problems
