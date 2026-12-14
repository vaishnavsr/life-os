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
plain-language definitions; a locator for focused trees; a benchmark table (own history and
peers) when the outline has a "benchmark" block. Values are rounded and shown in $ (see
vdt_outline.value_text).

If the outline has a "nutshell" block (strategy in a nutshell), the script also writes
"<out_basename> - strategy in a nutshell" (.svg, and .png when asked), and the PDF has that
page first, then the tree (merged with pypdf, pdfunite or qpdf; separate PDFs if none is found).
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
from vdt_outline import load, node_text, value_text, assess_metric, definitions, metric_text  # noqa: E402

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


NBSP = "\u00a0"


def glued(n):
    """Node text with the unit and a closing bracket kept on one line with the word before."""
    t = node_text(n)
    if n.get("unit"):
        t = t.replace(f" ({n['unit']})", NBSP + "(" + n["unit"].replace(" ", NBSP) + ")")
    if n.get("close") and t.endswith(" ]"):
        t = t[:-2] + NBSP + "]"
    return t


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
        txt = glued(node)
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
        b.lines = wrap(glued(b.n), BOX_W - 2 * PAD_X, bold=b.bold)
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

    # title and sub-title, wrapped to the picture's width so nothing is cut off
    head_w = max(tree_w - 2 * MARGIN, 760)
    title = outline.get("title") or outline["root"].get("label", "")
    t_lines = wrap(title, head_w, 18, bold=True)
    sub_bits = [x for x in (outline.get("company"), outline.get("country"),
                            ("focused tree" if outline.get("scope") == "focused" else None)) if x]
    if outline.get("locator"):
        sub_bits.append("path to profit: " + "  >  ".join(outline["locator"]))
    s_lines = wrap("  |  ".join(sub_bits), head_w, 11) if sub_bits else []
    extra = (len(t_lines) - 1) * 22 + max(len(s_lines) - 1, 0) * 15
    if extra:
        for b in boxes:
            b.y += extra
        bottom += extra
    for i, ln in enumerate(t_lines):
        parts.append(f'<text x="{MARGIN}" y="{MARGIN + 6 + i * 22}" font-size="18" font-weight="bold" fill="#111">{esc(ln)}</text>')
    sy = MARGIN + 26 + (len(t_lines) - 1) * 22
    for i, ln in enumerate(s_lines):
        parts.append(f'<text x="{MARGIN}" y="{sy + i * 15}" font-size="11" fill="#555">{esc(ln)}</text>')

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

    hls = [(b.n["highlight"].get("rank", i + 1), b.n.get("label", "") + (f" ({b.n['unit']})" if b.n.get("unit") else ""),
            b.n["highlight"].get("why", ""))
           for i, b in enumerate(x for x in boxes if x.n.get("highlight"))]
    if hls:
        lines = []
        for r, t, why in sorted(hls):
            lines += wrap(f"{r}. {t}: {why}", foot_w, 11)
        y = block("Biggest drivers", lines, y)

    y = benchmark_block(outline, parts, y, foot_w)

    defs = definitions(outline)
    if defs:
        lines = []
        for k, v in defs.items():
            lines += wrap(f"{k}: {v}", foot_w, 11)
        y = block("Definitions", lines, y)
    if any(b.n.get("value") not in (None, "") for b in boxes):
        y = block("About the figures", wrap("Figures are rounded and money is in $. '~' marks a figure that was worked out "
                                            "from published numbers, estimated, or rounded. Every figure's source and how it "
                                            "was worked out are in the JSON outline.", foot_w, 11), y)

    width = max(tree_w, fw + 2 * MARGIN)
    height = y + MARGIN - 10
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:.0f}" height="{height:.0f}" '
           f'viewBox="0 0 {width:.0f} {height:.0f}" font-family="{FONT}">\n'
           f'<rect width="100%" height="100%" fill="#ffffff"/>\n' + "\n".join(parts) + "\n</svg>\n")
    return svg, width, height


QUAD_FILL = {(1, 1): "#d3f9d8", (1, -1): "#fff3bf", (-1, 1): "#fff3bf", (-1, -1): "#ffe3e3"}
WORD = {1: "improving", 0: "flat", -1: "worse"}
POS = {1: "ahead of", 0: "level with", -1: "behind"}


def pct(x):
    """Signed percentage; one decimal place for small changes so they don't read as 0%."""
    return f"{x:+.1%}" if abs(x) < 0.1 else f"{x:+.0%}"


def num(v):
    if abs(v) >= 100:
        return f"{v:,.0f}"
    if abs(v) >= 10:
        return f"{v:,.1f}"
    return f"{v:,.2f}"


