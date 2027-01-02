"""cert_352_r2.py -- out-of-repo compile certificate for the 352 ROUND-2 splice.

Two modes, so that the baseline artifact MINOR-5 asks for ships with the pack
instead of having to be re-derived by the next reader:

    python -I proposals/352-composition-convention-clause/cert_352_r2.py            # splice
    python -I proposals/352-composition-convention-clause/cert_352_r2.py baseline   # no splice

The baseline mode passes an EMPTY replacements dict, so payload_kit.compile_cert
compiles the unmodified tree with the same machinery, the same fail_pt = 2.0 and
the same log scan.  Comparing the two outputs is what licenses the claim that the
splice adds no Overfull hbox.  In baseline mode the git-diff leg has no control
(the kit only injects its trailing-space control when replacements is non-empty),
and that is reported rather than hidden.

Creates its own scratch tree with tempfile.mkdtemp() (outside the repository by
construction; payload_kit.compile_cert asserts this), runs the four-pass
pdflatex/bibtex sequence on a COPY of the tree with the spliced appH written over
the original, scans the log, probes the PDF text, and removes the tree.

Nothing is written inside the repository except this script's own stdout, which
the caller redirects.

CONDITION CARRIED FROM THE ROUND-1 REVIEW, NOT DISCHARGED HERE: the integrator
must still run scripts/build_check.py against the real tree after integration.
The out-of-repo certificate cannot check the real tree, the real CRLF endings or
the tracked-PDF restore path.  See proposal-r2.md.
"""
import os
import re
import sys
import tempfile

sys.path.insert(0, os.path.join("scripts"))
import payload_kit as pk

HERE = os.path.join("proposals", "352-composition-convention-clause")
REL = "chapters/appH-microscopic-proofs.tex"

MODE = sys.argv[1] if len(sys.argv) > 1 else "splice"
assert MODE in ("splice", "baseline"), MODE

# Probes avoid hyphen-initial fragments: the kit flattens "-\n" but not "- ", and
# the payload writes "\(k\)-derivatives", which pdftotext keeps as "k-derivatives".
PROBES = ["does not have the pointwise symbol",
          "does not make the composition pointwise",
          "derivatives fall on",
          "is a Fourier multiplier because",
          "hence unbounded in",
          "standard symbol is"]

# Baseline mode compiles the UNMODIFIED tree, so the splice probes cannot be
# found there and the probe leg would be vacuously dead.  Instead the baseline
# probes for the phrase the splice REMOVES, which must be present before the
# splice and absent after it.  That makes the probe leg two-sided rather than
# skipped, and it is the same phrase the 351 review and the corpus scan count as
# 1 occurrence.
BASE_PROBES = ["every Moyal correction vanishes"]

scratch = tempfile.mkdtemp(prefix="namcg352cert2_")
print("mode                 : %s" % MODE)
print("scratch (outside repo): %s" % scratch)
print("repo root            : %s" % pk.ROOT)
assert not os.path.normcase(scratch).startswith(os.path.normcase(pk.ROOT))

if MODE == "splice":
    spliced = open(os.path.join(HERE, "appH-spliced-r2.tex"), "rb").read()
    reps = {REL: spliced}
    print("spliced file        : %d B" % len(spliced))
else:
    reps = {}
    print("spliced file        : NONE (unmodified tree)")

probes = PROBES if MODE == "splice" else BASE_PROBES
print("probes               : %s" % (probes,))
ok, lines = pk.compile_cert(scratch, reps, probes=probes, fail_pt=2.0, tag="c352r2")

if MODE == "baseline":
    # two-sided control on the probe leg: the baseline phrase must be GONE from
    # the spliced bytes, so the same probe would read 0 there.
    spliced = open(os.path.join(HERE, "appH-spliced-r2.tex"), "rb").read()
    flat = re.sub(rb"\s+", b" ", spliced)
    for bp in BASE_PROBES:
        gone = flat.count(bp.encode()) == 0
        print("baseline probe %r absent from the spliced bytes: %s" % (bp, gone))
        ok = ok and gone

print("")
print("CERT_352_R2_%s: %s" % (MODE.upper(), "PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)