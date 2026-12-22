"""Learning Coach: make a printable, colourful weekly practice sheet (A4 PDF) from a JSON plan.

Usage: python3 make_practice_sheet.py plan.json out.pdf

plan.json (see ../examples/ for full plans):
{
  "child": "Sam", "week_of": "Mon 2 Feb 2027", "title": "Race Week",
  "theme": "race" | "space" | "garden" | "plain",      (colours and the header picture)
  "note": "About 10 minutes a day. Unofficial practice, not a school assessment.",
  "sections": [ {"skill": "...", "why": "...", "items": [ {"q": "...", "kind": "...", ...} ]} ],
  "game": "..."
}

Item kinds
  answer          a short answer line
  write           ruled handwriting lines            {"lines": 2}
  draw            an empty box                       {"lines": 4}
  number_track    a straight numbered track          {"from": 0, "to": 20, "car_at": 9}
  race_track      a looped race track, numbered, with a start flag and a car   {"from": 0, "to": 20, "car_at": 9}
  ten_frame       two empty ten frames
  objects         a row of pictures to count or cross out     {"count": 9, "picture": "brick", "colour": "red", "cross_out": 3}
                  (cross_out draws that many faint X guides only if "show_cross": true)
  share           a pile of pictures and empty groups to share them into   {"count": 12, "picture": "wheel", "groups": 3, "group_picture": "car_body", "names": ["Ava", "Leo", "Mia"]}
                  group_picture: plate, child (a face with a plate in front), car_body (a car with NO wheels, top view)
  mobile          a balanced hanging mobile (early algebra, after SolveMe Mobiles): the total weight is at the top,
                  both arms weigh the same, find each shape's value   {"total": 12, "arms": [["circle", "circle"], ["triangle"]]}
                  shapes: circle, triangle, square, diamond, heart (same shape = same value)
  tick_boxes      a row of tick boxes                {"boxes": ["Capital letter", "Finger spaces", "Full stop"]}
Pictures: car, car_body (no wheels), child (a face), wheel, brick, apple, star, strawberry, plate, rocket, flower.
"""
import json, sys, math
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib import colors

plan = json.load(open(sys.argv[1], encoding="utf-8"))
out = sys.argv[2]
W, H = A4
M = 14 * mm

THEMES = {
    "race":   {"main": "#d7263d", "accent": "#1b998b", "soft": "#fdecef", "dark": "#2e294e"},
    "space":  {"main": "#3a5ba0", "accent": "#f2a541", "soft": "#eaf0fb", "dark": "#1d2b4f"},
    "garden": {"main": "#2e7d32", "accent": "#f9a825", "soft": "#edf7ee", "dark": "#1b4020"},
    "plain":  {"main": "#444444", "accent": "#888888", "soft": "#f3f3f3", "dark": "#222222"},
}
T = {k: colors.HexColor(v) for k, v in THEMES.get(plan.get("theme", "race"), THEMES["race"]).items()}
PALETTE = {"red": "#e63946", "blue": "#457b9d", "green": "#2a9d8f", "yellow": "#f4a261", "purple": "#7b5ea7",
           "orange": "#f77f00", "pink": "#e5989b", "grey": "#8d99ae"}
def col(name, default="red"):
    return colors.HexColor(PALETTE.get(name, PALETTE.get(default)))

c = canvas.Canvas(out, pagesize=A4)
c.setTitle(f"{plan.get('title', 'Practice')} – {plan.get('child', '')} – {plan.get('week_of', '')}")
y = H - M

