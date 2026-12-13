# -*- coding: utf-8 -*-
"""Assemble proposal-r2.md from proposal-r1.md with the review-r1 corrections.

Document-only revision tool for proposal 198, round 2. Reads proposal-r1.md,
applies exactly the six replacements recorded in proposal-r2.md's Change log
(top matter; Result bullet 5 / F-1a; section 1 / F-4; section 6 / F-1b;
verification-scripts table / F-3; page-move sentence / F-2), asserts each
occurs exactly once, verifies by involution (inverting the six replacements
reproduces proposal-r1.md byte-exactly), and writes proposal-r2.md.
Touches no pack file and runs no verification script.

Run:  python -X utf8 proposals/198-a-rank4-selection-datum/assemble_r2.py
"""
import hashlib
import pathlib
import sys

sys.stdout.reconfigure(encoding='utf-8')
root = pathlib.Path(__file__).resolve().parent


def replace_once(s, old, new, label):
    n = s.count(old)
    if n != 1:
        raise AssertionError('%s: expected exactly 1 occurrence, found %d' % (label, n))
    return s.replace(old, new)


def selftest():
    """Positive controls: the once-guard must fire on a miss and a duplicate."""
    try:
        replace_once('abc', 'xyz', 'q', 'selftest-miss')
        raise RuntimeError('SELFTEST FAIL: miss guard did not fire')
    except AssertionError:
        pass
    try:
        replace_once('abcabc', 'abc', 'q', 'selftest-dup')
        raise RuntimeError('SELFTEST FAIL: duplicate guard did not fire')
    except AssertionError:
        pass
    print('SELFTEST PASS (miss + duplicate guards fire)')


TOP_OLD = (
    "# Proposal 198-a-rank4-selection-datum, round 1\n"
    "\n"
    "Target edge: `A.map.rank4-stabilizer-symmetry-derivation` (chain-4 HEAD, rank 3 held,\n"
    "`dispatch_order_post121` first entry in `reports/graph/frontier.yaml` L4637-4638).\n"
    "Round K = 1. No gatekeeper review yet; this is the first round.\n"
)

