"""Proposal 354 r1 out-of-repo compile certificate.

Builds a throwaway copy of the book OUTSIDE the repository with the spliced
ch17 candidate in place of chapters/ch17-agenda.tex, and reports the log scan
the same way scripts/build_check.py does. The repository is not modified.

Run from the repo root:
    python scripts/run_capped.py --timeout 590 -- python -I proposals/354-ch17-self-description-accuracy/cert_354_r1.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import payload_kit as pk  # noqa: E402

SCRATCH = os.path.join(os.environ.get("TEMP", "C:/Windows/Temp"), "namcg354-r1-cert")
assert not os.path.normcase(SCRATCH).startswith(os.path.normcase(ROOT)), "scratch inside repo"

with open(os.path.join(HERE, "ch17-spliced-r1.tex"), "rb") as f:
    cand = f.read()

ok, lines = pk.compile_cert(
    SCRATCH,
    {"chapters/ch17-agenda.tex": cand},
    probes=("None of the appendices named above",
            "is fixed in the book, and a scaling"),
    fail_pt=2.0,
    tag="cert354r1",
)

print()
print("CERT OK =", ok)
with open(os.path.join(HERE, "output_cert_354_r1.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\nCERT OK = %s\n" % ok)
sys.exit(0 if ok else 1)