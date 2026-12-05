# r3_make_proposal.py -- build proposal-r3.md from proposal-r2.md (round 3, item 169).
#
# Wording/classification corrections only: review-r2 findings 1 and 2 applied
# verbatim (notation translated to proposal-r2.md's existing ASCII conventions:
# `f star g` -> `f * g`; the snippets' other placeholders already match the
# proposal's notation), plus a minimal consistency sweep aligning the three
# further sites that repeated a retracted gloss. No new physics, no new claims,
# no script changes. Every replacement anchor is asserted to occur exactly once.
#
# Run: python scripts/run_capped.py --timeout 300 -- python -I proposals/169-rank4-product-defect-bound/r3_make_proposal.py

import sys, io

SRC = 'proposals/169-rank4-product-defect-bound/proposal-r2.md'
DST = 'proposals/169-rank4-product-defect-bound/proposal-r3.md'

raw = open(SRC, 'rb').read()
assert not raw.startswith(b'\xef\xbb\xbf'), 'source has a BOM'
assert b'\r' not in raw, 'source has CR bytes'
txt = raw.decode('utf-8')

# ---------------------------------------------------------------- header block
HEADER = (
    '**Round 3 (K=3), resuming in place.** This is round 3 of item 169. It applies\n'
    'the two actionable findings of `review-r2.md` (ACCEPT WITH REQUIRED REVISIONS)\n'
    'verbatim: finding 1 -- Result item 4 and classification row C8; finding 2 --\n'
    'Result item 2, second sentence. These are wording/classification corrections\n'
    'only: no new physics, no new claims, no script changes. A minimal consistency\n'
    'sweep aligned the three further sites that repeated a retracted gloss (section 3\n'
    'Weyl-pair bullet; claim row C6; the "Remaining open step" transfer sentence).\n'
    'All r1/r2 files -- `proposal-r1.md`, `proposal-r2.md`, `review-r1.md`,\n'
    '`review-r2.md`, `TARGET.md`, the r1 scripts and everything under `r2/` -- remain\n'
    'frozen as the audit record.'
)

# ------------------------------------------------- finding 1: Result item 4 (snippet, notation-translated)
OLD_ITEM4 = (
    '4. On this class `Q_{alpha,n} = Q` exactly (a reading of appH L170), so `C_3`\n'
    '   is **Weyl-pair-invariant**: it is not an ordering artifact.\n'
)
NEW_ITEM4 = (
    '4. On this class the quantization **operators** agree across the Weyl-pair\n'
    '   family: `Q_{alpha,n}(f) = Q(f)` exactly for every `f` of degree at most 2 in\n'
    '   `(x_0,x_1)` with smooth coefficients in `(x_2,x_3)` (appH L170), and the\n'
    '   whole degree-`<= 2` class qualifies, so the operator product `Q(f)Q(g)` is\n'
    '   Weyl-pair independent. The **symbol** of that product is not shown to be:\n'
    '   `f * g` has degree at most 4 in `x` and lies outside the class where appH\n'
    '   L170 gives the equality, and appH L174 records that the order-`Theta^3` part\n'
    '   is fixed only up to the two-parameter family of equivalences. Whether `C_3`\n'
    '   is invariant under that family is **open**; no ordering selection is made\n'
    '   here.\n'
)

# ------------------------------------------------- finding 1: classification row C8 (snippet, verbatim)
OLD_C8 = (
    '| C8 | `C_3` is Weyl-pair-invariant on this class | established *reading* of '
    'appH L170 (not re-derived) |\n'
)
NEW_C8 = (
    '| C8 | `C_3` is Weyl-pair-invariant | **open** (the operator product is '
    'Weyl-pair independent by appH L170; the symbol-level `C_3` is not, and appH '
    'L174 records the order-`Theta^3` part as fixed only up to the family) |\n'
)

# ------------------------------------------------- finding 2: Result item 2, second sentence (snippet)
OLD_ITEM2 = (
    'The per-order vanishing `[X_k, Q(f)] = i Q(Theta_kl d_l f)` of appH\n'
    '   L210-218 is exactly the linear-symbol special case of this identity.\n'
)
NEW_ITEM2 = (
    'The per-order vanishing `[X_k, Q(f)] = i Q(Theta_kl d_l f)` of appH\n'
    '   L210-218 holds for every smooth `f` of polynomial growth, so it\n'
    '   **generalises** this statement; the degree-`<= 2` restriction here is the\n'
    '   special case (as section 3 states).\n'
)

# ------------------------------------------------- sweep site A: section 3 Weyl-pair bullet tail
OLD_BULLET = (
    '  exactly; the whole degree-`<= 2` class qualifies). So `C_3` is\n'
    '  Weyl-pair-invariant.\n'
)
NEW_BULLET = (
    '  exactly; the whole degree-`<= 2` class qualifies). So the operator product\n'
    '  `Q(f)Q(g)` is Weyl-pair independent; whether the symbol-level `C_3` is\n'
    '  invariant under the family is **open** (appH L174).\n'
)

