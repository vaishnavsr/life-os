"""Compass Assistant: render rubric records into one PDF per learning task.

Usage: python3 make_rubric_pdfs.py <dump.txt> <out_dir> "<Child name (class)>" "<School>" "<date copied>" [<year>]
<dump.txt> is the text written by scripts/extract_rubric.js (compassDumpAsText).
Writes one landscape PDF per task, with the assessed cell highlighted, plus _summary.json.
"""
import re, sys, os, json
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.units import mm

src, outdir, child, school, captured = sys.argv[1:6]
year = sys.argv[6] if len(sys.argv) > 6 else re.search(r"(20\d\d)", captured).group(1)
os.makedirs(outdir, exist_ok=True)
text = open(src, encoding="utf-8").read()

tasks = []
for block in text.split("@@TASK ")[1:]:
    lines = block.strip().split("\n")
    tid, name = lines[0].split(" :: ", 1)
    t = {"id": tid.strip(), "name": name.strip(), "levels": [], "comment": "", "criteria": []}
    for ln in lines[1:]:
        if ln.startswith("@@LEVELS"):
            t["levels"] = [x.strip() for x in ln[len("@@LEVELS"):].split("~")]
        elif ln.startswith("@@COMMENT"):
            t["comment"] = ln[len("@@COMMENT"):].strip()
        elif ln.startswith("@@CRIT"):
            t["criteria"].append({"c": ln[len("@@CRIT"):].strip(), "cells": []})
        elif ln.startswith("[") and t["criteria"]:
            sel = ln.startswith("[X]")
            col, _, desc = ln[4:].partition("~")
            t["criteria"][-1]["cells"].append({"col": col.strip(), "d": desc.strip(), "sel": sel})
    tasks.append(t)

ss = getSampleStyleSheet()
small = ParagraphStyle("s", parent=ss["Normal"], fontSize=8, leading=10)
smallb = ParagraphStyle("sb", parent=small, fontName="Helvetica-Bold")
hdr = ParagraphStyle("h", parent=ss["Normal"], fontSize=8.5, leading=10, fontName="Helvetica-Bold", textColor=colors.white)
GREEN = colors.HexColor("#cfe8b4")

def short_name(n):
    n = n.replace("Continuous Reporting - ", "").replace("  ", " ")
    m = re.search(r"Term (\d)", n)
    term = f"T{m.group(1)}" if m else ("S2" if "Semester 2" in n else "")
    rest = re.sub(r"^(Prep|Foundation)\s*-\s*", "", n)
    rest = re.sub(r"Term \d\s*-\s*", "", rest).replace("STEAM - Semester 2", "STEAM").strip(" -")
    rest = re.sub(r"[^\w .()\-]", "", rest).strip()
    rest = rest.replace("/", "-")
    return term, rest

summary = []
for t in tasks:
    term, rest = short_name(t["name"])
    fname = f"{year} - {term} - {rest} - Rubric.pdf" if term else f"{year} - {rest} - Rubric.pdf"
    path = os.path.join(outdir, fname)
    doc = SimpleDocTemplate(path, pagesize=landscape(A4), leftMargin=12*mm, rightMargin=12*mm, topMargin=12*mm, bottomMargin=12*mm,
                            title=t["name"], author="Compass Assistant (Life OS)")
    story = [Paragraph(t["name"], ss["Title"]),
             Paragraph(f"{child} · {school} · Copied from Compass on {captured} (task id {t['id']}). Highlighted cell = the teacher's assessment.", small),
             Spacer(1, 4*mm)]
    if t["comment"]:
        story += [Paragraph(t["comment"], smallb), Spacer(1, 3*mm)]
    data = [[Paragraph("Criteria", hdr)] + [Paragraph(l, hdr) for l in t["levels"]]]
    styles = [("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#3b4a5a")),
              ("GRID", (0, 0), (-1, -1), 0.4, colors.grey), ("VALIGN", (0, 0), (-1, -1), "TOP")]
    picked = []
    for r, cr in enumerate(t["criteria"], start=1):
        row = [Paragraph(cr["c"], smallb)]
        for ci, cell in enumerate(cr["cells"], start=1):
            row.append(Paragraph(cell["d"] or "", small))
            if cell["sel"]:
                styles.append(("BACKGROUND", (ci, r), (ci, r), GREEN))
                picked.append((cr["c"], cell["col"], ci - 1, len(cr["cells"]) - 1))
        data.append(row)
    w = (landscape(A4)[0] - 24*mm)
    colw = [w*0.2] + [w*0.8/len(t["levels"])]*len(t["levels"])
    tbl = Table(data, colWidths=colw, repeatRows=1)
    tbl.setStyle(TableStyle(styles))
    story.append(tbl)
    if not picked:
        story += [Spacer(1, 3*mm), Paragraph("No result was recorded in Compass for this task.", smallb)]
    doc.build(story)
    summary.append({"file": fname, "name": t["name"], "picked": picked, "comment": t["comment"]})

json.dump(summary, open(os.path.join(outdir, "_summary.json"), "w"), indent=1)
print(len(tasks), "PDFs")
