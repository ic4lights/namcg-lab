"""cert_352_r1.py -- out-of-repo compile certificate for the 352 round-1 splice.

Creates its own scratch tree with tempfile.mkdtemp() (outside the repository by
construction; payload_kit.compile_cert asserts this), runs the four-pass
pdflatex/bibtex sequence on a COPY of the tree with the spliced appH written over
the original, scans the log, probes the PDF text, and removes the tree.

Nothing is written inside the repository except this script's own stdout, which
the caller redirects.
"""
import os
import sys
import tempfile

sys.path.insert(0, os.path.join("scripts"))
import payload_kit as pk

HERE = os.path.join("proposals", "352-composition-convention-clause")
spliced = open(os.path.join(HERE, "appH-spliced-r1.tex"), "rb").read()

scratch = tempfile.mkdtemp(prefix="namcg352cert_")
print("scratch (outside repo): %s" % scratch)
print("repo root            : %s" % pk.ROOT)
assert not os.path.normcase(scratch).startswith(os.path.normcase(pk.ROOT))

PROBES = ["does not make the composition pointwise",
          "is a Fourier multiplier because",
          "standard symbol is"]

ok, lines = pk.compile_cert(scratch, {"chapters/appH-microscopic-proofs.tex": spliced},
                            probes=PROBES, fail_pt=2.0, tag="c352")
print("")
print("CERT_352_R1: %s" % ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)