# ---------- pictures (simple vector drawings; size s is roughly the picture's width) ----------
def pic_car(x, y, s, fill=None):
    fill = fill or T["main"]
    c.setFillColor(fill); c.setStrokeColor(colors.black); c.setLineWidth(0.8)
    c.roundRect(x, y + 0.18 * s, s, 0.28 * s, 0.06 * s, fill=1, stroke=1)                 # body
    p = c.beginPath(); p.moveTo(x + 0.25 * s, y + 0.46 * s); p.lineTo(x + 0.38 * s, y + 0.64 * s)
    p.lineTo(x + 0.68 * s, y + 0.64 * s); p.lineTo(x + 0.8 * s, y + 0.46 * s); p.close()
    c.drawPath(p, fill=1, stroke=1)                                                       # cabin
    c.setFillColor(colors.HexColor("#cfe8ff")); c.rect(x + 0.4 * s, y + 0.49 * s, 0.25 * s, 0.11 * s, fill=1, stroke=0)
    c.setFillColor(colors.white); c.circle(x + 0.5 * s, y + 0.32 * s, 0.07 * s, fill=1, stroke=0)  # number roundel
    for wx in (0.22, 0.78):
        c.setFillColor(colors.black); c.circle(x + wx * s, y + 0.18 * s, 0.11 * s, fill=1, stroke=0)
        c.setFillColor(colors.HexColor("#bbbbbb")); c.circle(x + wx * s, y + 0.18 * s, 0.045 * s, fill=1, stroke=0)
def pic_wheel(x, y, s, fill=None):
    c.setFillColor(colors.black); c.circle(x + s / 2, y + s / 2, s * 0.45, fill=1, stroke=0)
    c.setFillColor(colors.HexColor("#c0c0c0")); c.circle(x + s / 2, y + s / 2, s * 0.2, fill=1, stroke=0)
def pic_brick(x, y, s, fill=None):
    fill = fill or T["main"]; h = s * 0.55
    c.setFillColor(fill); c.setStrokeColor(colors.black); c.setLineWidth(0.6)
    c.rect(x, y, s, h, fill=1, stroke=1)
    for i in range(2):
        c.circle(x + s * (0.28 + 0.44 * i), y + h + s * 0.06, s * 0.12, fill=1, stroke=1)
def pic_apple(x, y, s, fill=None):
    fill = fill or colors.HexColor("#e63946")
    c.setFillColor(fill); c.setStrokeColor(colors.black); c.setLineWidth(0.6)
    c.circle(x + s * 0.5, y + s * 0.42, s * 0.38, fill=1, stroke=1)
    c.setStrokeColor(colors.HexColor("#6b4226")); c.setLineWidth(1.2); c.line(x + s * 0.5, y + s * 0.78, x + s * 0.55, y + s * 0.95)
    c.setFillColor(colors.HexColor("#2a9d8f")); c.ellipse(x + s * 0.55, y + s * 0.78, x + s * 0.8, y + s * 0.9, fill=1, stroke=0)
def pic_strawberry(x, y, s, fill=None):
    c.setFillColor(colors.HexColor("#e63946")); c.setStrokeColor(colors.black); c.setLineWidth(0.6)
    p = c.beginPath(); p.moveTo(x + s * 0.5, y); p.curveTo(x - s * 0.05, y + s * 0.4, x + s * 0.1, y + s * 0.85, x + s * 0.5, y + s * 0.8)
    p.curveTo(x + s * 0.9, y + s * 0.85, x + s * 1.05, y + s * 0.4, x + s * 0.5, y); c.drawPath(p, fill=1, stroke=1)
    c.setFillColor(colors.HexColor("#2a9d8f")); c.ellipse(x + s * 0.25, y + s * 0.75, x + s * 0.75, y + s * 0.95, fill=1, stroke=0)
    c.setFillColor(colors.HexColor("#ffe066"))
    for dx, dy in ((0.35, 0.5), (0.6, 0.55), (0.48, 0.3), (0.3, 0.3), (0.66, 0.32)):
        c.circle(x + s * dx, y + s * dy, s * 0.03, fill=1, stroke=0)
def pic_star(x, y, s, fill=None):
    fill = fill or colors.HexColor("#f4a261"); c.setFillColor(fill); c.setStrokeColor(colors.black); c.setLineWidth(0.6)
    p = c.beginPath(); cx, cy, R, r = x + s / 2, y + s / 2, s * 0.48, s * 0.2
    for i in range(10):
        a = math.pi / 2 + i * math.pi / 5; rad = R if i % 2 == 0 else r
        (p.moveTo if i == 0 else p.lineTo)(cx + rad * math.cos(a), cy + rad * math.sin(a))
    p.close(); c.drawPath(p, fill=1, stroke=1)
