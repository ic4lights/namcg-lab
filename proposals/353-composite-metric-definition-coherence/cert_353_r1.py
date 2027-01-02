#!/usr/bin/env python3
"""Out-of-repo compile certificate for proposal 353, round 1.

Copies the manuscript sources to a scratch tree OUTSIDE the repository,
overlays the five spliced files produced by gen_payload_353_r1.py, runs
pdflatex; bibtex; pdflatex; pdflatex, scans the log for undefined and
multiply-defined references, for Overfull \\hbox wider than 2pt, and for the
prose probes that must appear in the PDF. Also runs the throwaway-repo
git diff --check with an injected trailing-space control that must fail.

Two notes on the probes.

(1) No probe carries a hyphen: the kit's line-break flattener can
    false-negative on one (item 142 note).
(2) E10 (frontmatter/notation.tex, the notation-table row for e^A_mu) has no
    PDF probe of its own. pdftotext does not reliably recover sub- and
    superscripted math inside a tabular cell, so a probe string would be
    testing the extractor rather than the payload. E10 is instead covered by
    the generator's byte-exact replace_once, by guard G5 on the row shape, by
    the compile itself (an unbalanced brace or a broken tabular fails rc), and
    by the Overfull scan (a cell that got too wide fails). The probe
    "condensate vacuum expectation value" is the untouched L14 of the same
    table and proves frontmatter/ is in the compiled document at all.

Run under the execution cap, from the repository root:
    python -I scripts/run_capped.py --timeout 580 -- python -I proposals/353-composite-metric-definition-coherence/cert_353_r1.py
"""
import os
import sys
import tempfile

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

# Prose that only the corrected text contains, plus the controls noted above.
PROBES = [
    # E1, ch01: the corrected composite-metric display and its pointer.
    "built from a non-degenerate condensate frame",
    # E3a, ch02: the internal/tangent identification clause. The longer form
    # "with the internal and tangent bases identified" does NOT probe clean.
    # MEASURED, not assumed. diag_353_r1_probe.py re-runs the certificate with
    # keep=True and dumps the pdftotext -layout window, which reads
    #   'After condensation, with the internal and tangent bases 2.3.
    #    Variation of the Einstein-Hilbert action 11 identified, one defines'
    # so pdftotext interleaves the running section head and the page number
    # between "bases" and "identified" at a page boundary. The clause is
    # correct in the PDF and in the spliced source; only the probe string is
    # split by page furniture. This is a probe artefact, not a defect.
    # Evidence: out-r1-cert-diag.txt.
    "After condensation, with the internal",
    # E3b, ch02: the units clause.
    "in units in which the condensate scale is one",
    # E4, ch02: the corrected attribution to Chapter 4.
    "supplies the normalization and the non-degeneracy hypothesis",
    # E7, ch03: the corrected bridge sentence.
    "posits the emergent vierbein as the normalized condensate vacuum",
    # Positive control 1: ch03 prose that the package does NOT touch. It must
    # still probe, which shows pdftotext is reading ch03 at all.
    "Nothing yet is a metric",
    # Positive control 2: frontmatter/notation.tex L14, untouched, in the same
    # tabular as E10. Shows the notation table is compiled.
    "condensate vacuum expectation value",
]


def main():
    repl = {}
    for rp in SPLICED:
        name = os.path.join(HERE, rp.replace("/", "__") + ".spliced.tex")
        with open(name, "rb") as fh:
            repl[rp] = fh.read()
        print("CERT-IN %-42s sha1 %s  %d B" % (rp, pk.sha1(repl[rp])[:12], len(repl[rp])))
    scratch = os.path.join(tempfile.gettempdir(), "namcg353-cert-r1")
    print("scratch (outside the repository): %s" % scratch)
    ok, lines = pk.compile_cert(scratch, repl, probes=PROBES, fail_pt=2.0, tag="cert353")
    print("CERT-353 %s" % ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())