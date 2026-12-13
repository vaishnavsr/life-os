#!/usr/bin/env python3
"""Render a value driver tree outline (JSON) as a picture in the house style.

Usage:
  render_tree.py outline.json out_basename [--formats svg,png,pdf] [--max-depth N] [--scale 2]

Always writes out_basename.svg. PNG and PDF are made from the SVG with the first converter
found: headless Chrome or Chromium, rsvg-convert, then ImageMagick. If none is installed
the SVG is still written and the script says so.

House style (see references/house-style.md): root on the left, branches to the right;
operator at the start of each label, unit at the end, [ ] grouping; colour by layer;
key volume driver in bold italics; the 3 to 5 biggest drivers outlined in orange with a
number; "prop. to." boxes grey; levers and questions in an accent colour on dashed links;
a key for abbreviations; a locator for focused trees.
"""
import argparse
import html
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from vdt_outline import load, node_text, value_text  # noqa: E402

FONT = "'DejaVu Sans', Verdana, Arial, sans-serif"
FS = 12            # node font size
LH = 15            # line height
BOX_W = 214        # box width
PAD_X, PAD_Y = 8, 6
H_GAP = 36         # gap between columns
V_GAP = 8          # minimum gap between boxes
MARGIN = 28

LEVEL_FILL = ["#66ff66", "#0099ff", "#66ccff", "#b3e0ff", "#e0f2ff", "#ffffff"]
LEVER_FILL, LEVER_STROKE = "#a0f0e8", "#0b8f86"
PROP_FILL = "#d9d9d9"
HILITE = "#e8590c"
LINK = "#7f8c8d"


def char_w(ch):
    if ch in "il.,;:'|!()[] ":
        return 0.34
    if ch in "mwMW@%":
        return 0.95
    if ch.isupper() or ch.isdigit():
        return 0.72
    return 0.62


def text_w(s, size=FS, bold=False):
    return sum(char_w(c) for c in s) * size * (1.07 if bold else 1.0)


def wrap(s, width, size=FS, bold=False):
    lines, cur = [], ""
    for word in s.split(" "):
        trial = (cur + " " + word).strip()
        if cur and text_w(trial, size, bold) > width:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    if cur:
        lines.append(cur)
    return lines or [""]


class Box:
    def __init__(self, node, depth, parent=None):
        self.n, self.depth, self.parent = node, depth, parent
        self.kind = node.get("kind", "metric")
        self.bold = bool(node.get("key_driver"))
        txt = node_text(node)
        inner = BOX_W - 2 * PAD_X - (16 if node.get("highlight") else 0)
        self.lines = wrap(txt, inner, bold=self.bold)
        v = value_text(node)
        self.vlines = wrap(v, inner, size=FS - 1) if v else []
        self.h = (len(self.lines) * LH + len(self.vlines) * (LH - 1)) + 2 * PAD_Y
        self.kids = []
        self.x = self.y = 0.0   # y = vertical centre
        self.span = 0.0


def build(node, depth, max_depth, parent=None):
    b = Box(node, depth, parent)
    kids = node.get("children", [])
    if max_depth is not None and depth >= max_depth and kids:
        b.n = dict(node)
        b.n["label"] = node.get("label", "") + f"  [+{sum(1 for _ in kids)} more]"
        kids = []
        b.lines = wrap(node_text(b.n), BOX_W - 2 * PAD_X, bold=b.bold)
        b.h = len(b.lines) * LH + 2 * PAD_Y
    for k in kids:
        b.kids.append(build(k, depth + 1, max_depth, b))
    return b


def layout(b, top):
    """Assign x and y. Returns the bottom edge used by this subtree."""
    b.x = MARGIN + b.depth * (BOX_W + H_GAP)
    if not b.kids:
        b.y = top + b.h / 2
        b.span = b.h
        return top + b.h
    cur = top
    for k in b.kids:
        cur = layout(k, cur) + V_GAP
    cur -= V_GAP
    first, last = b.kids[0], b.kids[-1]
    b.y = (first.y + last.y) / 2
    # make sure the parent box itself fits inside its span
    if b.y - b.h / 2 < top:
        shift = top - (b.y - b.h / 2)
        b.y += shift
        cur = max(cur, b.y + b.h / 2)
    return max(cur, b.y + b.h / 2)


def flat(b):
    yield b
    for k in b.kids:
        yield from flat(k)


def fill_for(b):
    n = b.n
    if b.kind in ("lever", "question"):
        return LEVER_FILL
    if b.kind == "prop_to":
        return PROP_FILL
    if b.kind == "stub":
        return "#ffffff"
    if n.get("fill"):
        return n["fill"]
    return LEVEL_FILL[min(b.depth, len(LEVEL_FILL) - 1)]


def esc(s):
    return html.escape(s, quote=True)


