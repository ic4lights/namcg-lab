#!/usr/bin/env python3
"""apply_r2_edits.py — round-2 byte surgery for proposal 235.

Reads proposal-r1.md FRESH on every run (byte-unchanged input; pin
sha1 45eb0949afbf163151f0bd7921e61688566c4ac4), applies every gatekeeper
review-r1 correction F1-F10 + hygiene as an anchored unique-substring
replacement, and writes proposal-r2.md.  Fail-closed: every anchor must occur
exactly once or the script aborts BEFORE writing.  Assert-before-write: the
output is only written once all edits have succeeded.  Re-runnable: re-executing
reproduces proposal-r2.md byte-for-byte (the gatekeeper re-runs it and diffs the
output against the committed proposal-r2.md for a mechanical diff-containment
proof).

Corrections applied (review-r1.md findings):
  F1  negative-mode claim rewritten to the tau=1 provable statement; "exactly 2n"
      delimited to the strong-coupling test points; tau!=1 can-be-zero stated.
      (Result claim 4, headline obstruction, claim-table item 7, frontier row 3,
      payload obstruction sentence = corrected snippet 1.)
  F2  payload locality-assumption direction "stated above" -> "stated below in
      this section" (corrected snippet 2).
  F3  zero-mode lift qualified with the isolated-sigma exception, kept under the
      tau=1 case (corrected snippet 3); claim-table item 6.
  F4  radial-script R3a form-equivalence wording (applied in the script, not here).
  F5  Rayleigh-quotient ratio written against the weighted norm (corrected
      snippet 5); proposal radial-side paragraph.
  F6  payload "self-adjoint" weakened to "symmetric" (symmetry only is established).
  F7  scout quote made verbatim + 2n-ray refinement note.
  F8  claim-table item 11: Hardy converse marked as external classical input.
  F9  "appH L2968-2972" line reference fixed to the inversion-I passage (L2979).
  F10 "2.5e-4" -> "2.9e-4" (recorded worst case 2.817e-04).
  hygiene  round header, verification tables/reproduction pack refreshed to the
      round-2 script sha1s and outputs; .bak chain extended with r1d/r1e;
      round-2 Decisions Taken appended.

No file outside this proposal folder is touched.  No git write command is run.
"""
from __future__ import annotations
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "proposal-r1.md")
DST = os.path.join(HERE, "proposal-r2.md")
R1_PIN = "45eb0949afbf163151f0bd7921e61688566c4ac4"


def sha1(b: bytes) -> str:
    return hashlib.sha1(b).hexdigest()


