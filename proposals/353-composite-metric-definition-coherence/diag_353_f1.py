#!/usr/bin/env python3
"""Debug the F1 anchor: print the constructed anchor next to the live file line."""
import sys
sys.dont_write_bytecode = True
from pathlib import Path

HERE = Path(__file__).resolve().parent
import importlib.util
spec = importlib.util.spec_from_file_location("p5", str(HERE / "patch5_353_r1.py"))
p5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p5)

live = (HERE / "proposal-r1.md").read_bytes()
lines = live.split(b"\n")
target = [l for l in lines if b"condensate vacuum expectation value" in l and b"probe" not in l]
print("live line count:", len(target))
for l in target:
    print("LIVE  ", repr(l))
print("F1_OLD", repr(p5.F1_OLD.encode("utf-8")))
print("match:", p5.F1_OLD.encode("utf-8") in live)
if target:
    l = target[0]
    o = p5.F1_OLD.encode("utf-8")
    # find the longest common prefix
    n = 0
    while n < min(len(o), len(l)) and o[n] == l[n]:
        n += 1
    print("first divergence at byte", n)
    print("  anchor here:", repr(o[max(0, n - 40):n + 40]))
    print("  live   here:", repr(l[max(0, n - 40):n + 40]))