TOP_NEW = """# Proposal 198-a-rank4-selection-datum, round 2

Target edge: `A.map.rank4-stabilizer-symmetry-derivation` (chain-4 HEAD, rank 3 held,
`dispatch_order_post121` first entry in `reports/graph/frontier.yaml` L4637-4638).
Round K = 2. Gatekeeper review-r1: `ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none |
FLAGS: none | PROGRESS: first | OPEN: 0/0`. **Document-only revision round:** the
payload was independently re-derived and accepted **as-is on the r1 pins**; this round
edits no pack file, regenerates nothing, and re-runs no script, the compile certificate
or build_check — integration proceeds on the r1 pins (PRE `364f99cf...`/1,192,538 B;
SRC `529f371f...`/4,987 B; INS `29d091a0...`/5,015 B/CRLF 26; POST `ae99840c...`/
1,197,553 B; anchor two-line unique at PRE L1731). SRC/PRE/POST were re-hashed
read-only this round and all match the recorded pins. This round's reads: review-r1 in
full; the three `edit_*_r1.py` scripts (F-3 row descriptions); the saved
`diag198_r1-output.txt` and `cert198_r1-output.txt` (F-1/F-2 wording checked against
the recorded data). No new mathematics; no new verification.

## Response to review-r1

**F-1 (required) — applied.** Both stability overstatements are replaced with the
review's Corrected-snippet wording, verbatim. Result bullet 5 now reads: "(`e^{is Im q}`:
`1.55e-02`, stable to `~1%` for `n≥40` at `R=3`/`R=4.5` and domain-independent to `~1%`
between them — the `R=6` scan converges more slowly (`~4%` at `n=60`);
`e^{is tanh(Im q)}`: `4.51e-02`)". Section 6 now reads: "at `n≥40` the value agrees
between `R=3` and `R=4.5` to `~1%`; the `R=6` scan converges more slowly
(`-1.489e-02` at `n=60`, `~4%` below the `R=3` value). The discrimination claim rests
on the defect being nonzero (resolution-stable at the `~1%` level), not on its
magnitude." The Section 6 corrected text ends with a restatement of the pre-existing
discrimination sentence (adding the `~1%`-level detail), so the replacement consumes
that sentence instead of duplicating it; the load-bearing property — the defect being
nonzero and resolution-stable — is kept, per the required action. The corrected wording
matches the recorded `diag198_r1-output.txt`, re-checked read-only this round (R=3
n=40..64 spread 0.88%; R=4.5 n=60 `-1.55161e-02`; R=6 n=60 `-1.48870e-02`, ~4% below
the R=3 value). The Section 6 phrase "stable within `1%` for `n≥40`" is left
byte-identical: the review's Corrected snippet does not replace it, the recorded R=3
fine scan (the scan the sentence describes) has a 0.88% spread over n=40..64, and the
review's own scope record states "resolution-stable at the ~1% level for n≥40
(R=3/R=4.5)". "Resolution-stable and nonzero" remains the load-bearing property
throughout. The payload is untouched (it claims only nonzero finite-grid values).

**F-2 (required) — applied.** The page-move sentence is added verbatim to the
Verification scripts section, as a standalone paragraph after the reproduction-pack
list and before the Splice pins subsection. **Carried into the integration record:**
the integrator must record the 533 → 535 benign reflow in the ledger entry (review-r1's
Recommended disposition already directs this; the sentence now also lives in the
proposal).

**F-3 (required) — applied.** Three table rows added for the previously unlisted
scripts: `edit_payload_r1.py` (discrimination-sentence narrowing to the item-195
standard), `edit_verify_r1.py` (B6 redesign: convergence → resolution-stability +
domain-independence), `edit_verify2_r1.py` (B4d vacuous-check fix — the dead `True`
condition replaced by a real tooth, `abs(d_half) > 1e-2`; A4 print fix). The B4d
vacuous-check fix is noted explicitly in its row. All three scripts were re-read
read-only this round; the row descriptions match what each surgery did.

**F-4 (optional) — applied: the causal clause is dropped.** Section 1's realization
sentence now ends "...has `[X_2,X_3]=0` and all brackets other than the recorded ones
zero." Dropping was chosen over restricting the clause to the cubic sector because the
restriction would add a claim about the recorded cubic `k^{(1)}_{23}` formula (appH
L1677) that this round does not re-verify, while the drop removes the imprecision
without adding content. The Section 2 reduction argument — exact from `a_0=a_1=0`
alone, the correct statement the gatekeeper verified — is untouched, and the payload's
own causal statement ("`k^{(2)}` vanishes when `a_0` or `a_1` vanishes") was already
the correct one.

**F-5 (optional) — declined, recorded reason.** `make198_r1.py` is part of the
certified pack as run; editing its docstring now would break the auditable record of
what produced the certified payload while changing no bytes and no behaviour. The
runtime output correctly prints 15 (`test_pins_r1.py`: `ALL PINS MATCH`, 15 pins; the
proposal body and saved outputs record 15), so the docstring's "fourteen content pins"
(L31) is a cosmetic stale comment. Had it been applied it would have been docstring-
only, with no behaviour or output change; it was not applied.

## Change log

Every edit from `proposal-r1.md`, itemized; the body below is `proposal-r1.md` with
exactly these corrections applied and nothing else changed (verified by an involution
check in `assemble_r2.py`: inverting the six replacements reproduces `proposal-r1.md`
byte-exactly):

1. **Top matter.** "round 1" → "round 2"; the "No gatekeeper review yet" line replaced
   by the review-r1 verdict line and the document-only / r1-pins statement.
2. **New section "Response to review-r1"** (above): one entry per finding F-1..F-5.
3. **New section "Change log"** (this section, with the assembly-reproducibility note).
4. **Result bullet 5 (F-1a).** The stability/domain clause replaced verbatim with the
   review's corrected wording; the five affected lines are re-flowed into six, all
   other words byte-identical.
5. **Section 6, "Witness resolution behaviour (diagnostic)" (F-1b).** The sentence "at
   `n≥40` the value is domain-independent to `~1%`." and the following discrimination
   sentence are replaced by the review's corrected text verbatim (the corrected text
   restates the discrimination sentence with the `~1%`-level detail, so the replacement
   consumes it rather than duplicating it); the three affected lines are re-flowed into
   five, all other words byte-identical.
6. **Section 1, last sentence (F-4).** The causal clause "which is what makes the
   `(2,3)`-sector reduction below exact" dropped; the realization sentence is kept as a
   factual statement.
7. **Verification scripts table (F-3).** Three rows added after the existing
   `edit_payload2_r1.py`/`edit_pins_r1.py`/`edit_verify3_r1.py` row.
8. **Verification scripts, after the reproduction-pack list (F-2).** The page-move
   sentence added verbatim as a standalone paragraph; noted for the integrator that the
   533 → 535 benign reflow must be recorded in the ledger entry.
9. **F-5 declined** — `make198_r1.py` untouched (reason in the F-5 entry above).
10. **No other change.** Every other claim, number, equation and section is
    byte-identical to `proposal-r1.md`; no pack file was edited or regenerated; the
    pack, the compile certificate and build_check were not re-run (the payload is
    accepted as-is on the r1 pins).

### Assembly reproducibility

- `python -X utf8 proposals/198-a-rank4-selection-datum/assemble_r2.py`
  → prints `SELFTEST PASS` then `R2 OK` with the sha1 and byte count of
  `proposal-r2.md`. The script reads `proposal-r1.md`, applies exactly the six
  replacements above with once-asserts, runs the involution check, and writes only
  `proposal-r2.md`; it touches no pack file and fails loudly on any mismatch.
"""

