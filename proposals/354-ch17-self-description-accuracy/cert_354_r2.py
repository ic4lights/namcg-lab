"""Proposal 354 r2 out-of-repo compile certificate. READ-ONLY over the repo.

Round 2 changes no manuscript text, so the r1 certificate cannot in principle have
changed: it is a deterministic function of (PRE bytes, payload bytes), and
payload_identity_354_r2.py Part A re-derives POST from the live PRE and shows both
the PRE pin and the POST pin unchanged. This script re-runs the certificate anyway,
so that r2 is self-certifying rather than carrying r2's claim on r1's record.

It writes to a DIFFERENT scratch directory and a DIFFERENT output file from
cert_354_r1.py, so the r1 record is not overwritten.

Run from the repo root:
    python scripts/run_capped.py --timeout 590 -- python -I proposals/354-ch17-self-description-accuracy/cert_354_r2.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import payload_kit as pk  # noqa: E402

SCRATCH = os.path.join(os.environ.get("TEMP", "C:/Windows/Temp"), "namcg354-r2-cert")
assert not os.path.normcase(SCRATCH).startswith(os.path.normcase(ROOT)), "scratch inside repo"

with open(os.path.join(HERE, "ch17-spliced-r1.tex"), "rb") as f:
    cand = f.read()

ok, lines = pk.compile_cert(
    SCRATCH,
    {"chapters/ch17-agenda.tex": cand},
    probes=("None of the appendices named above",
            "is fixed in the book, and a scaling"),
    fail_pt=2.0,
    tag="cert354r2",
)

print()
print("CERT OK =", ok)
with open(os.path.join(HERE, "output_cert_354_r2.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\nCERT OK = %s\n" % ok)
sys.exit(0 if ok else 1)