#!/usr/bin/env python3
"""Write a value driver tree outline (JSON) as a Freeplane .mm file in the house style.

Usage: write_mm.py outline.json out.mm [--formulas]

The map uses Freeplane's automatic layout with level colours (green root, then blues that
lighten with depth). Group fills, key drivers (bold italic), "prop. to." (grey), levers and
questions (accent colour, italic) and highlighted drivers (orange) follow the outline.

--formulas adds a "Value" attribute to every formula node and stub and, on each parent, a
formula built from its formula children's operators and brackets that
references child node IDs, e.g. =ID_2['Value'].num0*ID_3['Value'].num0. Fill in leaf values
in Freeplane and the parents recalculate. Levers, questions and "prop. to." nodes hang off
the tree but are left out of formulas. (Written to Freeplane 1.12 conventions; not tested against every version.)
"""
import argparse
import sys
from pathlib import Path
from xml.sax.saxutils import quoteattr

sys.path.insert(0, str(Path(__file__).resolve().parent))
from vdt_outline import load, node_text, in_formula  # noqa: E402

LEVER_FILL = "#a0f0e8"
PROP_FILL = "#d9d9d9"
HILITE_FILL = "#ffd8a8"
LEVEL_COLOURS = ["#66ff66", "#0099ff", "#66ccff", "#b3e0ff", "#e0f2ff", "#ffffff"]

STYLES = """<map_styles>
<stylenode LOCALIZED_TEXT="styles.root_node" STYLE="oval" UNIFORM_SHAPE="true" VGAP_QUANTITY="24 pt">
<font SIZE="24"/>
<stylenode LOCALIZED_TEXT="styles.predefined" POSITION="bottom_or_right" STYLE="bubble">
<stylenode LOCALIZED_TEXT="default" ID="ID_style_default" COLOR="#000000" STYLE="bubble" NUMBERED="false" TEXT_ALIGN="LEFT" MAX_WIDTH="40 mm" MIN_WIDTH="40 mm" BORDER_WIDTH="1 px" BORDER_COLOR="#808080">
<font NAME="Segoe UI Light" SIZE="10" BOLD="false" ITALIC="false"/>
<edge COLOR="#808080" WIDTH="1" DASH="SOLID"/>
</stylenode>
</stylenode>
<stylenode LOCALIZED_TEXT="styles.AutomaticLayout" POSITION="bottom_or_right" STYLE="bubble">
%s
</stylenode>
</stylenode>
</map_styles>"""


def level_styles():
    rows = ['<stylenode LOCALIZED_TEXT="AutomaticLayout.level.root" COLOR="#000000" BACKGROUND_COLOR="%s" STYLE="bubble"><font SIZE="10"/></stylenode>' % LEVEL_COLOURS[0]]
    for i in range(1, 6):
        rows.append('<stylenode LOCALIZED_TEXT="AutomaticLayout.level,%d" COLOR="#000000" BACKGROUND_COLOR="%s" STYLE="bubble"><font SIZE="10"/></stylenode>' % (i, LEVEL_COLOURS[min(i, 5)]))
    return "\n".join(rows)


def in_maths(n):
    """Formula nodes and stubs (unexpanded segments) carry values; levers, questions and prop. to. don't."""
    return in_formula(n) or n.get("kind") == "stub"


def formula_for(n, ids):
    """Build =ID_a['Value'].num0*ID_b['Value'].num0 from children, honouring [ ] groups."""
    kids = [c for c in n.get("children", []) if in_maths(c)]
    if not kids:
        return None
    out = []
    for i, c in enumerate(kids):
        op = {"X": "*", "/": "/", "+": "+", "-": "-"}.get(c.get("op", ""), "")
        if i and not op:
            return None
        if i:
            out.append(op)
        if c.get("open"):
            out.append("(")
        out.append(f"{ids[id(c)]}['Value'].num0")
        if c.get("close"):
            out.append(")")
    return "=" + "".join(out)


def emit(n, depth, ids, formulas, indent=""):
    attrs = [f'TEXT={quoteattr(node_text(n))}', f'ID="{ids[id(n)]}"']
    if depth == 1:
        attrs.append('POSITION="bottom_or_right"')
    kind = n.get("kind", "metric")
    fill = None
    if kind in ("lever", "question"):
        fill = LEVER_FILL
    elif kind == "prop_to":
        fill = PROP_FILL
    elif n.get("highlight"):
        fill = HILITE_FILL
    elif n.get("fill"):
        fill = n["fill"]
    if fill:
        attrs.append(f'BACKGROUND_COLOR="{fill}"')
    lines = [f"{indent}<node {' '.join(attrs)}>"]
    bold = bool(n.get("key_driver"))
    italic = bold or kind in ("lever", "question", "stub")
    if bold or italic:
        lines.append(f'{indent}<font BOLD="{str(bold).lower()}" ITALIC="{str(italic).lower()}"/>')
    note = " ".join(x for x in (
        n.get("note"),
        (n.get("highlight") or {}).get("why") and "Biggest driver: " + n["highlight"]["why"],
        n.get("source") and f"Source: {n['source']}",
        n.get("status") and f"Status: {n['status']}") if x)
    if note:
        lines.append(f'{indent}<richcontent TYPE="NOTE"><html><head/><body><p>{quoteattr(note)[1:-1]}</p></body></html></richcontent>')
    if formulas and in_maths(n):
        f = formula_for(n, ids) if n.get("children") else None
        val = f if f else (str(n.get("value", "")).replace(",", "") if n.get("value") else "")
        lines.append(f'{indent}<attribute NAME="Value" VALUE={quoteattr(val)}/>')
    for c in n.get("children", []):
        lines += emit(c, depth + 1, ids, formulas, indent + " ")
    lines.append(f"{indent}</node>")
    return lines


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("outline")
    ap.add_argument("out")
    ap.add_argument("--formulas", action="store_true")
    a = ap.parse_args()
    o = load(a.outline)
    ids, counter = {}, [0]

    def assign(n):
        counter[0] += 1
        ids[id(n)] = f"ID_{counter[0]}"
        for c in n.get("children", []):
            assign(c)

    assign(o["root"])
    body = emit(o["root"], 0, ids, a.formulas)
    # root gets the map style hooks right after its opening tag
    hooks = ['<hook NAME="MapStyle">', '<properties show_icon_for_attributes="true" fit_to_viewport="false"/>',
             STYLES % level_styles(), "</hook>", '<hook NAME="accessories/plugins/AutomaticLayout.properties" VALUE="ALL"/>']
    if a.formulas:
        hooks.insert(0, '')
    out = ['<map version="freeplane 1.12.1">', f"<!--Open in Freeplane (free): https://www.freeplane.org-->", body[0]] + hooks + body[1:] + ["</map>"]
    Path(a.out).write_text("\n".join(x for x in out if x != "") + "\n", encoding="utf-8")
    print("wrote", a.out)


if __name__ == "__main__":
    main()