B5_OLD = (
    "   (`e^{is Im q}`: `1.55e-02`, stable within `0.5%` for `n≥40`, domain-independent\n"
    "   to `1%`; `e^{is tanh(Im q)}`: `4.51e-02`), so the fourth-order term, like the\n"
    "   cubic term, is preserved by the lifted family and broken by the recorded\n"
    "   witnesses. This is a finite-grid computation, not a proof for all non-lifted\n"
    "   members.\n"
)

B5_NEW = (
    "   (`e^{is Im q}`: `1.55e-02`, stable to `~1%` for `n≥40` at `R=3`/`R=4.5` and\n"
    "   domain-independent to `~1%` between them — the `R=6` scan converges more\n"
    "   slowly (`~4%` at `n=60`); `e^{is tanh(Im q)}`: `4.51e-02`), so the fourth-order\n"
    "   term, like the cubic term, is preserved by the lifted family and broken by the\n"
    "   recorded witnesses. This is a finite-grid computation, not a proof for all\n"
    "   non-lifted members.\n"
)

S1_OLD = (
    "has `[X_2,X_3]=0` and all brackets other than the recorded ones zero, which is\n"
    "what makes the `(2,3)`-sector reduction below exact.\n"
)

S1_NEW = (
    "has `[X_2,X_3]=0` and all brackets other than the recorded ones zero.\n"
)

S6_OLD = (
    "oscillatory near-diagonal integrand of `e^{is Im q}`; at `n≥40` the value is\n"
    "domain-independent to `~1%`. The discrimination claim rests on the defect being\n"
    "**nonzero** (resolution-stable), not on its magnitude.\n"
)

S6_NEW = (
    "oscillatory near-diagonal integrand of `e^{is Im q}`; at `n≥40` the value agrees\n"
    "between `R=3` and `R=4.5` to `~1%`; the `R=6` scan converges more slowly\n"
    "(`-1.489e-02` at `n=60`, `~4%` below the `R=3` value). The discrimination claim\n"
    "rests on the defect being nonzero (resolution-stable at the `~1%` level), not on\n"
    "its magnitude.\n"
)

TBL_OLD = (
    "| `edit_payload2_r1.py`, `edit_pins_r1.py`, `edit_verify3_r1.py` | Byte-surgery "
    "records of the display/split restructure, pin additions and Part D slice fix. |\n"
)

