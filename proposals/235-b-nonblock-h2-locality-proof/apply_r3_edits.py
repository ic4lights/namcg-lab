#!/usr/bin/env python3
"""apply_r3_edits.py — round-3 byte surgery for proposal 235.

Reads proposal-r2.md FRESH on every run (byte-unchanged input; pin
sha1 08e0ab5a59a6d8355708f0d31804730589885609), applies the six round-2
gatekeeper corrections R1-R6 as anchored unique-substring replacements, and
writes proposal-r3.md.  Fail-closed: every anchor must occur exactly once or the
script aborts BEFORE writing.  Assert-before-write.  Re-runnable: re-executing
reproduces proposal-r3.md byte-for-byte.

Corrections applied (review-r2.md):
  R1 (required)  payload content-neutral rewrap: move "total" from line 4 to
      line 5 so no payload line begins with the English word "angle" (the
      item-144 escape-tail fragment false positive).  Byte-neutral at 3,644 B;
      the rewrapped payload is byte-identical to the gatekeeper's certified
      gatekeeper-r2_payload_rewrapped.tex (sha1 de2e689b5e7534bfc31c0a5ddd0ad1e138af5ce7).
  R2  symmetry-only alignment: Results heading "**Self-adjointness.**" ->
      "**Symmetry.**"; the transmission-family paragraph; (the spectrum docstring
      is edited in the script, not here).
  R3  stale census docstrings -> degeneracy account (script-side).
  R4  vacuous R3a2 tautology -> substantive check (script-side).
  R5  C8a3 zero-mode exceptions inside the pack (script-side); repro-pack row.
  R6  radial R4b labels "at the tested point" (script-side).
  Plus hygiene: round-3 header, check counts 41/41 and 47/47, verification
      table + reproduction pack refreshed to the round-3 script sha1s/outputs,
      .bak chain extended with r1f/r1e, Proposed-changes placement + byte-count
      facts + ordinal 150, right-margin note (rewrap + guards CLEAN), and
      round-3 Decisions Taken 11-14 (incl. the author-facing payload_kit note).

No file outside this proposal folder is touched.  No git write command is run.
"""
from __future__ import annotations
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "proposal-r2.md")
DST = os.path.join(HERE, "proposal-r3.md")
R2_PIN = "08e0ab5a59a6d8355708f0d31804730589885609"


def sha1(b: bytes) -> str:
    return hashlib.sha1(b).hexdigest()


def apply_edits(s: str, edits: list[tuple[str, str, str]]) -> str:
    for tag, old, new in edits:
        c = s.count(old)
        if c != 1:
            raise SystemExit(
                f"ANCHOR FAIL [{tag}]: expected exactly 1 occurrence, found {c}. "
                f"Anchor head: {old[:70]!r}")
        s = s.replace(old, new)
    return s