def apply_edits(s: str, edits: list[tuple[str, str, str]]) -> str:
    """Apply (tag, old, new) with a unique-anchor assertion for each; fail closed."""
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
    if src_sha != R1_PIN:
        raise SystemExit(f"INPUT PIN MISMATCH: proposal-r1.md sha1 {src_sha} != {R1_PIN}")
    s = src_bytes.decode("utf-8")

    edits: list[tuple[str, str, str]] = []
    E = lambda tag, old, new: edits.append((tag, old, new))

    # ---------------------------------------------------------------- header
    E("header",
      "# Proposal 235-b-nonblock-h2-locality-proof, round 1",
      "# Proposal 235-b-nonblock-h2-locality-proof, round 2")

    # ------------------------------------------- Result: check count + claim 4
    E("established-count",
      "Established in this package (all checked by two scripts, 29/29 and 41/41):",
      "Established in this package (all checked by two scripts, 38/38 and 41/41):")

    E("claim3-F10",
      "   reproduces the branch-equation roots to `2.5e-4` at `n=2`, `σ = 2, 6, 12`.",
      "   reproduces the branch-equation roots to `2.9e-4` (worst case `2.817e-04`)\n   at `n=2`, `σ = 2, 6, 12`.")

    E("claim4-F1-F3",
      "   `T(m) = ±(τ+1/τ)` with `|τ+1/τ| > 2`. The zero mode is lifted for `σ ≠ 0`.\n"
      "   `σ < 0` creates exactly `2n` negative angular modes; the interface halves the\n"
      "   degeneracy of the integer momenta (2 → 1).",
      "   `T(m) = ±(τ+1/τ)` with `|τ+1/τ| > 2`. For `τ = 1`, `T(0) = 2+σπ`, which lifts the\n"
      "   zero mode except at the isolated `σ` where it equals a branch target (`σ = −2/π`\n"
      "   or `−4/π` at `n=2`). For `τ = 1` and any `σ < 0` the `k=0` branch equation has\n"
      "   exactly one negative root (`tanh(νπ/2) = |σ|/(2ν)`), so there is at least one\n"
      "   negative angular mode; the count is `2n` only at the strong-coupling test points,\n"
      "   and for `τ ≠ 1` it depends on `(τ,σ)` and can be zero. The interface halves the\n"
      "   degeneracy of the integer momenta (2 → 1).")

    E("headline-F1",
      "**Headline obstruction (new, and it bites).** Because `σ < 0` produces `2n` negative\n"
      "angular eigenvalues `μ² < 0`, i.e. `c < −1/4`, i.e. `λ > 1/4`, the radial operator on the\n"
      "cone is unbounded below in the attractive-interface sector. **No bounded-below\n"
      "self-adjoint extension exists there.** This is a constraint on the admissible interface\n"
      "data, not a no-go for Problem B: it says the NAMCG gluing cannot be represented by\n"
      "attractive uniform transmission data in this model.",
      "**Headline obstruction (new, and it bites, but it is `τ = 1`-specific).** For `τ = 1`\n"
      "and any `σ < 0` the `k=0` branch equation `T(μ) = 2` has exactly one root at `μ = iν`\n"
      "with `tanh(νπ/2) = |σ|/(2ν)`, so `L_J` has a negative angular eigenvalue `μ² < 0`, i.e.\n"
      "`c < −1/4`, i.e. `λ > 1/4`, and the radial operator on the cone is unbounded below in\n"
      "that sector: **attractive uniform data with `τ = 1` admit no bounded-below extension in\n"
      "this model.** For `τ ≠ 1` the number of negative angular modes depends on `(τ,σ)` and can\n"
      "be zero (witness `(2,1.7,−0.01)`, constrained-FEM lowest `0.1563 > 0`), so the\n"
      "obstruction does not extend to `τ ≠ 1`. This is a constraint on the admissible interface\n"
      "data, not a no-go for Problem B: it says the NAMCG gluing cannot be represented by\n"
      "attractive uniform transmission data with `τ = 1` in this model.")

    # -------------------------------------------- frontier table row 3 (F1)
    E("frontier-row3-F1",
      "| 3 | control of the interface where coefficients jump | **advanced at the model level** — complete spectral characterization, the τ-dichotomy, and the σ<0 obstruction |",
      "| 3 | control of the interface where coefficients jump | **advanced at the model level** — complete spectral characterization, the τ-dichotomy, and the τ=1 attractive-interface obstruction (for τ≠1 the negative-mode count can vanish) |")

    # --------------------------------------------- scout quote (F7)
    E("scout-F7",
      "circle carrying jump data, \"both `L_J`'s spectrum and the extension at `r=0` then explicit\".\n"
      "This proposal executes that sub-step.",
      "circle carrying jump data. The scout (`reports/sme-scout-20261214-0446.md` L54) reads:\n"
      "\"Here L_J is a Sturm–Liouville operator on S¹_α with a piecewise-constant coefficient\n"
      "jump at two antipodal points. Both L_J's spectrum and the extension at r = 0 are then\n"
      "explicit.\" The present model refines the scout's \"two antipodal points\" to the `2n`\n"
      "rays `χ_j = jπ`. This proposal executes that sub-step.")

    # ------------------------------------- radial-side paragraph (F5 ratio)
    E("radial-F5",
      "`x ∈ [X, X+W]` gives `Q/‖u‖² = e^{-2X}·bracket/int|g|²` with\n"
      "`bracket = π²/(2W) − (λ−1/4)(3W/8)` for the bump `g = sin²(π(x−X)/W)`. The prefactor\n"
      "`e^{-2X} → +∞`, so the form is unbounded below exactly when the bracket can be made\n"
      "negative, i.e. exactly when `λ > 1/4`, i.e. `μ² < 0`. For `λ ≤ 1/4` the bracket is positive\n"
      "for every width — the sharp Hardy constant `1/4`.",
      "`x ∈ [X, X+W]` gives `Q/‖u‖² = e^{-2X}·bracket / ∫e^{2y}|g(y)|²dy` with\n"
      "`bracket = π²/(2W) − (λ−1/4)(3W/8)` for the bump `g = sin²(π(x−X)/W)`; the weighted\n"
      "denominator is bounded by `e^{2(X+W)}‖g‖²`, so the ratio still tends to `−∞` as\n"
      "`X→−∞` iff the bracket is negative. The bracket is negative for some width exactly when\n"
      "`λ > 1/4`, i.e. `μ² < 0` (forward direction, proved by the trial family). For `λ ≤ 1/4`\n"
      "the bracket is positive for every width — the converse then follows from the sharp\n"
      "one-dimensional Hardy constant `1/4` (external classical input, not derived here).")

    # --------------------------------------------- claim-table items (F1/F3/F8/F10)
    E("item3-F10",
      "| 3 | `spec(L_J) = {μ² : T(μ) = 2cos(πk/n)}` | **established** within the model (Bloch reduction + `SL(2)`), independently confirmed by FEM to `2.5e-4` |",
      "| 3 | `spec(L_J) = {μ² : T(μ) = 2cos(πk/n)}` | **established** within the model (Bloch reduction + `SL(2)`), independently confirmed by FEM to `2.9e-4` |")

    E("item6-F3",
      "| 6 | `μ=0` is lifted for `σ≠0` | **established** |",
      "| 6 | `μ=0` is lifted for `τ=1, σ≠0` except at isolated `σ` where `T(0)` hits a branch target | **established** (exception at `σ=−2/π,−4/π`, `n=2`, FEM-confirmed) |")

    E("item7-F1",
      "| 7 | `σ<0` ⇒ exactly `2n` negative angular modes | **established** (FEM, `n=2,3`; not proved for general `n`) |",
      "| 7 | `τ=1, σ<0` ⇒ at least one negative angular mode (`k=0` branch, `tanh(νπ/2)=|σ|/(2ν)`); `2n` only at strong-coupling points; `τ≠1` count can be zero | **established** (τ=1 lower bound exact; `2n` FEM-verified at tested points only; general count OPEN) |")

    E("item11-F8",
      "| 11 | Radial form unbounded below iff `λ = −c > 1/4`, i.e. `μ² < 0` | **established** (exact trial family; closed forms verified by quadrature) |",
      "| 11 | Radial form unbounded below for `λ = −c > 1/4`; bounded below for `λ ≤ 1/4` | forward **established** (exact trial family, closed forms by quadrature); converse **input** (sharp 1D Hardy inequality, external classical) |")

    # --------------------------------------------- payload: F6 self-adjoint
    E("payload-F6",
      "with \\(\\tau>0\\) and \\(\\sigma\\) real. The Wronskian is conserved across a ray, so this\n"
      "family is symmetric for the \\(L^2(\\mathrm d\\chi)\\) pairing and the angular operator\n"
      "\\(L_J=-\\partial_\\chi^{\\,2}\\) with these data is self-adjoint on the circle of circumference\n"
      "\\(2\\pi n\\). With \\(P\\) the transfer matrix across one ray and \\(J\\) the jump,",
      "with \\(\\tau>0\\) and \\(\\sigma\\) real. The Wronskian is conserved across a ray, so this\n"
      "family is symmetric for the \\(L^2(\\mathrm d\\chi)\\) pairing, and the angular operator\n"
      "\\(L_J=-\\partial_\\chi^{\\,2}\\) with these data is symmetric on the circle of circumference\n"
      "\\(2\\pi n\\); only symmetry follows from the Wronskian identity, while self-adjointness\n"
      "would require the domain/extension argument. With \\(P\\) the transfer matrix across one\n"
      "ray and \\(J\\) the jump,")

    # --------------------------------------------- payload: F3 zero mode
    E("payload-F3",
      "polynomial of the first kind. For \\(\\tau=1\\) every integer \\(m\\ge1\\) is then a root for\n"
      "every \\(\\sigma\\), carried by \\(\\sin(m\\chi)\\), while for \\(\\tau\\neq1\\) no integer is a root\n"
      "and \\(T(0)=2+\\sigma\\ell\\) lifts the zero mode. Per angular eigenvalue the radial operator",
      "polynomial of the first kind. For \\(\\tau=1\\) every integer \\(m\\ge1\\) is then a root for\n"
      "every \\(\\sigma\\), carried by \\(\\sin(m\\chi)\\), and \\(T(0)=2+\\sigma\\ell\\) lifts the zero mode\n"
      "except at the isolated values of \\(\\sigma\\) where it equals a branch target; for\n"
      "\\(\\tau\\neq1\\) no integer is a root. Per angular eigenvalue the radial operator")

    # --------------------------------------------- payload: F1+F8 obstruction
    E("payload-F1-F8",
      "so the form is\n"
      "unbounded below exactly for \\(\\lambda>1/4\\), that is \\(\\mu^2<0\\); since \\(\\sigma<0\\)\n"
      "creates \\(2n\\) negative angular modes, attractive uniform data admit no bounded-below\n"
      "extension in this model.",
      "so the form is unbounded below for \\(\\lambda>1/4\\), that is \\(\\mu^2<0\\) (for\n"
      "\\(\\lambda\\le 1/4\\) it is bounded below by the sharp one-dimensional Hardy inequality).\n"
      "For \\(\\tau=1\\) and any \\(\\sigma<0\\) the branch equation \\(T(\\mu)=2\\) has exactly one root\n"
      "at \\(\\mu=\\mathrm{i}\\nu\\) with \\(\\tanh(\\nu\\pi/2)=|\\sigma|/(2\\nu)\\), so \\(L_J\\) has a negative\n"
      "angular eigenvalue, the radial form in that sector is unbounded below, and attractive\n"
      "uniform data with \\(\\tau=1\\) admit no bounded-below extension in this model; for\n"
      "\\(\\tau\\neq1\\) the number of negative angular modes depends on \\((\\tau,\\sigma)\\) and can\n"
      "be zero.")

    # --------------------------------------------- payload: F2 locality direction
    E("payload-F2",
      "They do not derive the locality assumption\n"
      "stated above for coefficients that jump across the slice,",
      "They do not derive the locality assumption\n"
      "for coefficients that jump across the slice, stated below in this section,")

    # --------------------------------------------- verification table refresh
    E("vtable",
      "| `verify235_r1_spectrum.py` | `9f7e08b5bc5d432d6df743c16133c5043c0c6355` | 19959 | 29/29 |\n"
      "| `verify235_r1_spectrum_output.txt` | `5e65107120e480623509630dc716ea9640776fdb` | 3721 | saved stdout, exit 0 |\n"
      "| `verify235_r1_radial.py` | `e0bb8314cba650f4a926ece069cb4a1fa72882a7` | 20974 | 41/41 |\n"
      "| `verify235_r1_radial_output.txt` | `aea6dfbbf809bf5d29c2a5e330f48052cf0226e3` | 6942 | saved stdout, exit 0 |",
      "| `verify235_r1_spectrum.py` | `042264bfed03b2e8519e423c778e7f85b953afe0` | 30830 | 38/38 |\n"
      "| `verify235_r1_spectrum_output.txt` | `cad3a659d1e2fd1e0036cea2cd0a3d9615580779` | 5760 | saved stdout, exit 0 |\n"
      "| `verify235_r1_radial.py` | `f927c22026e653c7033af79483fc151c6066fe60` | 19902 | 41/41 |\n"
      "| `verify235_r1_radial_output.txt` | `d0a58d048e7437930e7d3215a8d0016c2f84458e` | 7136 | saved stdout, exit 0 |")

    E("runtime",
      "repository root as written. Runtime: about 3 min and about 1 min respectively. Neither\n"
      "script writes anything.",
      "repository root as written. Runtime: about 4 min and about 1 min respectively. Neither\n"
      "script writes anything.")

    # --------------------------------------------- .bak chain extension
    E("bakchain",
      "`..._r1c.py.bak` `2a04d16beb7f7ddf2e1841e2b3cb294bf4969a7f` (18946).",
      "`..._r1c.py.bak` `2a04d16beb7f7ddf2e1841e2b3cb294bf4969a7f` (18946);\n"
      "`verify235_r1_spectrum_r1e.py.bak` `9f7e08b5bc5d432d6df743c16133c5043c0c6355` (19959,\n"
      "the round-1 29-check spectrum script, preserved before the round-2 edits);\n"
      "`verify235_r1_radial_r1d.py.bak` `e0bb8314cba650f4a926ece069cb4a1fa72882a7` (20974,\n"
      "the round-1 radial script, preserved before the round-2 edits).")

    # --------------------------------------------- reproduction pack refresh
    E("repro-spectrum-final",
      "| `python .../verify235_r1_spectrum.py` | final line `VERIFY235-R1-SPECTRUM: 29/29`; `C1a`/`C1b` `det = 1 exactly`; `C2` `residual = 0`; `CW` `residual = 0`; `C3a` worst symbolic residual `0.000e+00` |",
      "| `python .../verify235_r1_spectrum.py` | final line `VERIFY235-R1-SPECTRUM: 38/38`; `C1a`/`C1b` `det = 1 exactly`; `C2` `residual = 0`; `CW` `residual = 0`; `C3a` worst symbolic residual `0.000e+00` |")

    E("repro-c6b",
      "| same | `C6a` FEM↔roots `1.186e-04 / 2.451e-04` at `n=2, σ=2`; `C6b` exactly `4` negative modes at `n=2, σ=−2` |",
      "| same | `C6a` FEM↔roots worst `2.817e-04` at `n=2, σ=12`; `C6b` `4` negative modes at the tested point `n=2, σ=−2` |\n"
      "| same | `C6c` τ=1 `k=0` branch `tanh(νπ/2)=|σ|/(2ν)` exactly one root at `σ=−0.01,−0.1,−0.5,−1,−2,−6` |\n"
      "| same | `C6d` FEM `2n` at strong coupling `(2,−6)→4,(3,−3)→6,(4,−2)→8` and `<2n` in weak coupling `(2,−.01)→1,(2,−.1)→1,(2,−.5)→1,(2,−1)→3,(3,−.3)→1` |\n"
      "| same | `C6e` τ=1.7 `σ=−0.01`: census `0`, constrained-FEM lowest `0.1563 > 0` (bounded below) |\n"
      "| same | `C6f` at `(2,1,−2)` naive sign-change `3` and touching-aware `3` vs FEM `4` (degenerate `|μ|`); monodromy `p(T)=T_4(T/2)−1=T²(T²−4)/2` double root at `T=0` |")

    E("repro-radial-r3df",
      "| same | `R3d-f` ratios at `X=−5,−20,−50` are `−1.067e+03, −1.140e+16, −1.302e+42` at `λ=0.3` |",
      "| same | `R3d-f` weighted ratios `bracket/(e^{2X}J)` at `X=−10,−60,−200` are `−1.533e-65, −4.121e-22, −1.650e+100` at `λ=0.3` (`J=5.2754e+73`) |")

    E("repro-radial-r4b",
      "| same | `R4b` exactly `2n` negative angular modes at `n=2, σ=−2` and `n=3, σ=−3` |",
      "| same | `R4b` `2n` negative angular modes at the tested strong-coupling points `n=2, σ=−2` and `n=3, σ=−3` |")

    # --------------------------------------------- Remaining open step (F9)
    E("remaining-F9",
      "   `(τ_j, σ_j)`, which is the case the `R_π` and inversion symmetries of appH L2968–2972\n"
      "   actually impose.",
      "   `(τ_j, σ_j)`, which is the case the `R_π` and inversion-`I` symmetries of appH\n"
      "   (Assumption L block, L2979) actually impose.")

    # --------------------------------------------- Special instructions item 4
    E("spec-instr-4",
      "4. The claim \"exactly `2n` negative angular modes for `σ<0`\" is FEM-verified at `n=2,3`\n"
      "   only and is **not** proved for general `n`. The paragraph says \"creates `2n` negative\n"
      "   angular modes\" without a proof; if that is unacceptable, narrow it to the verified cases\n"
      "   or mark it conditional.",
      "4. The negative-mode claim was corrected per review F1: the payload now states the τ=1\n"
      "   provable lower bound (the `k=0` branch has exactly one negative root for every σ<0) and\n"
      "   delimits \"`2n`\" to the strong-coupling test points, with the τ≠1 can-be-zero witness\n"
      "   `(2,1.7,−0.01)`. Please re-derive the τ=1 `k=0` monotone-crossing argument and confirm\n"
      "   that no residual \"exactly `2n` for all σ<0\" statement survives anywhere in the package.")

    # --------------------------------------------- Decisions Taken: r2 additions
    E("decisions-r2",
      "7. **One proposed manuscript change, not several.** The result is a single coherent model\n"
      "   classification; splitting it across ledger sections would fragment the scope statement.",
      "7. **One proposed manuscript change, not several.** The result is a single coherent model\n"
      "   classification; splitting it across ledger sections would fragment the scope statement.\n"
      "8. **(round 2) The negative-mode claim is rewritten to the τ=1 provable statement, not\n"
      "   defended.** Review F1 showed \"σ<0 creates exactly 2n negative angular modes\" is false\n"
      "   outside the strong-coupling test region (counterexamples (2,1,−0.01)→1, (5,1,−1)→7,\n"
      "   (2,1.7,−0.01)→0). The package keeps only what is proved: for τ=1, σ<0 the k=0 branch\n"
      "   has exactly one negative root, giving at least one negative mode and unboundedness in\n"
      "   that sector. Rejected: keeping \"2n\" with a proof sketch — the general count is open and\n"
      "   the witness shows it can fail, so it is recorded as OPEN, not proved.\n"
      "9. **(round 2) The negative-mode count is the FEM eigenvalue count with multiplicity, not\n"
      "   the branch-scan root count.** At (2,1,−2) the branch scan finds 3 distinct roots but the\n"
      "   FEM has 4 negative eigenvalues (μ=−0.9962 doubly degenerate), traced to the monodromy\n"
      "   double root at T=0. The pack now checks C6d/C6f to keep these distinct; the branch-scan\n"
      "   count must not be read as the mode count.\n"
      "10. **(round 2) The Hardy converse is marked an external classical input, not derived.**\n"
      "    Review F8: the bump family proves unboundedness for λ>1/4; the bounded-below direction\n"
      "    for λ≤1/4 needs the sharp 1D Hardy inequality, which is cited, not proved here.")

    # --------------------------------------------- right-margin scan refresh (r2 payload)
    E("rightmargin-bytes",
      "payload bytes                 3039\n"
      "Overfull lines                0        (threshold: any box wider than 2pt fails)\n"
      "Undefined / LaTeX Error lines 0\n"
      "Output written on cert.pdf (1 page)",
      "payload bytes                 3644\n"
      "Overfull lines                0        (threshold: any box wider than 2pt fails)\n"
      "Undefined / LaTeX Error lines 0\n"
      "Output written on cert.pdf (2 pages)")

    E("rightmargin-prose",
      "The payload carries two display blocks and no inline formula that does not fit a line.\n"
      "The integrator must still run `python scripts/build_check.py` after splicing, because the\n"
      "surrounding book text changes the line breaking.",
      "The round-2 payload is 3644 B (LF, no trailing; the round-1 payload was 3039 B, and the\n"
      "gatekeeper's canonical-splice convention adds the anchor join, r1 delta 3084 B); it carries\n"
      "two display blocks and no inline formula that does not fit a line, and 243 backslashes\n"
      "survive (item-144 check). The integrator must still run `python scripts/build_check.py`\n"
      "after splicing, because the surrounding book text changes the line breaking.")

    # --------------------------------------------- F1 consistency follow-ons
    E("item13-F1",
      "| 13 | Attractive interface data are inadmissible for a bounded-below cone operator | **conditional** — holds in the uniform-transmission model, not for the NAMCG gluing |",
      "| 13 | Attractive uniform data with `τ=1` are inadmissible for a bounded-below cone operator | **conditional** — holds in the uniform-transmission model with `τ=1` (for `τ≠1` the count can vanish), not for the NAMCG gluing |")

    E("speclimit-F1",
      "- The σ<0 unboundedness is a statement about the **model**, under the hypothesis of\n"
      "  uniform shift-invariant transmission data. It must not be read as constraining the NAMCG\n"
      "  gluing.",
      "- The σ<0 unboundedness is a statement about the **model**, under the hypothesis of\n"
      "  uniform shift-invariant transmission data with `τ=1` (for `τ≠1` the negative-mode count\n"
      "  can vanish). It must not be read as constraining the NAMCG gluing.")

    # --------------------------------------------- apply + assert-before-write
    out = apply_edits(s, edits)
    out_bytes = out.encode("utf-8")
    with io.open(DST, "w", encoding="utf-8", newline="") as f:
        f.write(out)

    print(f"apply_r2_edits: {len(edits)} anchored edits applied to proposal-r1.md")
    print(f"  input  proposal-r1.md  sha1 {sha1(src_bytes)}  {len(src_bytes)} B  (pin HOLDS)")
    print(f"  output proposal-r2.md  sha1 {sha1(out_bytes)}  {len(out_bytes)} B")
    print(f"  delta  {len(out_bytes) - len(src_bytes):+d} B")
    return 0


if __name__ == "__main__":
    sys.exit(main())