TBL_NEW = TBL_OLD + (
    "| `edit_payload_r1.py` | Discrimination-sentence narrowing to the item-195 "
    "standard (the general \"discriminates lifted from non-lifted members\" reading "
    "replaced by \"preserved by the lifted family and broken by the recorded "
    "witnesses\"). |\n"
    "| `edit_verify_r1.py` | B6 redesign: the failed convergence check replaced by "
    "resolution-stability (n=40,48,56) + domain-independence (R=3 vs R=4.5) checks. |\n"
    "| `edit_verify2_r1.py` | B4d vacuous-check fix — the dead `True` condition "
    "replaced by a real tooth, `abs(d_half) > 1e-2` (the non-integer n=1/2 member "
    "gives a nonzero defect, contrasting the integer-n machine zeros); A4 print fix "
    "(`abs(c5)`). |\n"
)

PM_OLD = (
    "   → `longest body lengths: [74, 74, 55, ...]` (no body > 90).\n"
    "\n"
    "### Splice pins\n"
)

PM_NEW = (
    "   → `longest body lengths: [74, 74, 55, ...]` (no body > 90).\n"
    "\n"
    "Page count moved 533 → 535 versus the item-197 baseline; re-compiled out-of-repo "
    "by the gatekeeper (baseline 533, spliced 535), 0 Overfull hbox in both "
    "(max 0.000pt), 0 undefined references — a benign reflow cascade of the item-196 "
    "531→533 class.\n"
    "\n"
    "### Splice pins\n"
)

REPL = [
    (TOP_OLD, TOP_NEW, 'top matter'),
    (B5_OLD, B5_NEW, 'Result bullet 5 (F-1a)'),
    (S1_OLD, S1_NEW, 'section 1 causal clause (F-4)'),
    (S6_OLD, S6_NEW, 'section 6 stability sentence (F-1b)'),
    (TBL_OLD, TBL_NEW, 'verification-scripts table (F-3)'),
    (PM_OLD, PM_NEW, 'page-move sentence (F-2)'),
]


def main():
    selftest()
    src = (root / 'proposal-r1.md').read_text(encoding='utf-8')
    out = src
    for old, new, label in REPL:
        out = replace_once(out, old, new, label)
    # involution check: inverting all six replacements must reproduce r1 byte-exactly
    inv = out
    for old, new, label in reversed(REPL):
        inv = replace_once(inv, new, old, 'inverse-' + label)
    if inv != src:
        raise AssertionError('involution check failed: inverted output != proposal-r1.md')
    # teeth: corrected content present, stale/overstated content gone
    for must in ['stable to `~1%` for `n≥40` at `R=3`/`R=4.5`',
                 'the `R=6` scan converges more slowly',
                 'Page count moved 533 → 535 versus the item-197 baseline',
                 '| `edit_verify2_r1.py` |',
                 'abs(d_half) > 1e-2']:
        if out.count(must) < 1:
            raise AssertionError('missing corrected content: %r' % must)
    for gone in ['stable within `0.5%` for `n≥40`, domain-independent',
                 'at `n≥40` the value is\ndomain-independent to `~1%`',
                 'zero, which is\nwhat makes the `(2,3)`-sector reduction below exact']:
        if out.count(gone) != 0:
            raise AssertionError('stale/overstated text still present: %r' % gone)
    # structure controls
    if not out.startswith('# Proposal 198-a-rank4-selection-datum, round 2\n'):
        raise AssertionError('bad header')
    for sect in ['## Result\n', '## Response to review-r1\n', '## Change log\n',
                 '## Special instructions for the gatekeeper\n']:
        if out.count(sect) != 1:
            raise AssertionError('section count != 1: %r (%d)' % (sect, out.count(sect)))
    dst = root / 'proposal-r2.md'
    b = out.encode('utf-8')
    dst.write_bytes(b)
    print('R2 OK: proposal-r2.md sha1 %s  %d B  %d lines'
          % (hashlib.sha1(b).hexdigest(), len(b), out.count('\n')))


if __name__ == '__main__':
    main()