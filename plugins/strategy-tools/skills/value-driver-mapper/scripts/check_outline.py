#!/usr/bin/env python3
"""Mechanical self-check of a value driver tree outline.

Usage: check_outline.py outline.json
Exit code 0 if clean, 1 if problems were found. The judgement checks (is it really a
VDT, are labels honest, are units right) are done by the skill, not by this script.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from vdt_outline import load, check

if len(sys.argv) != 2:
    raise SystemExit(__doc__)
problems = check(load(sys.argv[1]))
for p in problems:
    print("-", p)
print("clean" if not problems else f"{len(problems)} problem(s)")
sys.exit(1 if problems else 0)
