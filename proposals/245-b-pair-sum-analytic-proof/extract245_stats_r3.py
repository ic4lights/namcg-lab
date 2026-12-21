# extract245_stats_r3.py -- item 245 round 3: mechanical re-extraction of the M2 and M3 statistics.
#
# WHY THIS SCRIPT EXISTS.  Round 2 stated the S2a invariant range as "8.0e-66..5.2e-63" (proposal-r2.md
# L479) and "8.0e-66 to 5.7e-63" (L164-165), and the S2b bound as "(<= 1.2e-59)" (L166-167).  review-r2
# findings M2 and M3 show neither matches the recorded output, and the two S2a statements disagreed with
# each other.  Round 3 corrects them.  This script re-extracts the numbers FROM THE RECORDED OUTPUT
# (explore245_f_output.txt) so the corrected figures in proposal-r3.md are reproducible by parsing rather
# than by reading prose, and so the gatekeeper can re-run the extraction instead of trusting it.
#
# It parses, it does not recompute: the numerics belong to explore245_f.py, which is unchanged this round
# and reproduces byte-identically.  Parsing the recorded output is the honest separation -- a re-run would
# test explore245_f.py, which the six-script pack already does.
#
# Run from the proposal folder:  python -I -X utf8 extract245_stats_r3.py
import re
import sys

SRC = 'explore245_f_output.txt'

# The corrected figures that proposal-r3.md asserts.
S2A_MIN = '4.154e-66'
S2A_MAX = '5.679e-63'
REL1_MAX = '5.268e-61'
S2B_OVERALL_MAX = '2.13e-59'
S2B_ROWS = {'0.25': '2.13e-59', '0.5': '0.0', '0.9': '1.22e-59'}
SCRIPT_INVARIANT = 1e-58


def p(*a):
    print(*a)
    sys.stdout.flush()


def val(s):
    """Parse a scientific-notation literal to float."""
    return float(s)


def mag(s):
    """Magnitude of a recorded literal, formatted the way the output prints it.

    The recorded S2b literals carry signs; the corrected figures in proposal-r3.md are magnitudes.
    Comparing magnitudes is the honest test -- the sign of a rounding residual is not a datum.
    """
    a = abs(val(s))
    return '0.0' if a == 0.0 else '%.2e' % a