def para(lines, x, y, size, color="#222", weight="normal", style="normal", lh=None):
    lh = lh or size + 4
    out = []
    for i, ln in enumerate(lines):
        out.append(f'<text x="{x}" y="{y + i * lh}" font-size="{size}" fill="{color}" '
                   f'font-weight="{weight}" font-style="{style}">{esc(ln)}</text>')
    return "\n".join(out), y + len(lines) * lh


def render(outline, max_depth=None):
    root = build(outline["root"], 0, max_depth)
    bottom = layout(root, MARGIN + 52)
    boxes = list(flat(root))
    max_depth_seen = max(b.depth for b in boxes)
    tree_w = MARGIN * 2 + (max_depth_seen + 1) * BOX_W + max_depth_seen * H_GAP
    parts = []

    # title and sub-title
    title = outline.get("title") or outline["root"].get("label", "")
    parts.append(f'<text x="{MARGIN}" y="{MARGIN + 6}" font-size="18" font-weight="bold" fill="#111">{esc(title)}</text>')
    sub_bits = [x for x in (outline.get("company"), outline.get("country"),
                            ("focused tree" if outline.get("scope") == "focused" else None)) if x]
    if outline.get("locator"):
        sub_bits.append("path to profit: " + "  >  ".join(outline["locator"]))
    if sub_bits:
        parts.append(f'<text x="{MARGIN}" y="{MARGIN + 26}" font-size="11" fill="#555">{esc("  |  ".join(sub_bits))}</text>')

    # links first, so boxes sit on top
    for b in boxes:
        for k in b.kids:
            x1, y1 = b.x + BOX_W, b.y
            x2, y2 = k.x, k.y
            xm = x1 + H_GAP / 2
            dash = ' stroke-dasharray="4 3" stroke="#0b8f86"' if k.kind in ("lever", "question") else f' stroke="{LINK}"'
            parts.append(f'<path d="M{x1:.1f},{y1:.1f} H{xm:.1f} V{y2:.1f} H{x2:.1f}" fill="none" stroke-width="1.2"{dash}/>')

    rank = 0
    for b in boxes:
        n = b.n
        x, y0 = b.x, b.y - b.h / 2
        fill = fill_for(b)
        stroke, sw, dash = "#808080", 1, ""
        if b.kind in ("lever", "question"):
            stroke, dash = LEVER_STROKE, ' stroke-dasharray="4 3"'
        elif b.kind == "stub":
            stroke, dash = "#9aa0a6", ' stroke-dasharray="2 3"'
        if n.get("highlight"):
            stroke, sw = HILITE, 3
        parts.append(f'<rect x="{x}" y="{y0:.1f}" width="{BOX_W}" height="{b.h:.1f}" rx="6" fill="{fill}" '
                     f'stroke="{stroke}" stroke-width="{sw}"{dash}/>')
        tx = x + PAD_X + (16 if n.get("highlight") else 0)
        ty = y0 + PAD_Y + FS
        style = "italic" if (b.bold or b.kind in ("lever", "question", "stub")) else "normal"
        weight = "bold" if b.bold or (n.get("highlight") and False) else "normal"
        color = "#666" if b.kind == "stub" else "#111"
        for i, ln in enumerate(b.lines):
            parts.append(f'<text x="{tx}" y="{ty + i * LH:.1f}" font-size="{FS}" fill="{color}" '
                         f'font-weight="{weight}" font-style="{style}">{esc(ln)}</text>')
        vy = ty + len(b.lines) * LH
        for i, ln in enumerate(b.vlines):
            parts.append(f'<text x="{tx}" y="{vy + i * (LH - 1):.1f}" font-size="{FS - 1}" fill="#333" '
                         f'font-weight="bold">{esc(ln)}</text>')
        if n.get("highlight"):
            rank = n["highlight"].get("rank", rank + 1)
            parts.append(f'<circle cx="{x + 14}" cy="{y0 + 14}" r="8" fill="{HILITE}"/>'
                         f'<text x="{x + 14}" y="{y0 + 18}" font-size="11" fill="#fff" text-anchor="middle" '
                         f'font-weight="bold">{rank}</text>')

    # footer: legend, driving variable, highlights, key
    y = bottom + 30
    fw = max(tree_w - 2 * MARGIN, 760)
    foot_w = fw - 10

    def block(head, lines_in, y):
        parts.append(f'<text x="{MARGIN}" y="{y}" font-size="12" font-weight="bold" fill="#111">{esc(head)}</text>')
        svg, ny = para(lines_in, MARGIN, y + 17, 11, lh=15)
        parts.append(svg)
        return ny + 10

    # legend swatches (wraps onto more rows when the picture is narrow)
    lx = MARGIN
    legend_right = max(tree_w, fw + 2 * MARGIN) - MARGIN
    items = [(LEVEL_FILL[1], "formula node (colour deepens to pale with each layer)", False, "#808080", 1),
             (PROP_FILL, "prop. to. (correlation, not an accounting identity)", False, "#808080", 1),
             (LEVER_FILL, "lever or open question (never part of a formula)", True, LEVER_STROKE, 1),
             ("#fff", "one of the biggest drivers", False, HILITE, 2.5)]
    for fillc, label, dashed, stroke_c, sw in items:
        need = 22 + int(text_w(label, 11))
        if lx > MARGIN and lx + need > legend_right:
            lx = MARGIN
            y += 20
        dash_attr = ' stroke-dasharray="3 2"' if dashed else ""
        parts.append(f'<rect x="{lx}" y="{y - 11}" width="16" height="12" rx="3" fill="{fillc}" stroke="{stroke_c}" stroke-width="{sw}"{dash_attr}/>')
        parts.append(f'<text x="{lx + 22}" y="{y}" font-size="11" fill="#333">{esc(label)}</text>')
        lx += need + 28
    y += 26

    dv = outline.get("driving_variable") or {}
    if dv.get("chosen"):
        txt = f"{dv['chosen']}."
        if dv.get("why"):
            txt += " " + dv["why"]
        y = block("Driving variable", wrap(txt, foot_w, 11), y)

    hls = [(b.n["highlight"].get("rank", i + 1), node_text(b.n), b.n["highlight"].get("why", ""))
           for i, b in enumerate(x for x in boxes if x.n.get("highlight"))]
    if hls:
        lines = []
        for r, t, why in sorted(hls):
            lines += wrap(f"{r}. {t}: {why}", foot_w, 11)
        y = block("Biggest drivers", lines, y)

    key = outline.get("key") or {}
    if key:
        txt = "; ".join(f"{k} = {v}" for k, v in key.items())
        y = block("Key", wrap(txt, foot_w, 11), y)

    width = max(tree_w, fw + 2 * MARGIN)
    height = y + MARGIN - 10
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:.0f}" height="{height:.0f}" '
           f'viewBox="0 0 {width:.0f} {height:.0f}" font-family="{FONT}">\n'
           f'<rect width="100%" height="100%" fill="#ffffff"/>\n' + "\n".join(parts) + "\n</svg>\n")
    return svg, width, height