# ------------------------------------------------- sweep site B: claim row C6 gloss (disambiguated, correct direction)
OLD_C6 = (
    '| C6 | `C_3` vanishes on coordinate symbols (appH L210-218 = linear special '
    'case) | established (verified, 4x14 pairs) |\n'
)
NEW_C6 = (
    '| C6 | `C_3` vanishes on coordinate symbols (the linear special case of appH '
    'L210-218) | established (verified, 4x14 pairs) |\n'
)

# ------------------------------------------------- sweep site C: "Remaining open step" transfer sentence
OLD_TRANSFER = (
    'Findings that transfer upstream: the exact `C_3` corrections (C7) and the\n'
    'Weyl-pair invariance (C8) are inputs to step 1; the parity/termination structure\n'
    '(section 3) is the template step 1 must control for general symbols.\n'
)
NEW_TRANSFER = (
    'Findings that transfer upstream: the exact `C_3` corrections (C7) and the\n'
    'Weyl-pair-invariance question (C8, **open**) are inputs to step 1; the\n'
    'parity/termination structure (section 3) is the template step 1 must control\n'
    'for general symbols.\n'
)

REPLACEMENTS = [
    ('title+header',
     '# Proposal 169-rank4-product-defect-bound, round 2\n\nChain 4,',
     '# Proposal 169-rank4-product-defect-bound, round 3\n\n' + HEADER + '\n\nChain 4,'),
    ('finding1-item4', OLD_ITEM4, NEW_ITEM4),
    ('finding1-C8', OLD_C8, NEW_C8),
    ('finding2-item2', OLD_ITEM2, NEW_ITEM2),
    ('sweepA-bullet', OLD_BULLET, NEW_BULLET),
    ('sweepB-C6', OLD_C6, NEW_C6),
    ('sweepC-transfer', OLD_TRANSFER, NEW_TRANSFER),
]

out = txt
for name, old, new in REPLACEMENTS:
    n = out.count(old)
    assert n == 1, f'anchor {name!r} occurs {n} times, expected exactly 1'
    out = out.replace(old, new)

# ---------------------------------------------------------------- guards
# (a) retracted glosses must be gone
for bad in ['it is not an ordering artifact',
            'established *reading* of appH L170',
            'So `C_3` is\n  Weyl-pair-invariant',
            'Weyl-pair invariance (C8)',
            'appH L210-218 = linear special case',
            'is exactly the linear-symbol special case of this identity']:
    assert bad not in out, f'retracted gloss still present: {bad!r}'

# (b) corrected content must be present (snippet-derived, notation-translated)
for good in ['Weyl-pair independent',
             'is invariant under that family is **open**',
             'no ordering selection is made',
             'appH L174 records that the order-`Theta^3` part',
             '**generalises** this statement',
             'as section 3 states',
             '| C8 | `C_3` is Weyl-pair-invariant | **open**',
             'the linear special case of appH L210-218',
             'Weyl-pair-invariance question (C8, **open**)',
             '# Proposal 169-rank4-product-defect-bound, round 3']:
    assert good in out, f'corrected content missing: {good!r}'

# (c) positive control with teeth: run the SAME exactly-once guard logic on
#     corrupted near-miss anchors and require it to FIRE (raise). A guard that
#     never fires is vacuous.
def apply_one(text, old, new):
    n = text.count(old)
    if n != 1:
        raise AssertionError(f'anchor count {n} != 1')
    return text.replace(old, new)

fired = 0
for probe in ['4. On this class `Q_{alpha,n} = Q` exactly (a reading of appH L171)',
              '| C8 | `C_3` is Weyl-pair-invariant on this class | established *readings* of appH L170 (not re-derived) |',
              'Weyl-pair invariance (C9)',
              OLD_ITEM4.replace('appH L170', 'appH L1700')]:
    try:
        apply_one(out, probe, 'x')
    except AssertionError:
        fired += 1
assert fired == 4, f'positive control fired {fired}/4 times'

# (d) encoding / line-ending hygiene of the output
data = out.encode('utf-8')
assert not data.startswith(b'\xef\xbb\xbf'), 'output has a BOM'
assert b'\r' not in data, 'output has CR bytes'
assert data.decode('utf-8') == out

open(DST, 'wb').write(data)
print(f'R3MAKE OK  src={len(raw)}B  dst={len(data)}B  replacements={len(REPLACEMENTS)}')
print('anchors: exactly-once verified; retracted glosses absent; corrected content present;')
print('corrupted-anchor positive controls fired (4/4); UTF-8, no BOM, no CR.')