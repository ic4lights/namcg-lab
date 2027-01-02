"""One-shot patch for gs_sites_complete_354_r2.py before its first run.

Three quote anchors were mis-transcribed by me (the line number was right, the
quoted phrase belonged to an adjacent line). Because quote() asserts an exact
substring, each would have raised a FAIL rather than passing silently - which is the
teeth working - but the record should not carry them. Fixed here.

Same class of defect as review-r1.md MAJOR-1's own quote anchors, which is why this
patch exists before the first run rather than after a FAIL.

Asserts every anchor occurs exactly once; a second run raises. Writes nothing
outside this proposal folder.
"""
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))
tgt = os.path.join(HERE, "gs_sites_complete_354_r2.py")
s = io.open(tgt, encoding="utf-8", newline="").read()
before = s

EDITS = [
    # appE: "The numerical coincidence" is on L272, not L273; L273 carries the
    # coincidence itself and "may be recorded after".
    ('quote(APPE, 273, r"The numerical coincidence")\n'
     'quote(APPE, 274, r"\\(\\Delta k\\) is computed, not used to fix \\(g_s\\).")',
     'quote(APPE, 272, r"The numerical coincidence")\n'
     'quote(APPE, 273, r"\\(cH_0/2\\pi\\sim g_\\dagger\\) may be recorded after")\n'
     'quote(APPE, 274, r"\\(\\Delta k\\) is computed, not used to fix \\(g_s\\).")'),
    # ch17: L594 carries "\(g_s\) with \(g_\dagger\) inside the replica calculation is";
    # L595 carries "not allowed; compare ..."; L596 carries "only after ...".
    ('quote(CH17, 594, r"not allowed; compare \\(\\kappa_{\\mathrm{IR}}\\) to \\(g_\\dagger\\)")\n'
     'quote(CH17, 595, r"only after the source-dependent gap and response are calculated.")',
     'quote(CH17, 592, r"Refitting \\(\\alpha\\), \\(r_s\\), or")\n'
     'quote(CH17, 594, r"\\(g_s\\) with \\(g_\\dagger\\) inside the replica calculation is")\n'
     'quote(CH17, 595, r"not allowed; compare \\(\\kappa_{\\mathrm{IR}}\\) to \\(g_\\dagger\\)")\n'
     'quote(CH17, 596, r"only after the source-dependent gap and response are calculated.")'),
    ('p("  => ch17 L593-L596, INSIDE the very Problem H criterion paragraph that F-24 sits")',
     'p("  => ch17 L592-L596, INSIDE the very Problem H criterion paragraph that F-24 sits")'),
]

for old, new in EDITS:
    n = s.count(old)
    assert n == 1, "anchor count %d for %r" % (n, old[:60])
    s = s.replace(old, new)

assert s != before, "no change applied"
io.open(tgt, "w", encoding="utf-8", newline="").write(s)
print("PATCH APPLIED to gs_sites_complete_354_r2.py (%d edits)" % len(EDITS))