def main():
    lines = open(SRC, 'r', encoding='utf-8').read().split('\n')

    p('=== M2: S2a term-wise reflection residuals (parsed from %s) ===' % SRC)
    resid1, rel1, mvals = [], [], []
    for L in lines:
        m = re.search(r'^\s*m=(\d+)\s+nu=([\d.]+):.*?resid1=(-?[\d.eE+-]+)\s+resid2=(-?[\d.eE+-]+)\s+REL1=(-?[\d.eE+-]+)', L)
        if m:
            mvals.append(int(m.group(1)))
            resid1.append(m.group(3))
            rel1.append(m.group(5))
    assert len(resid1) == 8, ('expected 8 S2a rows (m=1..8), found', len(resid1))
    p('  rows parsed: m = %s' % mvals)
    for i, r in enumerate(resid1, 1):
        p('    m=%d  resid1 = %s' % (i, r))
    a = [val(r) for r in resid1]
    mn, mx = min(a, key=abs), max(a, key=abs)
    p('  min |resid1| = %.3e   (recorded literal %s)' % (abs(mn), resid1[a.index(mn)]))
    p('  max |resid1| = %.3e   (recorded literal %s)' % (abs(mx), resid1[a.index(mx)]))
    rl = [abs(val(r)) for r in rel1]
    p('  max |REL1|   = %.3e   (recorded literal %s)' % (max(rl), rel1[rl.index(max(rl))]))
    p('')
    p('  CORRECTED RANGE asserted in proposal-r3.md: %s ... %s' % (S2A_MIN, S2A_MAX))
    ok_min = ('%.3e' % abs(mn)) == S2A_MIN or abs(abs(mn) - val(S2A_MIN)) / val(S2A_MIN) < 5e-4
    ok_max = ('%.3e' % abs(mx)) == S2A_MAX or abs(abs(mx) - val(S2A_MAX)) / val(S2A_MAX) < 5e-4
    ok_rel = ('%.3e' % max(rl)) == REL1_MAX or abs(max(rl) - val(REL1_MAX)) / val(REL1_MAX) < 5e-4
    p('  min endpoint matches: %s' % ok_min)
    p('  max endpoint matches: %s' % ok_max)
    p('  REL1 max matches the unchanged "<= 5.3e-61": %s (recorded %.3e <= 5.3e-61: %s)'
      % (ok_rel, max(rl), max(rl) <= 5.3e-61))
    p('')
    p('  The round-2 figure "8.0e-66" appears in the S2a block: %s'
      % any('8.0e-66' in L or '8.01e-66' in L for L in lines[14:31]))
    p('  The round-2 figure "5.2e-63" appears in the S2a block: %s'
      % any('5.2e-63' in L for L in lines[14:31]))
    p('  (8.01e-64 IS present -- it is the m=3 value, which is where the round-2 figure came from.)')

    p('')
    p('=== M3: S2b sign-constancy residuals (parsed from %s) ===' % SRC)
    rows = {}
    for L in lines:
        m = re.match(r'^\s*a=([\d.]+):\s*m=1,2,3,7,50\s*->\s*\[(.*)\]\s*$', L)
        if m:
            vals = re.findall(r"'([^']+)'", m.group(2))
            assert len(vals) == 5, ('expected 5 values in row a=%s' % m.group(1), len(vals))
            rows[m.group(1)] = vals
    assert set(rows) == set(S2B_ROWS), ('rows parsed', sorted(rows))
    overall = 0.0
    overall_at = None
    for akey in sorted(rows, key=float):
        v = rows[akey]
        mx = max(v, key=lambda s: abs(val(s)))
        mm = mag(mx)
        p('  a=%-5s values %s' % (akey, v))
        p('           recorded max-magnitude literal %s  ->  magnitude %s' % (mx, mm))
        p('           row max abs asserted in proposal-r3.md: %s   match: %s' % (S2B_ROWS[akey], mm == S2B_ROWS[akey]))
        assert mm == S2B_ROWS[akey], ('row max mismatch at a=%s' % akey, mm, S2B_ROWS[akey])
        if abs(val(mx)) > overall:
            overall = abs(val(mx))
            overall_at = (akey, mm)
    p('')
    p('  OVERALL maximum absolute value = %s  (at a=%s)' % (overall_at[1], overall_at[0]))
    p('  asserted in proposal-r3.md: %s   match: %s' % (S2B_OVERALL_MAX, overall_at[1] == S2B_OVERALL_MAX))
    assert overall_at[1] == S2B_OVERALL_MAX
    p('  the script\'s own printed invariant "<= %g absolute at dps=60" holds: %s'
      % (SCRIPT_INVARIANT, overall <= SCRIPT_INVARIANT))
    assert overall <= SCRIPT_INVARIANT
    p('  the round-2 figure "1.2e-59" is the a=0.9 ROW max, not the overall max: %s'
      % (S2B_ROWS['0.9'] == '1.22e-59' and val(S2B_ROWS['0.9']) < overall))

    p('')
    ok = ok_min and ok_max and ok_rel
    if ok:
        p('M2/M3 EXTRACTION CONFIRMED: the corrected figures in proposal-r3.md are what the recorded')
        p('output contains.  S2a %s ... %s absolute, REL1 <= 5.3e-61;  S2b overall max %s'
          % (S2A_MIN, S2A_MAX, S2B_OVERALL_MAX))
        return 0
    p('M2/M3 EXTRACTION FAILURE: proposal-r3.md does not match the recorded output.')
    return 1


if __name__ == '__main__':
    sys.exit(main())