def pic_plate(x, y, s, fill=None):
    c.setFillColor(colors.white); c.setStrokeColor(colors.HexColor("#999999")); c.setLineWidth(1)
    c.ellipse(x, y, x + s, y + s * 0.6, fill=1, stroke=1); c.ellipse(x + s * 0.15, y + s * 0.1, x + s * 0.85, y + s * 0.5, fill=0, stroke=1)
def pic_rocket(x, y, s, fill=None):
    fill = fill or T["main"]; c.setFillColor(colors.white); c.setStrokeColor(colors.black); c.setLineWidth(0.7)
    c.roundRect(x + s * 0.35, y + s * 0.15, s * 0.3, s * 0.6, s * 0.12, fill=1, stroke=1)
    c.setFillColor(fill); p = c.beginPath(); p.moveTo(x + s * 0.35, y + s * 0.7); p.lineTo(x + s * 0.5, y + s); p.lineTo(x + s * 0.65, y + s * 0.7); p.close(); c.drawPath(p, fill=1, stroke=1)
    for sx in (0.2, 0.65):
        p = c.beginPath(); p.moveTo(x + s * (sx + 0.15 if sx < 0.5 else sx), y + s * 0.15); p.lineTo(x + s * (sx if sx < 0.5 else sx + 0.15), y); p.lineTo(x + s * (sx if sx < 0.5 else sx + 0.15), y + s * 0.3); p.close(); c.drawPath(p, fill=1, stroke=1)
    c.setFillColor(colors.HexColor("#cfe8ff")); c.circle(x + s * 0.5, y + s * 0.5, s * 0.08, fill=1, stroke=1)
def pic_flower(x, y, s, fill=None):
    fill = fill or colors.HexColor("#e5989b"); c.setStrokeColor(colors.HexColor("#2a9d8f")); c.setLineWidth(1.5)
    c.line(x + s / 2, y, x + s / 2, y + s * 0.55); c.setFillColor(fill); c.setStrokeColor(colors.black); c.setLineWidth(0.5)
    for i in range(5):
        a = i * 2 * math.pi / 5; c.circle(x + s / 2 + s * 0.17 * math.cos(a), y + s * 0.7 + s * 0.17 * math.sin(a), s * 0.13, fill=1, stroke=1)
    c.setFillColor(colors.HexColor("#ffe066")); c.circle(x + s / 2, y + s * 0.7, s * 0.09, fill=1, stroke=1)
def pic_car_body(x, y, s, fill=None):
    """Top-down race car body with NO wheels, so children can draw the wheels on."""
    fill = fill or T["main"]; w, h = s * 0.42, s * 0.95; x0 = x + (s - w) / 2
    c.setFillColor(fill); c.setStrokeColor(colors.black); c.setLineWidth(0.8)
    c.roundRect(x0, y, w, h, w * 0.35, fill=1, stroke=1)                                   # body
    c.setFillColor(colors.HexColor("#cfe8ff")); c.roundRect(x0 + w * 0.2, y + h * 0.52, w * 0.6, h * 0.16, w * 0.08, fill=1, stroke=1)  # windscreen
    c.setFillColor(colors.HexColor("#333333")); c.circle(x0 + w / 2, y + h * 0.38, w * 0.18, fill=1, stroke=0)   # driver's helmet
    c.setFillColor(fill); c.rect(x0 - w * 0.25, y + h * 0.9, w * 1.5, h * 0.07, fill=1, stroke=1)                 # front wing
    c.rect(x0 - w * 0.2, y - h * 0.03, w * 1.4, h * 0.07, fill=1, stroke=1)                                       # rear wing