def benchmark_block(outline, parts, y, foot_w):
    """Draw the history-and-peers benchmark as a small table. Returns the new y."""
    b = outline.get("benchmark")
    if not b:
        return y
    head = "Benchmark: against its own history and its peers"
    if b.get("not_possible"):
        parts.append(f'<text x="{MARGIN}" y="{y}" font-size="12" font-weight="bold" fill="#111">{esc(head)}</text>')
        svg, ny = para(wrap("Not possible: " + b["not_possible"], foot_w, 11), MARGIN, y + 17, 11, lh=15)
        parts.append(svg)
        return ny + 10
    peers = ", ".join(p["name"] for p in b.get("peers", []))
    sub = f"{b.get('period', '')}; peers: {peers}. Latest year compared with the average of earlier years, and with the peer median for the same year."
    parts.append(f'<text x="{MARGIN}" y="{y}" font-size="12" font-weight="bold" fill="#111">{esc(head)}</text>')
    svg, y = para(wrap(sub, foot_w, 11), MARGIN, y + 17, 11, color="#444", lh=15)
    parts.append(svg)
    y += 2
    cols = [0.25, 0.25, 0.20, 0.30]
    widths = [foot_w * c for c in cols]
    xs = [MARGIN]
    for w in widths[:-1]:
        xs.append(xs[-1] + w)
    heads = ["Metric", "Own history", "Peers (median, same year)", "What it suggests"]
    hh = 20
    parts.append(f'<rect x="{MARGIN}" y="{y}" width="{foot_w:.0f}" height="{hh}" fill="#e9ecef"/>')
    for x, h in zip(xs, heads):
        parts.append(f'<text x="{x + 6:.1f}" y="{y + 14}" font-size="11" font-weight="bold" fill="#111">{esc(h)}</text>')
    y += hh
    for m in b.get("metrics", []):
        r = assess_metric(m)
        hist = r["history"]
        series = ", ".join(f"{f['year']}: {metric_text(float(f['value']), m.get('unit'))}" for f in sorted(m.get("company", []), key=lambda f: str(f["year"])))
        c0 = [f"{r['label']} ({r['unit']})", f"{r['better']} is better"]
        c1 = [series, (f"{WORD[hist['dir']]}: {pct(hist['change'])} vs earlier years" if hist else "not enough years")]
        if r["peer_n"]:
            c2 = [f"{metric_text(r['peer_median'], m.get('unit'))} in {r['peer_year']} " + (f"({r['peer_n']} peers)" if r["peer_n"] > 1 else f"({r['peers_used'][0]} only)"),
                  f"{POS[r['position']]} peers: {pct(r['gap'])}"]
            up = sum(1 for d in r["peer_trends"].values() if d > 0)
            down = sum(1 for d in r["peer_trends"].values() if d < 0)
            c2.append(f"peers improving {up}, slipping {down}")
        else:
            c2 = ["no peer figure for the same year"]
        c3 = [r["quadrant"] or "Not enough data for a quadrant."]
        cells = []
        for i, c in enumerate((c0, c1, c2, c3)):
            ls = []
            for j, t in enumerate(c):
                ls += [(ln, j == 0 and i == 0) for ln in wrap(t, widths[i] - 12, 11)]
            cells.append(ls)
        rh = max(len(c) for c in cells) * 15 + 10
        qf = QUAD_FILL.get((r["position"], hist["dir"]), "#ffffff") if (hist and r["peer_n"] >= 2) else "#ffffff"
        parts.append(f'<rect x="{xs[3]:.1f}" y="{y}" width="{widths[3]:.1f}" height="{rh}" fill="{qf}"/>')
        parts.append(f'<line x1="{MARGIN}" y1="{y + rh}" x2="{MARGIN + foot_w:.0f}" y2="{y + rh}" stroke="#ced4da"/>')
        for x, ls in zip(xs, cells):
            for k, (ln, bold) in enumerate(ls):
                parts.append(f'<text x="{x + 6:.1f}" y="{y + 17 + k * 15}" font-size="11" fill="#222" '
                             f'font-weight="{"bold" if bold else "normal"}">{esc(ln)}</text>')
        y += rh
    notes = [m["comparability"] for m in b.get("metrics", []) if m.get("comparability")]
    if b.get("partial"):
        notes.append("Partial: " + b["partial"])
    notes.append("Every figure's source and status (reported, derived, estimated) is in the JSON outline.")
    svg, y = para(wrap(" ".join(notes), foot_w, 10), MARGIN, y + 16, 10, color="#555", lh=13)
    parts.append(svg)
    return y + 12


NUTSHELL_QS = (("problem", "What problem does it solve, for whom, when and where?"),
               ("why_chosen", "Why do its customers think its offering is better?"),
               ("how_sustained", "How does it keep delivering that, efficiently, over time?"))