def find_chrome():
    for name in ("google-chrome", "chromium", "chromium-browser", "chrome"):
        p = shutil.which(name)
        if p:
            return p
    for p in ("/opt/pw-browsers/chromium", ):
        if os.path.exists(p):
            return p
    return None


def convert(svg_path, base, fmts, width, height, scale):
    done, missing = [], []
    chrome = find_chrome()
    for fmt in fmts:
        if fmt == "svg":
            continue
        out = f"{base}.{fmt}"
        ok = False
        if chrome:
            with tempfile.TemporaryDirectory() as td:
                page = Path(td) / "p.html"
                page.write_text(
                    f'<!doctype html><meta charset="utf-8"><style>@page{{size:{width:.0f}px {height:.0f}px;margin:0}}'
                    f'html,body{{margin:0;background:#fff}}svg{{display:block}}</style>'
                    + Path(svg_path).read_text(encoding="utf-8"), encoding="utf-8")
                base_cmd = [chrome, "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars"]
                if fmt == "png":
                    cmd = base_cmd + [f"--screenshot={out}", f"--window-size={int(width)},{int(height)}",
                                      f"--force-device-scale-factor={scale}", page.as_uri()]
                else:
                    cmd = base_cmd + [f"--print-to-pdf={out}", "--no-pdf-header-footer", page.as_uri()]
                r = subprocess.run(cmd, capture_output=True, timeout=120)
                ok = os.path.exists(out) and os.path.getsize(out) > 0
        if not ok and fmt == "png" and shutil.which("rsvg-convert"):
            ok = subprocess.run(["rsvg-convert", "-z", str(scale), "-o", out, svg_path]).returncode == 0
        if not ok and shutil.which("convert"):
            ok = subprocess.run(["convert", "-density", str(96 * scale), svg_path, out]).returncode == 0
        (done if ok else missing).append(out)
    return done, missing


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("outline")
    ap.add_argument("base", help="output path without extension")
    ap.add_argument("--formats", default="svg,png")
    ap.add_argument("--max-depth", type=int, default=None, help="collapse everything deeper than N layers")
    ap.add_argument("--scale", type=float, default=2)
    a = ap.parse_args()
    outline = load(a.outline)
    svg, w, h = render(outline, a.max_depth)
    Path(a.base).parent.mkdir(parents=True, exist_ok=True)
    svg_path = a.base + ".svg"
    Path(svg_path).write_text(svg, encoding="utf-8")
    fmts = [f.strip() for f in a.formats.split(",") if f.strip()]
    done, missing = convert(svg_path, a.base, fmts, w, h, a.scale)
    print("wrote", svg_path)
    for d in done:
        print("wrote", d)
    for m in missing:
        print(f"could not make {m}: no converter found (install Chrome or Chromium, or rsvg-convert)")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
