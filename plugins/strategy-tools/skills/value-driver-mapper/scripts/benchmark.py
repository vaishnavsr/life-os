#!/usr/bin/env python3
"""Work out the history-and-peers benchmark from an outline's "benchmark" block.

Usage: benchmark.py outline.json [--md out.md]

For each metric: the company's latest year against the average of its earlier years
(improving, flat or worse), the peer median for the same year (at least two peers),
the gap to that median, the quadrant, and how many peers are improving or slipping.
Changes within 1% count as flat or level. Prints a Markdown table and one line per
metric; --md also saves it. The judgement (what the quadrant means for this company,
and whether the peers are truly comparable) is the skill's job, not this script's.
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from vdt_outline import load, assess_metric, benchmark_problems, metric_text  # noqa: E402

WORD = {1: "improving", 0: "flat", -1: "worse"}
POS = {1: "ahead of", 0: "level with", -1: "behind"}


def pct(x):
    """Signed percentage; one decimal place for small changes so they don't read as 0%."""
    return f"{x:+.1%}" if abs(x) < 0.1 else f"{x:+.0%}"


def fmt(v):
    if v is None:
        return "n/a"
    if abs(v) >= 100:
        return f"{v:,.0f}"
    if abs(v) >= 10:
        return f"{v:,.1f}"
    return f"{v:,.2f}"


def report(outline):
    b = outline.get("benchmark") or {}
    company = outline.get("company", "Company")
    lines = []
    if b.get("not_possible"):
        lines.append(f"Benchmark not possible: {b['not_possible']}")
        if b.get("sources_tried"):
            lines.append("Sources tried: " + "; ".join(b["sources_tried"]))
        return "\n".join(lines), []
    peers = ", ".join(p["name"] for p in b.get("peers", []))
    lines.append(f"Benchmark for {company}, {b.get('period', '')}, against {peers}.")
    lines.append("")
    lines.append("| Metric | " + company + " by year | Against its history | Peer median (year, n) | Against peers | Quadrant |")
    lines.append("|---|---|---|---|---|---|")
    results = []
    for m in b.get("metrics", []):
        r = assess_metric(m)
        results.append(r)
        h = r["history"]
        series = " / ".join(f"{f['year']}: {metric_text(float(f['value']), m.get('unit'))}" for f in sorted(m.get("company", []), key=lambda f: str(f["year"])))
        hist = f"{WORD[h['dir']]} ({pct(h['change'])} vs earlier years)" if h else "n/a"
        med = f"{metric_text(r['peer_median'], m.get('unit'))} ({r['peer_year']}, {r['peer_n']})" if r["peer_n"] else "n/a"
        pos = f"{POS[r['position']]} ({pct(r['gap'])})" if r["position"] is not None else "n/a"
        lines.append(f"| {r['label']} ({r['unit']}, {r['better']} is better) | {series} | {hist} | {med} | {pos} | {r['quadrant'] or 'not enough data'} |")
    lines.append("")
    for r in results:
        if r["peer_trends"]:
            up = [n for n, d in r["peer_trends"].items() if d > 0]
            down = [n for n, d in r["peer_trends"].items() if d < 0]
            lines.append(f"- {r['label']}: peers improving: {', '.join(up) or 'none'}; peers slipping: {', '.join(down) or 'none'}.")
    if b.get("partial"):
        lines.append(f"- Partial: {b['partial']}")
    return "\n".join(lines), results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("outline")
    ap.add_argument("--md")
    a = ap.parse_args()
    o = load(a.outline)
    text, _ = report(o)
    print(text)
    probs = benchmark_problems(o)
    if probs:
        print("\nBenchmark problems:")
        for p in probs:
            print("-", p)
    if a.md:
        Path(a.md).write_text(text + "\n", encoding="utf-8")
        print("\nwrote", a.md)
    return 1 if probs else 0


if __name__ == "__main__":
    sys.exit(main())
