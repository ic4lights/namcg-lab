#!/usr/bin/env python3
"""Diagnostic for proposal 353: why the long E3a probe string does not probe.

cert_353_r1.py shortens the probe for edit E3a from
    "with the internal and tangent bases identified"
to
    "After condensation, with the internal"
and explains the shortening as a pdftotext artefact: page furniture is
interleaved into the extracted text where the line breaks at a page boundary.
That explanation is a claim, so this script tests it. It re-runs the
certificate with keep=True and no probes, extracts the PDF text with
pdftotext -layout, and prints the raw window around "After condensation" so
the gatekeeper can see what pdftotext actually emits, plus the span from the
needle to the word "identified".

stdout is reconfigured because the extracted text contains characters that the
Windows console code page cannot encode.

Run under the execution cap, from the repository root:
    python -I scripts/run_capped.py --timeout 580 -- python -I proposals/353-composite-metric-definition-coherence/diag_353_r1_probe.py
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import payload_kit as pk  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))

SPLICED = [
    "chapters/ch01-geometrogenesis.tex",
    "chapters/ch02-preliminaries.tex",
    "chapters/ch03-matrix-action.tex",
    "figs/fig02-derivation-spine.tex",
    "frontmatter/notation.tex",
]

NEEDLE = "After condensation"
LONG = "with the internal and tangent bases identified"


def purge(path):
    for _ in range(6):
        if not os.path.exists(path):
            return True
        try:
            shutil.rmtree(path)
            return True
        except PermissionError:
            for root, dirs, _f in os.walk(path):
                for d in dirs:
                    try:
                        os.chmod(os.path.join(root, d), 0o600)
                    except OSError:
                        pass
    return not os.path.exists(path)


def main():
    repl = {}
    for rp in SPLICED:
        with open(os.path.join(HERE, rp.replace("/", "__") + ".spliced.tex"), "rb") as fh:
            repl[rp] = fh.read()
    scratch = os.path.join(tempfile.gettempdir(), "namcg353-probe-diag")
    try:
        ok, lines = pk.compile_cert(scratch, repl, probes=(), fail_pt=2.0,
                                    tag="cert353diag", keep=True)
        print("compile ok=%s" % ok)
        print("log line: %s" % [l for l in lines if l.startswith("sequence")])
        D = os.path.join(scratch, "cert353diag-src")
        pdf = os.path.join(D, "namcg-book7.pdf")
        print("pdf exists:", os.path.exists(pdf),
              os.path.getsize(pdf) if os.path.exists(pdf) else 0)
        txt = os.path.join(scratch, "book.txt")
        r = subprocess.run(["pdftotext", "-layout", pdf, txt],
                           capture_output=True, text=True)
        print("pdftotext rc=%d %s" % (r.returncode, r.stderr.strip()[:200]))
        if not os.path.exists(txt):
            print("DIAG: no text layer; probe test inconclusive")
            return 1
        with open(txt, "rb") as fh:
            raw = fh.read().decode("utf-8", "replace")
        flat = re.sub(r"\s+", " ", raw)
        i = flat.find(NEEDLE)
        print("--- window in pdftotext -layout output (whitespace flattened) ---")
        print(repr(flat[max(0, i - 140):i + 300]) if i >= 0 else "NEEDLE NOT FOUND")
        print("--- span from NEEDLE to the next 'identified' ---")
        m = re.search(re.escape(NEEDLE) + r".{0,400}?identified", flat, re.S)
        print(repr(m.group(0)) if m else "no span found")
        print("--- probe membership ---")
        print("long probe  in PDF text (raw):", LONG in raw)
        print("long probe  in PDF text (flat):", LONG in flat)
        print("short probe in PDF text (flat):",
              "After condensation, with the internal" in flat)
        src = repl["chapters/ch02-preliminaries.tex"].decode("utf-8")
        print("long probe  in spliced SOURCE (flat):",
              LONG in re.sub(r"\s+", " ", src))
        return 0
    finally:
        print("scratch removed:", purge(scratch))


if __name__ == "__main__":
    sys.exit(main())