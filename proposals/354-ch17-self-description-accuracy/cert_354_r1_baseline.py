"""Proposal 354 r1 BASELINE compile certificate: the same out-of-repo harness
run on the UNMODIFIED chapters/ch17-agenda.tex, so the candidate certificate
can be differenced against it rather than against a figure quoted from a report.

Run from the repo root:
    python scripts/run_capped.py --timeout 590 -- python -I proposals/354-ch17-self-description-accuracy/cert_354_r1_baseline.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import payload_kit as pk  # noqa: E402

SCRATCH = os.path.join(os.environ.get("TEMP", "C:/Windows/Temp"), "namcg354-r1-base")
assert not os.path.normcase(SCRATCH).startswith(os.path.normcase(ROOT)), "scratch inside repo"

pre = pk.read("chapters/ch17-agenda.tex")

ok, lines = pk.compile_cert(
    SCRATCH,
    {"chapters/ch17-agenda.tex": pre},
    probes=("None of the appendices",
            "both appear in this manuscript"),
    fail_pt=2.0,
    tag="cert354base",
)

print()
print("BASELINE CERT OK =", ok)
with open(os.path.join(HERE, "output_cert_354_r1_baseline.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\nBASELINE CERT OK = %s\n" % ok)
sys.exit(0 if ok else 1)