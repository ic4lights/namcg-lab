"""patch_proposal_347_r2.py -- round-2 corrections to proposal-r2.md.

Four classes of edit, all measured against the current tree:

  P1  m2 row: record the corpus check on the unbraced literal ``\\mathsf T``
      (21 transpose superscripts + 28 in the L8793-L8972 equivariant-class
      block, where ``\\mathsf T_{ab}{}^c`` is the torsion).  The braced
      literals ``\\mathsf{T}`` / ``\\mathsf{\\Pi}`` are 0.  The binding
      rename decision is NOT reopened.
  P2  verification table: G6 has 13 assertions and 2 controls, not "three
      paired controls".
  P3  reproduction pack (1): fill the two placeholders with the measured
      run (299 checks, 274 PASS, 25 CTRL, 0 FAIL, 209.9s, exit 0) and
      correct "the last three lines" to the four lines the script prints.
  P4  reproduction pack (3): the expected Overfull total is 1, not N.
  P5  right-margin paragraph: ``\\\\hbox`` typo -> ``\\hbox``.
  P6  stale passages: "density-sensitive" is NOT a zero-occurrence phrase --
      it occurs once at appH L3904.  Moved to a deliberate-corpus-vocabulary
      sentence, with the eight "Gauss-law" occurrences recorded.
  P7  section 6(a): the rho-weighted pairing convention is appH L210-214,
      not L214 alone.
  P8  special instructions: a re-check item on the m2 near-collision.
  P9  limitations: the observed runtime split.

Every replacement is asserted to occur exactly once.  Reads and writes only
proposal-r2.md (LF, UTF-8, no BOM).  Exits nonzero on any assertion failure.
"""
import io
import sys

P = "proposal-r2.md"
s = io.open(P, encoding="utf-8", newline="").read()
orig = s
n0 = len(s)
EDITS = []


def sub(old, new, tag):
    global s
    c = s.count(old)
    assert c == 1, "%s: expected 1 occurrence, found %d" % (tag, c)
    s = s.replace(old, new)
    EDITS.append(tag)


# ---------------------------------------------------------------- P1: m2 row
sub(
    "Enforced by package guards `req-mathsf-T`, `req-mathsf-Pi`, "
    "`ban-bare-T_a`, `ban-bare-Pi_a`. | payload; generator |",
    "Enforced by package guards `req-mathsf-T`, `req-mathsf-Pi`, "
    "`ban-bare-T_a`, `ban-bare-Pi_a`. Corpus check added this round (literal "
    "substring counts over `chapters/*.tex`), recorded so the near-collision "
    "is on the record rather than discovered later: the braced literals "
    "`\\mathsf{T}` and `\\mathsf{\\Pi}` occur **0** times, but the unbraced "
    "literal `\\mathsf T` occurs **49** times in appH -- 21 as the transpose "
    "superscript `^{\\mathsf T}` (appH L228, L789, L1943, L3531, L4288, "
    "L10218, L10697 among others) and 28 inside the first-order "
    "equivariant-class block L8793-L8972, where `\\mathsf T_{ab}{}^c` is the "
    "torsion and `\\mathsf T=0` its trace (appH L8793, L8801, L8805). The new "
    "symbols are braced and carry a single lower index `a`, they sit in the "
    "route-(b) block at L4255, and the payload's own notation list declares "
    "them new, so no literal collision arises. Per the binding decision no "
    "disambiguation clause is added and the decision is not reopened here; if "
    "a different frame is preferred later that is an author choice, not "
    "proposed. | payload; generator |",
    "P1 m2 corpus check",
)

# ------------------------------------------------- P2: G6 assertion/control count
sub(
    "**G6** (new, B1) injectivity of `R\\|->P_eps(R)`, positive and negative "
    "regimes, exhaustive over the full power set, with three paired controls.",
    "**G6** (new, B1) injectivity of `R\\|->P_eps(R)`, positive and negative "
    "regimes, exhaustive over the full power set: 13 assertions and 2 "
    "controls (shrink the support / enlarge the support).",
    "P2 G6 counts",
)