SKIN = ["#f1c27d", "#c68642", "#8d5524", "#ffdbac", "#e0ac69"]
HAIR = ["#3b2219", "#e6b04a", "#1b1b1b", "#a0522d", "#6d4c41"]
def pic_child(x, y, s, fill=None, k=0):
    """A simple smiling child's face."""
    cx, cy, r = x + s / 2, y + s / 2, s * 0.4
    c.setStrokeColor(colors.black); c.setLineWidth(0.7)
    c.setFillColor(colors.HexColor(HAIR[k % len(HAIR)])); c.circle(cx, cy + r * 0.15, r * 1.08, fill=1, stroke=0)   # hair
    c.setFillColor(colors.HexColor(SKIN[k % len(SKIN)])); c.circle(cx, cy - r * 0.05, r * 0.9, fill=1, stroke=1)    # face
    c.setFillColor(colors.black)
    for ex in (-0.32, 0.32): c.circle(cx + ex * r, cy + r * 0.12, r * 0.09, fill=1, stroke=0)                      # eyes
    c.setFillColor(colors.HexColor("#f4a6a6"))
    for ex in (-0.5, 0.5): c.circle(cx + ex * r, cy - r * 0.2, r * 0.12, fill=1, stroke=0)                         # cheeks
    c.setStrokeColor(colors.black); c.setLineWidth(1.1); p = c.beginPath(); p.arc(cx - r * 0.35, cy - r * 0.6, cx + r * 0.35, cy - r * 0.05, 200, 140); c.drawPath(p, stroke=1, fill=0)  # smile
PICS = {"car": pic_car, "car_body": pic_car_body, "child": pic_child, "wheel": pic_wheel, "brick": pic_brick, "apple": pic_apple, "strawberry": pic_strawberry,
        "star": pic_star, "plate": pic_plate, "rocket": pic_rocket, "flower": pic_flower}
def pic(name, x, y, s, fill=None):
    PICS.get(name, pic_star)(x, y, s, fill)
def flag(x, y, s):
    c.setStrokeColor(colors.black); c.setLineWidth(1); c.line(x, y, x, y + s)
    q = s * 0.16
    for r in range(3):
        for k in range(4):
            c.setFillColor(colors.black if (r + k) % 2 == 0 else colors.white)
            c.rect(x + k * q, y + s - (r + 1) * q, q, q, fill=1, stroke=0)
    c.setStrokeColor(colors.black); c.setLineWidth(0.5); c.rect(x, y + s - 3 * q, 4 * q, 3 * q, fill=0, stroke=1)

# ---------- layout helpers ----------
def need(h):
    global y
    if y - h < M:
        c.showPage(); y = H - M
def wrap(s, font, size, maxw):
    words, line, lines = s.split(), "", []
    for w in words:
        t = (line + " " + w).strip()
        if c.stringWidth(t, font, size) > maxw and line:
            lines.append(line); line = w
        else:
            line = t
    if line: lines.append(line)
    return lines
def text(s, size=11, bold=False, indent=0, gap=5, colour=colors.black, maxw=None):
    global y
    font = "Helvetica-Bold" if bold else "Helvetica"
    for ln in wrap(s, font, size, (maxw or (W - 2 * M)) - indent):
        need(size + gap)
        c.setFillColor(colour); c.setFont(font, size); c.drawString(M + indent, y - size, ln); y -= size + 3
    y -= gap - 3
    c.setFillColor(colors.black)

# ---------- header ----------
hh = 30 * mm
c.setFillColor(T["main"]); c.roundRect(M, y - hh, W - 2 * M, hh, 4 * mm, fill=1, stroke=0)
c.setFillColor(colors.white); c.setFont("Helvetica-Bold", 22)
c.drawString(M + 6 * mm, y - 12 * mm, plan.get("title", "This week's practice"))
c.setFont("Helvetica", 11)
c.drawString(M + 6 * mm, y - 19 * mm, f"{plan.get('child', '')}  ·  Week of {plan.get('week_of', '')}")
label = "Date done: ____________     Colour a star each day:"
c.drawString(M + 6 * mm, y - 25.5 * mm, label)
sx0 = M + 6 * mm + c.stringWidth(label, "Helvetica", 11) + 3 * mm
for i in range(4):
    pic_star(sx0 + i * 7 * mm, y - 27.5 * mm, 6 * mm, colors.white)
header_pic = {"race": "car", "space": "rocket", "garden": "flower"}.get(plan.get("theme", "race"), "star")
pic(header_pic, W - M - 42 * mm, y - hh + 4 * mm, 34 * mm, T["accent"] if header_pic == "car" else None)
if header_pic == "car": flag(W - M - 50 * mm, y - hh + 6 * mm, 14 * mm)
y -= hh + 4 * mm
if plan.get("note"): text(plan["note"], 9, colour=T["dark"])

