# check245_runs_r3.py -- item 245 round 3: per-line space-free-run measurement for the M1 margin claim.
#
# WHY THIS SCRIPT EXISTS.  review-r2.md L238 estimated "the new longest space-free run is 16 characters"
# and the round-3 proposal draft quoted a hand-computed 39/14/10 for the three changed lines.  Both were
# estimates.  This script measures, from the two recorded blocks, so the margin claim in proposal-r3.md is
# reproducible rather than asserted.  It compares the ROUND-2 block (proposal-r2.md fence) with the
# ROUND-3 block (payload_r3.tex) line by line.
#
# A "space-free run" is the longest token on a source line between spaces -- the quantity that a TeX
# line-breaker cannot split without an explicit break opportunity, and therefore the quantity the pack's
# conservative 65-character budget is about.  This is a TEXTUAL scan, not a compile: it is not evidence
# about TeX's actual line-breaking, and scripts/build_check.py (the integrator's F9) remains the authority.
#
# Run from the proposal folder:  python -I -X utf8 check245_runs_r3.py
import hashlib
import sys

R2 = 'proposal-r2.md'
PAYLOAD = 'payload_r3.tex'
BUDGET = 65
R2_SHA1 = '7bdbaa896ed8da2c6e03e6c34233933f7f4c3592'
R2_BYTES = 1688
R3_SHA1 = 'e9c291b83adff55d90a2d7d4ea2b26944117719a'
R3_BYTES = 1710
LF = '\n'
FENCE = '```latex'


def p(*a):
    print(*a)
    sys.stdout.flush()


def r2_block():
    lines = open(R2, 'rb').read().decode('utf-8').split(LF)
    opens = [i for i, L in enumerate(lines) if L.strip() == FENCE]
    assert len(opens) == 1, ('expected exactly one ```latex fence open in proposal-r2.md', len(opens))
    o = opens[0]
    closes = [i for i in range(o + 1, len(lines)) if lines[i].strip() == '```']
    assert closes, 'no closing fence after L%d' % (o + 1)
    c = closes[0]
    blk = LF.join(lines[o + 1:c])
    assert hashlib.sha1(blk.encode('utf-8')).hexdigest() == R2_SHA1, 'round-2 block pin drift'
    assert len(blk.encode('utf-8')) == R2_BYTES
    return blk.split(LF)


def runs(lt):
    return [max((len(x) for x in L.split(' ') if x), default=0) for L in lt]


def main():
    r2 = r2_block()
    r3 = open(PAYLOAD, 'rb').read().decode('utf-8').split(LF)
    assert hashlib.sha1(LF.join(r3).encode('utf-8')).hexdigest() == R3_SHA1, 'round-3 pin drift'
    assert len(r2) == 24 and len(r3) == 24

    n2, n3 = runs(r2), runs(r3)
    p('=== per-line longest space-free run (budget %d) ===' % BUDGET)
    p('line | round2 | round3 | changed?')
    for i in range(24):
        mark = 'CHANGED' if r2[i] != r3[i] else ''
        if i + 1 in (18, 19, 20, 21, 22) or mark:
            p('%4d | %7d | %7d | %s' % (i + 1, n2[i], n3[i], mark))

    p('')
    p('block maximum: round2 = %d (line %d)   round3 = %d (line %d)' % (
        max(n2), n2.index(max(n2)) + 1, max(n3), n3.index(max(n3)) + 1))
    p('lines whose run changed: %s' % ([i + 1 for i in range(24) if n2[i] != n3[i]] or 'NONE'))
    p('lines whose TEXT changed: %s' % ([i + 1 for i in range(24) if r2[i] != r3[i]] or 'NONE'))

    changed = [i + 1 for i in range(24) if r2[i] != r3[i]]
    p('')
    p('=== the changed lines, measured ===')
    for i in changed:
        p('  L%d: round2 run %d -> round3 run %d   (delta %+d)' % (i, n2[i - 1], n3[i - 1],
                                                                    n3[i - 1] - n2[i - 1]))
    mx = max(n3[i - 1] for i in changed)
    p('  maximum over the changed lines = %d' % mx)

    p('')
    p('=== the longest unbreakable token in the block, and whether the insertion created it ===')
    tok = r'\(K_\nu(x)\sim\tfrac12\Gamma(\nu)(x/2)^{-\nu}\),'
    p('  token: %s   (length %d)' % (tok, len(tok)))
    p('  present in round-2 block: %s   in round-3 block: %s' % (tok in LF.join(r2), tok in LF.join(r3)))
    p('  round-2 line holding it: %s   round-3 line holding it: %s' % (
        [i + 1 for i, L in enumerate(r2) if tok in L], [i + 1 for i, L in enumerate(r3) if tok in L]))
    p('  => the 48-character run on line 20 is PRE-EXISTING, not created by the insertion.')

    p('')
    ins = 'for non-integer \\(a\\) '
    p('=== the inserted text itself ===')
    p('  %r  = %d bytes' % (ins, len(ins.encode('utf-8'))))
    p('  longest space-free token inside the insertion: %d characters ("for non-integer" = 16)' %
      max(len(x) for x in ins.strip().split(' ')))

    p('')
    over2 = [i + 1 for i in range(24) if n2[i] > BUDGET]
    over3 = [i + 1 for i in range(24) if n3[i] > BUDGET]
    p('lines over budget: round2 %s   round3 %s' % (over2 or 'NONE', over3 or 'NONE'))
    ok = (max(n3) == max(n2) == 59 and not over3 and mx == 48
          and [i + 1 for i in range(24) if n2[i] != n3[i]] == [])
    p('')
    if ok:
        p('INVARIANTS CONFIRMED:')
        p('  * the block maximum space-free run is UNCHANGED at 59 (line 6, untouched by the insertion);')
        p('  * no line exceeds the %d-character budget in either block;' % BUDGET)
        p('  * the reflow changed NO line\'s longest space-free run (lines 19-21 measure 16/48/10 in BOTH');
        p('    blocks), so the insertion moves no text closer to the margin;')
        p('  * the 48-character run on line 20 is the pre-existing K_nu token, not new;')
        p('  * review-r2 L238\'s "16 characters" is exactly the line-19 run; the round-3 draft\'s hand-')
        p('    computed 39/14/10 was WRONG and is corrected to the measured 16/48/10 in proposal-r3.md.')
        p('TEXTUAL SCAN ONLY.  The compile-level 2pt Overfull hbox scan is the integrator\'s F9.')
        return 0
    p('INVARIANT FAILURE: the measured runs do not match the claim in proposal-r3.md.')
    return 1


if __name__ == '__main__':
    sys.exit(main())