# ------------------------------------------------------- P3: reproduction pack (1)
sub(
    "Expected invariant output: exit code 0; the last three lines are\n"
    "\n"
    "```\n"
    "checks / controls run : <<VERIFY_N>>\n"
    "failures              : 0\n"
    "RESULT                : ALL CHECKS AND CONTROLS PASS\n"
    "```\n"
    "\n"
    "with `<<VERIFY_CTRL>>` lines tagged `[CTRL FIRED]` and zero lines tagged\n"
    "`[FAIL]` or `[CTRL VACUOUS]`.",
    "Expected invariant output: exit code 0; the script prints its tally and\n"
    "then the verdict, so the final four lines are (the `elapsed` value varies\n"
    "with machine load; 209.9s was observed)\n"
    "\n"
    "```\n"
    "checks / controls run : 299\n"
    "failures              : 0\n"
    "elapsed               : 209.9s\n"
    "RESULT                : ALL CHECKS AND CONTROLS PASS\n"
    "```\n"
    "\n"
    "with exactly 299 result lines, 274 tagged `[PASS]` and 25 tagged\n"
    "`[CTRL FIRED]`, and zero lines tagged `[FAIL]` or `[CTRL VACUOUS]`.\n"
    "Per-group tallies, for a faster partial check: PIN 8/3, G1 120/0,\n"
    "G1b 54/0, G1c 1/1, G1d 1/1, G6 13/2, G2 24/0 plus G2-controls 1/2,\n"
    "G3 5/2, G3b 1/0, G7 6/5, G8 18/0, G4 9/1, G9 6/2, G5 2/3, G10 5/3\n"
    "(PASS/CTRL).",
    "P3 reproduction pack (1)",
)

# ------------------------------------------------------- P4: certificate total
sub(
    "`Overfull hbox: total N, > 2.0pt 0`, five probes each with count 1,",
    "`Overfull hbox: total 1, > 2.0pt 0`, five probes with counts 1, 1, 1, 1, 3",
    "P4 cert overfull total",
)

# ------------------------------------------------------------- P5: hbox typo
sub(
    "The certificate scan reports zero Overfull\n`\\\\hbox` above 2pt.",
    "The certificate scan reports zero Overfull\n`\\hbox` above 2pt.",
    "P5 hbox typo",
)

# ------------------------------------------------------ P6: stale-passage greps
sub(
    "No other passage in `chapters/` is stale, duplicated or contradicted by the\n"
    "insertion. Tree-wide greps for the payload's distinctive phrases found zero\n"
    "prior occurrences of `M_\\chi`, \"Boolean\", \"unit surface density\", \"slice\n"
    "algebra\", `\\mathsf T`, `\\mathsf\\Pi`, \"Gauss-law side\", \"density-sensitive\" and\n"
    "\"the defect is not the transport\" before this insertion; `1_{\\sigma^{-1}(R)}(J^Y)`\n"
    "occurs 5 times (appH L2289, L3577, L3848, L4017, L4142) and the payload's use is\n"
    "the same notation at the same meaning.",
    "No other passage in `chapters/` is stale, duplicated or contradicted by the\n"
    "insertion. Tree-wide greps for the payload's distinctive phrases (literal\n"
    "substring counts over `chapters/*.tex`) found zero prior occurrences of\n"
    "`M_\\chi`, \"Boolean\", \"unit surface density\", \"slice algebra\",\n"
    "`\\mathsf{T}`, `\\mathsf{\\Pi}`, \"Gauss-law side\", \"slice-generators\",\n"
    "\"symmetrisation\" and \"the defect is not the transport\" before this\n"
    "insertion.\n"
    "\n"
    "Two payload phrases are **already corpus vocabulary** and are used\n"
    "deliberately rather than introduced. \"density-sensitive\" occurs once, at\n"
    "appH L3904 (\"The centre identification is density-sensitive.\"), which is\n"
    "the sentence the centre clause extends; the payload therefore continues an\n"
    "existing corpus distinction instead of naming a new one. \"Gauss-law\" occurs\n"
    "eight times (appH L3688, L3912, L5941, L6932, L7465, L7493, L7636, L7688),\n"
    "although the compound \"Gauss-law side\" does not occur. The braced\n"
    "`\\mathsf{T}` and `\\mathsf{\\Pi}` are new; the unbraced `\\mathsf T` is not\n"
    "(49 occurrences, breakdown in the m2 row). The corpus mixes `symmetrised`\n"
    "(appH L220, L4814, L10113, L10246) with `symmetrized` (appH L155, L7912,\n"
    "L10693, L10697); the payload's `symmetrisation` follows the `-ise` form.\n"
    "`1_{\\sigma^{-1}(R)}(J^Y)` occurs 5 times (appH L2289, L3577, L3848,\n"
    "L4017, L4142) and the payload's use is the same notation at the same\n"
    "meaning.",
    "P6 stale-passage greps",
)

