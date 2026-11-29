#!/usr/bin/env python3
"""Scan a pdflatex log (argv[1]) the way scripts/build_check.py does: undefined /
multiply-defined references and Overfull hbox widths (fail threshold 2pt).
Also reports overfull boxes whose source lines fall in the payload line range of appH
(argv[2:4] = first,last line, optional)."""
import re
import sys

log = open(sys.argv[1], encoding="latin-1").read()
undef = re.findall(r"(?:Reference|Citation) `[^']+' on page \d+ undefined", log)
mult = re.findall(r"multiply[- ]defined", log)
over = re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\) (?:in paragraph|detected) at lines? (\d+)", log)
# self-test of the overfull regex (positive control)
assert re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\)", "Overfull \\hbox (3.5pt too wide) in paragraph") == ["3.5"]
widths = [float(w) for w, _ in over]
print("undefined refs/cites:", len(undef))
print("multiply defined:", len(mult))
print("overfull hbox count:", len(widths), "max: %.2fpt" % (max(widths) if widths else 0.0))
print("overfull > 2pt:", [w for w in widths if w > 2.0])
for w, ln in over:
    print("  box %.2fpt at line %s" % (float(w), ln))
pages = re.findall(r"Output written on .*?\((\d+) pages", log)
print("pages:", pages[-1] if pages else "?")
