"""Learning Coach: make a printable weekly practice sheet (A4 PDF) from a JSON plan.

Usage: python3 make_practice_sheet.py plan.json out.pdf

plan.json:
{
  "child": "Sam", "week_of": "Mon 2 Feb 2027", "title": "This week's practice",
  "note": "About 10 minutes a day. Unofficial practice, not a school assessment.",
  "sections": [
    {"skill": "Counting on", "why": "Start at the bigger number.",
     "items": [
       {"q": "Start at 7. Jump 3 more. Where do you land?", "kind": "number_track", "from": 0, "to": 20},
       {"q": "8 + 2 = ____", "kind": "answer"},
       {"q": "Draw 12 dots shared between 3 plates.", "kind": "draw", "lines": 4},
       {"q": "Write a sentence about your favourite car.", "kind": "write", "lines": 2}
     ]}
  ],
  "game": "Play Snakes and Ladders: say your square, then count up."
}
kind: answer (a short line), write (ruled lines), draw (a box), number_track (numbered boxes), ten_frame (two empty ten frames).
"""
import json, sys
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

plan = json.load(open(sys.argv[1], encoding="utf-8"))
out = sys.argv[2]
W, H = A4
M = 15 * mm
c = canvas.Canvas(out, pagesize=A4)
c.setTitle(f"{plan.get('title', 'Practice')} – {plan.get('child', '')} – {plan.get('week_of', '')}")
y = H - M

def need(h):
    global y
    if y - h < M:
        c.showPage(); y = H - M

def text(s, size=11, bold=False, indent=0, gap=5):
    global y
    font = "Helvetica-Bold" if bold else "Helvetica"
    words, line = s.split(), ""
    maxw = W - 2 * M - indent
    lines = []
    for w in words:
        t = (line + " " + w).strip()
        if c.stringWidth(t, font, size) > maxw:
            lines.append(line); line = w
        else:
            line = t
    if line: lines.append(line)
    for ln in lines:
        need(size + gap)
        c.setFont(font, size); c.drawString(M + indent, y - size, ln); y -= size + 3
    y -= gap - 3

text(plan.get("title", "This week's practice"), 18, True, gap=4)
text(f"{plan.get('child', '')}    Week of {plan.get('week_of', '')}    Date done: ____________", 11)
if plan.get("note"): text(plan["note"], 9)
n = 0
for sec in plan.get("sections", []):
    y -= 4
    text(sec["skill"], 14, True, gap=3)
    if sec.get("why"): text(sec["why"], 9, gap=6)
    for it in sec.get("items", []):
        n += 1
        text(f"{n}. {it['q']}", 12, indent=4, gap=4)
        k = it.get("kind", "answer")
        if k == "answer":
            need(10 * mm); c.line(M + 10 * mm, y - 6 * mm, M + 70 * mm, y - 6 * mm); y -= 10 * mm
        elif k == "write":
            for _ in range(it.get("lines", 2)):
                need(11 * mm); c.setDash(2, 2); c.line(M + 6 * mm, y - 5 * mm, W - M, y - 5 * mm); c.setDash()
                c.line(M + 6 * mm, y - 10 * mm, W - M, y - 10 * mm); y -= 12 * mm
        elif k == "draw":
            h = it.get("lines", 4) * 9 * mm; need(h + 4 * mm)
            c.rect(M + 6 * mm, y - h, W - 2 * M - 6 * mm, h); y -= h + 5 * mm
        elif k == "number_track":
            a, b = it.get("from", 0), it.get("to", 20)
            cells = b - a + 1; cw = min(9 * mm, (W - 2 * M - 6 * mm) / cells)
            need(14 * mm)
            for i in range(cells):
                x = M + 6 * mm + i * cw
                c.rect(x, y - 9 * mm, cw, 9 * mm); c.setFont("Helvetica", 8); c.drawCentredString(x + cw / 2, y - 6 * mm, str(a + i))
            y -= 14 * mm
        elif k == "ten_frame":
            need(22 * mm); cw = 10 * mm
            for f in range(2):
                for r in range(2):
                    for col in range(5):
                        c.rect(M + 6 * mm + f * 58 * mm + col * cw, y - (r + 1) * cw, cw, cw)
            y -= 24 * mm
if plan.get("game"):
    y -= 4; text("Game of the week", 14, True, gap=3); text(plan["game"], 11)
c.save()
print("ok", out)