def main() -> int:
    with io.open(SRC, "r", encoding="utf-8", newline="") as f:
        src_bytes = f.read().encode("utf-8")
    src_sha = sha1(src_bytes)
    if src_sha != R2_PIN:
        raise SystemExit(f"INPUT PIN MISMATCH: proposal-r2.md sha1 {src_sha} != {R2_PIN}")
    s = src_bytes.decode("utf-8")

    edits: list[tuple[str, str, str]] = []
    E = lambda tag, old, new: edits.append((tag, old, new))

    # ---------------------------------------------------------------- header
    E("header",
      "# Proposal 235-b-nonblock-h2-locality-proof, round 2",
      "# Proposal 235-b-nonblock-h2-locality-proof, round 3")

    # ------------------------------------------- Result check counts (R2/R4/R5)
    E("established-count",
      "Established in this package (all checked by two scripts, 38/38 and 41/41):",
      "Established in this package (all checked by two scripts, 41/41 and 47/47):")

    # --------------------------------------------- runtime note (r3 additions)
    E("runtime",
      "repository root as written. Runtime: about 4 min and about 1 min respectively. Neither",
      "repository root as written. Runtime: about 5 min and about 2 min respectively (round 3\n"
      "adds three constrained-FEM solves to the spectrum script and one symbolic extraction to\n"
      "the radial script). Neither")

    # --------------------------------------------- R1 payload rewrap (required)
    E("R1-payload-rewrap",
      "by its flat model, the cone of total\n"
      "angle \\(2\\pi n\\) with",
      "by its flat model, the cone of\n"
      "total angle \\(2\\pi n\\) with")

    # --------------------------------------------- R2 Results heading
    E("R2-heading",
      "1. **Self-adjointness.** The uniform transmission family at the `2n` rays is symmetric for",
      "1. **Symmetry.** The uniform transmission family at the `2n` rays is symmetric for")

    # --------------------------------------------- R2 transmission paragraph
    E("R2-transmission",
      "data at every ray. Self-adjointness for the `L²(dχ)` pairing follows from the Wronskian\n"
      "identity `W⁺ = W⁻` across a ray, verified symbolically with residual exactly 0.",
      "data at every ray. Symmetry for the `L²(dχ)` pairing follows from the Wronskian\n"
      "identity `W⁺ = W⁻` across a ray, verified symbolically with residual exactly 0;\n"
      "self-adjointness would require the domain/extension argument.")

    # --------------------------------------------- Proposed-changes placement facts
    E("proposed-placement",
      "The payload is inserted **between** that sentence and the next `\\paragraph`, i.e. the\n"
      "splice replaces the anchor sentence with `anchor sentence + CRLF + payload`. The anchor\n"
      "sentence stays.",
      "The payload is inserted **between** that sentence and the next `\\paragraph`, i.e. the\n"
      "splice replaces the anchor sentence with `anchor sentence + CRLF + payload`. The anchor\n"
      "sentence stays.\n"
      "\n"
      "**Round-3 placement and byte-count facts.** The anchor sentence is unique in the live tree\n"
      "only up to whitespace normalization: the raw file wraps it as `therefore remains\\r\\nopen,`\n"
      "(line break between \"remains\" and \"open,\") at appH L2233–2234, and the following heading\n"
      "`\\paragraph{Which first law is established (conditional; not closure).}` is unique; the\n"
      "integrator must re-verify both against the live tree before splicing. Payload byte-count\n"
      "convention (the gatekeeper re-extracted exactly these): 3,644 B LF with no trailing newline;\n"
      "3,694 B with CRLF; 3,645 B with a trailing LF. The round-3 change is a byte-neutral rewrap\n"
      "(3,644 B unchanged). Proposed integration ordinal 150 (accepted counter 7; full scan due at\n"
      "153), pending the gatekeeper's guard re-run.")

    # --------------------------------------------- verification table refresh
    E("vtable",
      "| `verify235_r1_spectrum.py` | `042264bfed03b2e8519e423c778e7f85b953afe0` | 30830 | 38/38 |\n"
      "| `verify235_r1_spectrum_output.txt` | `cad3a659d1e2fd1e0036cea2cd0a3d9615580779` | 5760 | saved stdout, exit 0 |\n"
      "| `verify235_r1_radial.py` | `f927c22026e653c7033af79483fc151c6066fe60` | 19902 | 41/41 |\n"
      "| `verify235_r1_radial_output.txt` | `d0a58d048e7437930e7d3215a8d0016c2f84458e` | 7136 | saved stdout, exit 0 |",
      "| `verify235_r1_spectrum.py` | `5b3d9caee8f6db311efb90b6373b8737e8c72c21` | 33202 | 41/41 |\n"
      "| `verify235_r1_spectrum_output.txt` | `c8ade12006f222aaaa96a9c34c769cbedabe2fb6` | 6222 | saved stdout, exit 0 |\n"
      "| `verify235_r1_radial.py` | `0782ced507db17d6f611775c7fd1929126560c32` | 21030 | 47/47 |\n"
      "| `verify235_r1_radial_output.txt` | `5d26801166ae3c71e7914c4493f76a724c804f2b` | 8000 | saved stdout, exit 0 |")

    # --------------------------------------------- .bak chain extension (r3)
    E("bakchain",
      "`verify235_r1_radial_r1d.py.bak` `e0bb8314cba650f4a926ece069cb4a1fa72882a7` (20974,\n"
      "the round-1 radial script, preserved before the round-2 edits).",
      "`verify235_r1_radial_r1d.py.bak` `e0bb8314cba650f4a926ece069cb4a1fa72882a7` (20974,\n"
      "the round-1 radial script, preserved before the round-2 edits);\n"
      "`verify235_r1_spectrum_r1f.py.bak` `042264bfed03b2e8519e423c778e7f85b953afe0` (30830,\n"
      "the round-2 38-check spectrum script, preserved before the round-3 edits);\n"
      "`verify235_r1_radial_r1e.py.bak` `f927c22026e653c7033af79483fc151c6066fe60` (19902,\n"
      "the round-2 radial script, preserved before the round-3 edits).")

    # --------------------------------------------- reproduction pack refresh
    E("repro-spectrum-final",
      "| `python .../verify235_r1_spectrum.py` | final line `VERIFY235-R1-SPECTRUM: 38/38`; `C1a`/`C1b` `det = 1 exactly`; `C2` `residual = 0`; `CW` `residual = 0`; `C3a` worst symbolic residual `0.000e+00` |",
      "| `python .../verify235_r1_spectrum.py` | final line `VERIFY235-R1-SPECTRUM: 41/41`; `C1a`/`C1b` `det = 1 exactly`; `C2` `residual = 0`; `CW` `residual = 0`; `C3a` worst symbolic residual `0.000e+00` |")

    E("repro-c8a3",
      "| same | `C8a` `8/8` integers `1..8` are roots at `σ = 3, 7, −2`; `C8a2` `T(0) = 11.42478` at `σ=3` |",
      "| same | `C8a` `8/8` integers `1..8` are roots at `σ = 3, 7, −2`; `C8a2` `T(0) = 11.42478` at `σ=3` |\n"
      "| same | `C8a3` zero-mode exceptions in-pack: `σ=−2/π` `T(0)=0` (double target k=1,3) → TWO FEM zeros; `σ=−4/π` `T(0)=−2` → ONE; generic `σ=−0.5` → NONE |")

    E("repro-radial-final",
      "| `python .../verify235_r1_radial.py` | final line `VERIFY235-R1-RADIAL: 41/41`; all `R1*` residuals `0` |",
      "| `python .../verify235_r1_radial.py` | final line `VERIFY235-R1-RADIAL: 47/47`; all `R1*` residuals `0` |")

    E("repro-r3a2",
      "| same | `R3a`/`R3c` difference is exactly `v(x)Derivative(v(x),x)` / `g(x)Derivative(g(x),x)` (a total derivative) |",
      "| same | `R3a`/`R3c` difference is exactly `v(x)Derivative(v(x),x)` / `g(x)Derivative(g(x),x)` (a total derivative) |\n"
      "| same | `R3a2a/b/c` transformed constant extracted from the form derivation = `1/4+c` = `μ²` via `λ=−c`, `c=μ²−1/4` at `μ²=2.25, 0.81, −0.36`; wrong-sign `λ=+c` control FAILS |")

    E("repro-r4b",
      "| same | `R4b` `2n` negative angular modes at the tested strong-coupling points `n=2, σ=−2` and `n=3, σ=−3` |",
      "| same | `R4b` `2n` negative angular modes at the tested point `n=2, σ=−2` and `n=3, σ=−3` |")

    # --------------------------------------------- right-margin note (R1 rewrap)
    E("rightmargin-note",
      "The round-2 payload is 3644 B (LF, no trailing; the round-1 payload was 3039 B, and the\n"
      "gatekeeper's canonical-splice convention adds the anchor join, r1 delta 3084 B); it carries\n"
      "two display blocks and no inline formula that does not fit a line, and 243 backslashes\n"
      "survive (item-144 check). The integrator must still run `python scripts/build_check.py`\n"
      "after splicing, because the surrounding book text changes the line breaking.",
      "The round-3 payload is the round-2 payload after the content-neutral R1 rewrap (moving\n"
      "\"total\" from line 4 to line 5 so no line begins with the escape-tail fragment \"angle\");\n"
      "it is byte-neutral at 3644 B (LF, no trailing; 3694 B CRLF; 3645 B with a trailing LF) and\n"
      "byte-identical to the gatekeeper's certified rewrapped file (sha1\n"
      "`de2e689b5e7534bfc31c0a5ddd0ad1e138af5ce7`). `payload_kit` guards run CLEAN on it with all\n"
      "22 positive controls firing, and the gatekeeper's canonical-splice certificate on the\n"
      "rewrapped splice PASSES (POST 1,357,581 B, sha1 `8ca118bb…`, 0 Overfull >2pt, 0 undefined).\n"
      "The payload carries two display blocks and no inline formula that does not fit a line, and\n"
      "243 backslashes survive (item-144 check). The integrator must still re-run\n"
      "`python scripts/payload_kit.py check_payload` on the final bytes (expected CLEAN) and\n"
      "`python scripts/build_check.py` after splicing, because the surrounding book text changes\n"
      "the line breaking.")

    # --------------------------------------------- Decisions Taken: r3 additions
    E("decisions-r3",
      "10. **(round 2) The Hardy converse is marked an external classical input, not derived.**\n"
      "    Review F8: the bump family proves unboundedness for λ>1/4; the bounded-below direction\n"
      "    for λ≤1/4 needs the sharp 1D Hardy inequality, which is cited, not proved here.",
      "10. **(round 2) The Hardy converse is marked an external classical input, not derived.**\n"
      "    Review F8: the bump family proves unboundedness for λ>1/4; the bounded-below direction\n"
      "    for λ≤1/4 needs the sharp 1D Hardy inequality, which is cited, not proved here.\n"
      "11. **(round 3) The payload is rewrapped content-neutrally to clear the `payload_kit`\n"
      "    escape-tail guard, not worked around (R1).** The guard's item-144 fragment list has a\n"
      "    known false-positive class — ordinary English words at line start (here \"angle\", a\n"
      "    fragment of `\\triangle`); no payload-side workaround exists and disabling\n"
      "    `escape_checks` is not authorized. The sanctioned fix is the byte-neutral rewrap moving\n"
      "    \"total\" from line 4 to line 5; the result is byte-identical to the gatekeeper's\n"
      "    certified rewrapped payload (sha1 `de2e689b5e7534bfc31c0a5ddd0ad1e138af5ce7`, 3,644 B).\n"
      "    Author-facing note recorded (Decisions/hygiene above).\n"
      "12. **(round 3) Symmetry-only alignment completed (R2).** The Results heading and the\n"
      "    transmission-family paragraph now read \"Symmetry\", matching the payload and claim-table\n"
      "    item 1; the spectrum docstring was aligned in-script. Wronskian conservation gives\n"
      "    symmetry of the form on the constraint set; self-adjointness needs the domain/extension\n"
      "    argument the payload names.\n"
      "13. **(round 3) The vacuous R3a2 tautology is replaced by a substantive check (R4).** The\n"
      "    transformed constant is now extracted from the original x-space form density after\n"
      "    removing the total derivative and verified to equal μ² through λ=−c, c=μ²−1/4 at three\n"
      "    μ² values, with a wrong-sign (λ=+c) positive control that fires.\n"
      "14. **(round 3) The F3 zero-mode exceptions are checked inside the pack (R5).** C8a3\n"
      "    verifies T(0)=0 (double target k=1,3) → two FEM zeros at σ=−2/π, T(0)=−2 (target k=2) →\n"
      "    one at σ=−4/π, and none at generic σ=−0.5, so claim-table item 6 no longer relies solely\n"
      "    on gatekeeper artifacts. The stale census docstrings were reworded to the adjudicated\n"
      "    degeneracy account (R3) and the radial R4b labels marked \"at the tested point\" (R6).")

    out = apply_edits(s, edits)
    out_bytes = out.encode("utf-8")
    with io.open(DST, "w", encoding="utf-8", newline="") as f:
        f.write(out)

    print(f"apply_r3_edits: {len(edits)} anchored edits applied to proposal-r2.md")
    print(f"  input  proposal-r2.md  sha1 {sha1(src_bytes)}  {len(src_bytes)} B  (pin HOLDS)")
    print(f"  output proposal-r3.md  sha1 {sha1(out_bytes)}  {len(out_bytes)} B")
    print(f"  delta  {len(out_bytes) - len(src_bytes):+d} B")
    return 0


if __name__ == "__main__":
    sys.exit(main())