# ---------- items ----------
def number_track(a, b, car_at=None):
    global y
    cells = b - a + 1; cw = min(8.5 * mm, (W - 2 * M - 6 * mm) / cells); need(32 * mm)
    if car_at is not None: y -= 9 * mm   # room for the car above the track
    for i in range(cells):
        x = M + 4 * mm + i * cw
        c.setFillColor(T["soft"] if i % 2 else colors.white); c.setStrokeColor(T["dark"]); c.rect(x, y - 9 * mm, cw, 9 * mm, fill=1, stroke=1)
        c.setFillColor(colors.black); c.setFont("Helvetica-Bold", 9); c.drawCentredString(x + cw / 2, y - 6 * mm, str(a + i))
        if car_at is not None and a + i == car_at: pic_car(x - 1 * mm, y - 1 * mm, cw + 2 * mm)
    y -= 20 * mm

def race_track(a, b, car_at=None):
    """Numbers laid around a stadium-shaped loop, start/finish at the bottom left."""
    global y
    n = b - a + 1; h = 62 * mm; need(h + 6 * mm)
    x0, x1 = M + 14 * mm, W - M - 14 * mm; top, bot = y - 6 * mm, y - h
    r = (top - bot) / 2; cx_l, cx_r, cy = x0 + r, x1 - r, (top + bot) / 2
    # grass and tarmac
    c.setFillColor(colors.HexColor("#d8f0d0")); c.roundRect(x0 - 10 * mm, bot - 4 * mm, (x1 - x0) + 20 * mm, (top - bot) + 8 * mm, 8 * mm, fill=1, stroke=0)
    c.setFillColor(colors.HexColor("#5c5c66")); c.roundRect(x0, bot, x1 - x0, top - bot, r, fill=1, stroke=0)
    c.setFillColor(colors.HexColor("#d8f0d0")); c.roundRect(x0 + 13 * mm, bot + 13 * mm, (x1 - x0) - 26 * mm, (top - bot) - 26 * mm, r - 13 * mm, fill=1, stroke=0)
    # path points along the centre line of the tarmac, starting bottom-left going right (anticlockwise visually reversed: clockwise on page)
    rr = r - 6.5 * mm
    straight = cx_r - cx_l; perim = 2 * straight + 2 * math.pi * rr
    def point(d):
        d %= perim
        if d < straight: return cx_l + d, cy - rr
        d -= straight
        if d < math.pi * rr:
            ang = -math.pi / 2 + d / rr; return cx_r + rr * math.cos(ang), cy + rr * math.sin(ang)
        d -= math.pi * rr
        if d < straight: return cx_r - d, cy + rr
        d -= straight
        ang = math.pi / 2 + d / rr; return cx_l + rr * math.cos(ang), cy + rr * math.sin(ang)
    step = perim / n; box = 8.5 * mm
    # chequered start/finish line across the tarmac, just before box 0
    lx = cx_l; q = 13 * mm / 6
    for r_ in range(6):
        for k_ in range(2):
            c.setFillColor(colors.black if (r_ + k_) % 2 == 0 else colors.white)
            c.rect(lx - q + k_ * q, bot + r_ * q, q, q, fill=1, stroke=0)
    c.setFillColor(T["dark"]); c.setFont("Helvetica-Bold", 8); c.drawCentredString(lx, bot - 3.2 * mm, "START / FINISH")
    for i in range(n):
        px, py = point((i + 0.5) * step)
        c.setFillColor(colors.white if i % 2 == 0 else colors.HexColor("#ffe8a3")); c.setStrokeColor(colors.black); c.setLineWidth(0.7)
        c.roundRect(px - box / 2, py - box / 2, box, box, 1.5 * mm, fill=1, stroke=1)
        c.setFillColor(colors.black); c.setFont("Helvetica-Bold", 10); c.drawCentredString(px, py - 1.3 * mm, str(a + i))
    if car_at is not None and a <= car_at <= b:
        px, py = point((car_at - a + 0.5) * step); pic_car(px - 5 * mm, py + 3.5 * mm, 10 * mm)
    # pit lane label
    c.setFillColor(T["dark"]); c.setFont("Helvetica-Bold", 10); c.drawCentredString((x0 + x1) / 2, cy - 2 * mm, plan.get("track_name", "Grand Prix Circuit"))
    y -= h + 8 * mm