def render_nutshell(outline, width=None):
    """A one-page 'strategy in a nutshell': the three questions and their answers."""
    nut = outline.get("nutshell") or {}
    width = max(int(width or 0), 900)
    tw = width - 2 * MARGIN
    parts = []
    company = outline.get("company") or "The company"
    y = MARGIN + 6
    for ln in wrap(f"{company}: strategy in a nutshell", tw, 20, bold=True):
        parts.append(f'<text x="{MARGIN}" y="{y}" font-size="20" font-weight="bold" fill="#111">{esc(ln)}</text>')
        y += 26
    sub = "Read this first: what the company does and why it wins. The driver tree on the next page shows how that turns into money."
    for ln in wrap(sub, tw, 12):
        parts.append(f'<text x="{MARGIN}" y="{y}" font-size="12" fill="#555">{esc(ln)}</text>')
        y += 17
    y += 14
    for i, (k, q) in enumerate(NUTSHELL_QS, 1):
        parts.append(f'<rect x="{MARGIN}" y="{y - 16}" width="{tw}" height="24" rx="4" fill="{LEVEL_FILL[1]}" opacity="0.18"/>')
        parts.append(f'<text x="{MARGIN + 8}" y="{y}" font-size="14" font-weight="bold" fill="#111">{i}. {esc(q)}</text>')
        y += 24
        for para_txt in str(nut.get(k, "")).split("\n"):
            for ln in wrap(para_txt, tw - 16, 13):
                parts.append(f'<text x="{MARGIN + 8}" y="{y}" font-size="13" fill="#222">{esc(ln)}</text>')
                y += 19
            y += 4
        y += 16
    if nut.get("sources"):
        parts.append(f'<text x="{MARGIN}" y="{y}" font-size="12" font-weight="bold" fill="#111">Sources</text>')
        y += 17
        for src in nut["sources"]:
            for ln in wrap(src, tw, 11):
                parts.append(f'<text x="{MARGIN}" y="{y}" font-size="11" fill="#555">{esc(ln)}</text>')
                y += 15
    height = y + MARGIN
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height:.0f}" '
           f'viewBox="0 0 {width} {height:.0f}" font-family="{FONT}">\n'
           f'<rect width="100%" height="100%" fill="#ffffff"/>\n' + "\n".join(parts) + "\n</svg>\n")
    return svg, width, height


def merge_pdfs(first, second, out):
    """Write `first` then `second` into `out`. Returns True if it worked."""
    try:
        from pypdf import PdfWriter
        w = PdfWriter()
        for f in (first, second):
            w.append(f)
        tmp = out + ".tmp"
        with open(tmp, "wb") as fh:
            w.write(fh)
        os.replace(tmp, out)
        return True
    except Exception:
        pass
    for cmd in (["pdfunite", first, second, out + ".tmp"], ["qpdf", "--empty", "--pages", first, second, "--", out + ".tmp"]):
        if shutil.which(cmd[0]) and subprocess.run(cmd, capture_output=True).returncode == 0:
            os.replace(out + ".tmp", out)
            return True
    return False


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
    ap.add_argument("--no-nutshell", action="store_true", help="don't draw the strategy in a nutshell page")
    a = ap.parse_args()
    outline = load(a.outline)
    svg, w, h = render(outline, a.max_depth)
    Path(a.base).parent.mkdir(parents=True, exist_ok=True)
    svg_path = a.base + ".svg"
    Path(svg_path).write_text(svg, encoding="utf-8")
    fmts = [f.strip() for f in a.formats.split(",") if f.strip()]
    done, missing = convert(svg_path, a.base, fmts, w, h, a.scale)
    print("wrote", svg_path)
    if outline.get("nutshell") and not a.no_nutshell:
        nbase = a.base + " - strategy in a nutshell"
        nsvg, nw, nh = render_nutshell(outline, min(w, 1400))
        Path(nbase + ".svg").write_text(nsvg, encoding="utf-8")
        print("wrote", nbase + ".svg")
        ndone, nmissing = convert(nbase + ".svg", nbase, fmts, nw, nh, a.scale)
        for d in ndone:
            print("wrote", d)
        missing += nmissing
        if "pdf" in fmts and os.path.exists(nbase + ".pdf") and os.path.exists(a.base + ".pdf"):
            if merge_pdfs(nbase + ".pdf", a.base + ".pdf", a.base + ".pdf"):
                os.remove(nbase + ".pdf")
                print(f"merged: {a.base}.pdf now opens with the strategy in a nutshell page")
            else:
                print("could not merge the PDFs (no pypdf, pdfunite or qpdf): the nutshell is a separate PDF")
    for d in done:
        print("wrote", d)
    for m in missing:
        print(f"could not make {m}: no converter found (install Chrome or Chromium, or rsvg-convert)")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
