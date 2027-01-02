"""One-shot patch for gs_scan2_354_r2.py: correct the SIX site set.

The appH MAJOR-1 site is the two-line sentence appH L11259-L11260. L11259 carries
"g_s" and the words "fixed to the empirical value"; L11260 carries the value
(g_dagger) and mentions no g_s, so it cannot appear in SCAN 1, whose predicate keys
on g_s. Listing L11260 as a separate required SCAN 1 hit was an artefact of my own
transcription of the review's line range, not a defect in the scan.

Asserts its anchor occurs exactly once; a second run raises instead of double-applying.
Writes nothing outside this proposal folder.
"""
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))
tgt = os.path.join(HERE, "gs_scan2_354_r2.py")
s = io.open(tgt, encoding="utf-8", newline="").read()
before = s

OLD = '''SIX = {("chapters/appD-empirical.tex", 20), ("chapters/appD-empirical.tex", 55),
       ("chapters/appD-empirical.tex", 65), ("chapters/appE-rar-bridge.tex", 184),
       ("chapters/ch13-cores-galaxies.tex", 281),
       ("chapters/appH-microscopic-proofs.tex", 11259),
       ("chapters/appH-microscopic-proofs.tex", 11260)}'''
NEW = '''# The six MAJOR-1 sites, keyed on the line that carries the symbol g_s.
# The appH site is ONE site quoted across two lines: L11259 carries "against SPARC
# with (g_s) fixed to the empirical value" and L11260 carries the value (g_dagger)
# and mentions no g_s, so it cannot appear in SCAN 1, whose predicate keys on g_s.
SIX = {("chapters/appD-empirical.tex", 20), ("chapters/appD-empirical.tex", 55),
       ("chapters/appD-empirical.tex", 65), ("chapters/appE-rar-bridge.tex", 184),
       ("chapters/ch13-cores-galaxies.tex", 281),
       ("chapters/appH-microscopic-proofs.tex", 11259)}'''
assert s.count(OLD) == 1, "SIX anchor count = %d" % s.count(OLD)
s = s.replace(OLD, NEW)

OLD2 = '''check(not missing, "all six MAJOR-1 sites appear in SCAN 1 (missing: %s)" % missing)'''
NEW2 = '''check(not missing, "all six MAJOR-1 sites appear in SCAN 1 (missing: %s)" % missing)
p("  note: the appH site is the two-line sentence L11259-L11260; L11260 carries the")
p("        value (g_dagger) and no g_s, so SCAN 1 keys on L11259 alone.")'''
assert s.count(OLD2) == 1, "check anchor count = %d" % s.count(OLD2)
s = s.replace(OLD2, NEW2)

assert s != before, "no change applied"
io.open(tgt, "w", encoding="utf-8", newline="").write(s)
print("PATCH APPLIED to gs_scan2_354_r2.py")