def objects(it):
    global y
    n = it.get("count", 6); s = it.get("size", 11) * mm; per_row = max(1, int((W - 2 * M - 8 * mm) // (s + 3 * mm)))
    rows = math.ceil(n / per_row); need(rows * (s + 4 * mm) + 4 * mm)
    fill = col(it.get("colour", "red")) if it.get("colour") else None
    for i in range(n):
        rr, k = divmod(i, per_row); x = M + 6 * mm + k * (s + 3 * mm); yy = y - (rr + 1) * (s + 4 * mm)
        pic(it.get("picture", "star"), x, yy, s, fill)
        if it.get("show_cross") and i >= n - it.get("cross_out", 0):
            c.setStrokeColor(colors.HexColor("#bbbbbb")); c.setDash(2, 2); c.setLineWidth(1)
            c.line(x, yy, x + s, yy + s); c.line(x, yy + s, x + s, yy); c.setDash()
    y -= rows * (s + 4 * mm) + 4 * mm

SHAPE_COL = {"circle": "#1f77b4", "triangle": "#f39c12", "square": "#2ca02c", "diamond": "#9b59b6", "heart": "#e84393"}
def shape(name, cx, cy, r):
    c.setFillColor(colors.HexColor(SHAPE_COL.get(name, "#888888"))); c.setStrokeColor(colors.black); c.setLineWidth(0.6)
    if name == "circle": c.circle(cx, cy, r, fill=1, stroke=1)
    elif name == "square": c.rect(cx - r, cy - r, 2 * r, 2 * r, fill=1, stroke=1)
    elif name == "triangle":
        p = c.beginPath(); p.moveTo(cx - r, cy + r * 0.8); p.lineTo(cx + r, cy + r * 0.8); p.lineTo(cx, cy - r); p.close(); c.drawPath(p, fill=1, stroke=1)
    elif name == "diamond":
        p = c.beginPath(); p.moveTo(cx, cy + r); p.lineTo(cx + r, cy); p.lineTo(cx, cy - r); p.lineTo(cx - r, cy); p.close(); c.drawPath(p, fill=1, stroke=1)
    elif name == "heart":
        c.circle(cx - r * 0.45, cy + r * 0.25, r * 0.5, fill=1, stroke=0); c.circle(cx + r * 0.45, cy + r * 0.25, r * 0.5, fill=1, stroke=0)
        p = c.beginPath(); p.moveTo(cx - r * 0.93, cy + r * 0.1); p.lineTo(cx, cy - r); p.lineTo(cx + r * 0.93, cy + r * 0.1); p.close(); c.drawPath(p, fill=1, stroke=0)

def mobile(it):
    global y
    arms = it.get("arms", [["circle"], ["triangle"]]); r = 3.8 * mm; gap = 2.4 * r + 1 * mm
    depth = max(len(a) for a in arms); h = 22 * mm + depth * gap + 14 * mm; need(h)
    cx = M + 55 * mm; top = y - 2 * mm
    c.setFillColor(colors.white); c.setStrokeColor(colors.black); c.setLineWidth(1)
    c.circle(cx, top - 5 * mm, 5 * mm, fill=1, stroke=1)
    c.setFillColor(colors.black); c.setFont("Helvetica-Bold", 12); c.drawCentredString(cx, top - 6.6 * mm, str(it.get("total", "")))
    c.line(cx, top - 10 * mm, cx, top - 15 * mm)
    span = 28 * mm * max(1, len(arms) - 1); x0 = cx - span / 2
    c.setLineWidth(2); c.line(x0 - 4 * mm, top - 15 * mm, x0 + span + 4 * mm, top - 15 * mm); c.setLineWidth(1)
    for i, arm in enumerate(arms):
        ax = x0 + (span / max(1, len(arms) - 1)) * i if len(arms) > 1 else cx
        c.setStrokeColor(colors.black); c.line(ax, top - 15 * mm, ax, top - 15 * mm - len(arm) * gap)
        for j, shp in enumerate(arm):
            shape(shp, ax, top - 15 * mm - (j + 0.6) * gap, r)
    # answer boxes, one per distinct shape
    kinds = []
    for a in arms:
        for shp in a:
            if shp not in kinds: kinds.append(shp)
    bx = M + 110 * mm; by = top - 14 * mm
    for k in kinds:
        shape(k, bx, by, r); c.setFillColor(colors.black); c.setFont("Helvetica-Bold", 13); c.drawString(bx + 6 * mm, by - 2 * mm, "=")
        c.setStrokeColor(colors.black); c.rect(bx + 11 * mm, by - 4.5 * mm, 14 * mm, 9 * mm); by -= 13 * mm
    y -= h

def block_height(it):
    """Height a visual item needs, so its question and picture stay on the same page."""
    k = it.get("kind", "answer")
    if k == "share":
        ps = it.get("size", 8) * mm; pr = max(1, int((W - 2 * M - 8 * mm) // (ps + 3 * mm)))
        return math.ceil(it.get("count", 12) / pr) * (ps + 4 * mm) + (46 if it.get("group_picture") == "child" else 34) * mm + 22 * mm
    if k == "race_track": return 90 * mm
    if k == "objects":
        ps = it.get("size", 11) * mm; pr = max(1, int((W - 2 * M - 8 * mm) // (ps + 3 * mm)))
        return math.ceil(it.get("count", 6) / pr) * (ps + 4 * mm) + 20 * mm
    if k == "number_track": return 45 * mm
    if k == "mobile": return 55 * mm
    if k == "draw": return it.get("lines", 4) * 9 * mm + 20 * mm
    return 20 * mm

def share(it):
    global y
    gp0 = it.get("group_picture", "plate")
    pile_s = it.get("size", 8) * mm; per_row = max(1, int((W - 2 * M - 8 * mm) // (pile_s + 3 * mm)))
    gh0 = 46 * mm if gp0 == "child" else 34 * mm
    need(math.ceil(it.get("count", 12) / per_row) * (pile_s + 4 * mm) + gh0 + 10 * mm)
    objects({"count": it.get("count", 12), "picture": it.get("picture", "wheel"), "size": it.get("size", 8), "colour": it.get("colour")})
    g = it.get("groups", 3); gw = (W - 2 * M - 6 * mm - (g - 1) * 4 * mm) / g
    gh = 46 * mm if it.get("group_picture") == "child" else 34 * mm; need(gh + 4 * mm)
    for k in range(g):
        x = M + 4 * mm + k * (gw + 4 * mm)
        c.setFillColor(T["soft"]); c.setStrokeColor(T["accent"]); c.setLineWidth(1.2); c.roundRect(x, y - gh, gw, gh, 3 * mm, fill=1, stroke=1)
        gp = it.get("group_picture", "plate"); names = it.get("names", [])
        if gp == "car": pic_car(x + gw / 2 - 11 * mm, y - gh + 2 * mm, 22 * mm, col(["red", "blue", "green", "purple", "orange"][k % 5]))
        elif gp == "car_body": pic_car_body(x + gw / 2 - 15 * mm, y - gh + 3 * mm, 30 * mm, col(["red", "blue", "green", "purple", "orange"][k % 5]))
        elif gp == "child":   # a child's face at the top, their plate below
            pic_child(x + gw / 2 - 9 * mm, y - 20 * mm, 18 * mm, k=k)
            pic_plate(x + gw / 2 - 16 * mm, y - gh + 3 * mm, 32 * mm)
        else: pic(gp, x + gw / 2 - 11 * mm, y - gh + 3 * mm, 22 * mm)
        if k < len(names):
            c.setFillColor(T["dark"]); c.setFont("Helvetica-Bold", 10); c.drawString(x + 3 * mm, y - 5 * mm, names[k])
    y -= gh + 6 * mm

n = 0
for si, sec in enumerate(plan.get("sections", [])):
    first = (sec.get("items") or [{}])[0]
    need(block_height(first) + 22 * mm)   # keep the section header with its first question
    y -= 2 * mm
    band = 9 * mm
    c.setFillColor(T["accent"] if si % 2 else T["main"]); c.roundRect(M, y - band, W - 2 * M, band, 2 * mm, fill=1, stroke=0)
    c.setFillColor(colors.white); c.setFont("Helvetica-Bold", 13); c.drawString(M + 4 * mm, y - 6.3 * mm, sec["skill"])
    if sec.get("icon"): pic(sec["icon"], W - M - 12 * mm, y - band + 1 * mm, 7 * mm, colors.white if sec["icon"] in ("car", "brick") else None)
    y -= band + 3 * mm
    if sec.get("why"): text(sec["why"], 9, colour=T["dark"], gap=5)
    for it in sec.get("items", []):
        n += 1
        k = it.get("kind", "answer")
        need(block_height(it))
        c.setFillColor(T["main"]); c.circle(M + 3.5 * mm, y - 3.2 * mm, 3.2 * mm, fill=1, stroke=0)
        c.setFillColor(colors.white); c.setFont("Helvetica-Bold", 9); c.drawCentredString(M + 3.5 * mm, y - 4.4 * mm, str(n))
        text(it["q"], 12, indent=9 * mm, gap=4)
        if k == "answer":
            need(10 * mm); c.setStrokeColor(colors.black); c.line(M + 10 * mm, y - 6 * mm, M + 70 * mm, y - 6 * mm); y -= 10 * mm
        elif k == "write":
            for _ in range(it.get("lines", 2)):
                need(12 * mm); c.setStrokeColor(colors.HexColor("#9aa0a6")); c.setDash(2, 2); c.line(M + 6 * mm, y - 5 * mm, W - M, y - 5 * mm); c.setDash()
                c.setStrokeColor(colors.black); c.line(M + 6 * mm, y - 10 * mm, W - M, y - 10 * mm); y -= 12 * mm
        elif k == "draw":
            h = it.get("lines", 4) * 9 * mm; need(h + 4 * mm)
            c.setStrokeColor(T["accent"]); c.setLineWidth(1.2); c.roundRect(M + 6 * mm, y - h, W - 2 * M - 6 * mm, h, 3 * mm); c.setLineWidth(1); y -= h + 5 * mm
        elif k == "number_track":
            number_track(it.get("from", 0), it.get("to", 20), it.get("car_at"))
        elif k == "race_track":
            race_track(it.get("from", 0), it.get("to", 20), it.get("car_at"))
        elif k == "ten_frame":
            need(24 * mm); cw = 10 * mm
            for f in range(2):
                for r in range(2):
                    for cc in range(5):
                        c.setFillColor(colors.white); c.setStrokeColor(T["dark"]); c.rect(M + 8 * mm + f * 58 * mm + cc * cw, y - (r + 1) * cw, cw, cw, fill=1, stroke=1)
            y -= 25 * mm
        elif k == "objects":
            objects(it)
        elif k == "share":
            share(it)
        elif k == "mobile":
            mobile(it)
        elif k == "tick_boxes":
            need(10 * mm); x = M + 10 * mm
            for b in it.get("boxes", []):
                c.setStrokeColor(T["dark"]); c.rect(x, y - 6 * mm, 5 * mm, 5 * mm); c.setFont("Helvetica", 10); c.setFillColor(colors.black); c.drawString(x + 7 * mm, y - 5 * mm, b)
                x += 9 * mm + c.stringWidth(b, "Helvetica", 10) + 6 * mm
            y -= 10 * mm
if plan.get("game"):
    need(30 * mm); y -= 2 * mm
    gh = 6 * mm + 14 * len(wrap(plan["game"], "Helvetica", 11, W - 2 * M - 40 * mm))
    gh = max(gh, 24 * mm)
    c.setFillColor(T["soft"]); c.setStrokeColor(T["main"]); c.setLineWidth(1.5); c.roundRect(M, y - gh, W - 2 * M, gh, 4 * mm, fill=1, stroke=1)
    c.setFillColor(T["main"]); c.setFont("Helvetica-Bold", 13); c.drawString(M + 5 * mm, y - 7 * mm, "Game of the week")
    yy = y - 13 * mm
    for ln in wrap(plan["game"], "Helvetica", 11, W - 2 * M - 40 * mm):
        c.setFillColor(colors.black); c.setFont("Helvetica", 11); c.drawString(M + 5 * mm, yy, ln); yy -= 14
    for i in range(2): pic_brick(W - M - 30 * mm + i * 12 * mm, y - gh + 5 * mm, 10 * mm, col(["red", "blue"][i]))
    y -= gh + 4 * mm
c.save()
print("ok", out)