# ------------------------------------------------- P7: rho-weighted pairing cite
sub(
    "(the\ncorpus convention at appH L214, L220, L3904-3906, and the one under which the",
    "(the\ncorpus convention at appH L210-214 -- the trace and pairing identities\nand the `rho`-weighted `L^2` unitary -- plus L220 and L3904-3906, and the one under which the",
    "P7 pairing cite",
)

# --------------------------------------------- P8: gatekeeper re-check item
sub(
    "- The payload's use of `1_{\\sigma_\\epsilon^{-1}(R)}(J^Y)` in place of round 1's\n"
    "  `E_J(...)`: confirm this is the corpus notation at appH L3577 and that no\n"
    "  reader will take the eps-subscripted form as a new object.",
    "- The payload's use of `1_{\\sigma_\\epsilon^{-1}(R)}(J^Y)` in place of round 1's\n"
    "  `E_J(...)`: confirm this is the corpus notation at appH L3577 and that no\n"
    "  reader will take the eps-subscripted form as a new object.\n"
    "- The m2 rename against the corpus's existing `\\mathsf T`. The unbraced\n"
    "  literal is occupied (21 transpose superscripts `^{\\mathsf T}`; 28 in the\n"
    "  L8793-L8972 equivariant-class block, where `\\mathsf T_{ab}{}^c` is the\n"
    "  torsion). The payload uses the braced, single-subscript `\\mathsf{T}_a`\n"
    "  and declares it new in its own notation list. Please confirm you do not\n"
    "  block on this as a collision; the naming decision itself is binding and\n"
    "  is not reopened here, and no disambiguation clause was added because the\n"
    "  decision ruled that out.",
    "P8 gatekeeper re-check",
)

# ------------------------------------------------------- P9: runtime split
sub(
    "- Runtime: the pack is dominated by G8's symbolic expansions and G6's\n"
    "  `2^18`-region enumeration. Both are exact rational or exact polynomial\n"
    "  arithmetic; there is no numerical tolerance anywhere in the pack.",
    "- Runtime: 209.9s observed, dominated by G8's symbolic expansions (~175s)\n"
    "  and G6's `2^18`-region enumeration (~32s); G2 is ~32s and every other\n"
    "  group under 2s. All of G6, G7 and G8 are exact rational or exact\n"
    "  polynomial arithmetic; there is no numerical tolerance anywhere in the\n"
    "  pack. G6 is written in `fractions.Fraction` rather than sympy because the\n"
    "  sympy form of the same enumeration exhausted memory (>6.8 GB RSS, no\n"
    "  result in 150s); the assertions are identical, and the rewrite is a\n"
    "  performance choice, not a weakening.",
    "P9 runtime",
)

out = s
assert out != orig, "no edit applied"
assert "\r" not in out, "CRLF introduced"
assert out.startswith("# Proposal 347"), "header moved"
io.open(P, "w", encoding="utf-8", newline="").write(out)
print("edits applied : %d" % len(EDITS))
for t in EDITS:
    print("   ", t)
print("bytes %d -> %d" % (n0, len(out.encode("utf-8"))))
print("placeholders left:", out.count("<<VERIFY"))
print("PATCH OK")