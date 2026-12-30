# -*- coding: utf-8 -*-
"""Package 321 ROUND 6: verification of the three record corrections.

review-r5.md (ACCEPT WITH REQUIRED REVISIONS, MILESTONE none, FLAGS none,
PROGRESS improving, OPEN 0/0) requires three wording corrections before
integration and offers two optional trivial items.  Round 6 is a record-only
round: no payload byte, no script byte of r1-r5, and no manuscript byte
changes.  This script supplies the numbers the corrections ship, each from
my own re-run on the r5 grid, so no number is carried on the gatekeeper's
word alone:

  (1) Minor 2 -- the "exactly the y_0-integer settings" gloss at
      proposal-r5.md L362-363 is not a biconditional.  Counts verified here:
      the r5 scan holds 27,439 H1-true settings; 689 give J == Q; of these the
      mathematically integer-y_0 settings number 704 (exact-arithmetic test
      n(100-ci) % 200 == 0, since y_0 = n(1-c)/2), and 15 of the 704 do NOT
      give J == Q because the float y_0 lands a few ulps BELOW the integer, so
      floor() drops a site, u* ~ 1 and J = 1 - S(1) != Q.  704 = 689 + 15 is
      asserted.  Also asserted: none of the 15 is an exact-vs-measured
      disagreement, and the 689 decompose as 683 float-integral plus 6 landing
      an ulp ABOVE the integer (the gatekeeper's decomposition), with
      |u* - (1 - 1/delta_s)| <= 1e-15 on those 6.

  (2) Minor 1 -- the range condition 0 <= S <= 1 is load-bearing for the
      left-end identity "jump = 1 - S(u*)" (without it the component is
      |1 - S(u*)|).  Verified here by my own re-run on my own grid: the step
      S(t) = 2t satisfies all three conditions as r5 stated (star) -- S(0) = 0,
      nondecreasing, M_1-Lipschitz with M_1 = 2 -- yet S(1) = 2 > 1 violates
      the range condition, and the criterion then disagrees with the measured
      (L1) outcome at a large fraction of settings.  The in-range control
      S(t) = 0.9 t (S(1) = 0.9, same shape) disagrees only at the documented
      floating-point corner.  This isolates the range condition as the real
      hypothesis dependency and records that H2 already states 0 <= S <= 1
      (payload_src_r3.tex line 27; proposal-r3.md L334), so correction 1
      records an existing hypothesis rather than adding one.

  (3) Trivial (a) -- the witness delta_s at proposal-r5.md L417 is rendered
      25.1 by %.1f; the exact value is 0.66 x 38 = 25.08, and the same
      parenthetical's y_0 = 6.46 and y_1 = 31.54 satisfy 31.54 - 6.46 = 25.08.
      Verified in exact rational arithmetic here, together with the witness's
      other printed values.

Writes nothing outside this folder (the capture out-record-r6.txt is made by
shell redirection).  Run from the repository root:

    python -I -B proposals/321-a-c2-spectral-bound/record_check_321r6.py

Exit 0 with "ALL ROUND-6 RECORD CHECKS COMPLETE" on success.
"""
import math
import os
import sys
from fractions import Fraction

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import numpy as np  # noqa: E402
from mc_321r3 import _collar, compact_chi_step, m_of  # noqa: E402


def pack_step(t):
    """S(t) = 0.9(3t^2 - 2t^3) + 0.05 t; identical to criterion_check_321r5.py."""
    t = np.clip(np.asarray(t, dtype=float), 0.0, 1.0)
    return 0.9 * t * t * (3.0 - 2.0 * t) + 0.05 * t


def h1_true(n, m, c):
    y0, y1, _ = _collar(n, c)
    return bool((m + 1 < y0) and (n - m - 2 > y1))


M1 = 1.40
_lines = []


def W(s=''):
    _lines.append(s)
    print(s)


def sha(b):
    import hashlib
    return hashlib.sha256(b).hexdigest()


# ------------------------------------------------------------------ helpers
def scan(step, m1, tag):
    """One grid scan; returns the per-setting records and the aggregate counts."""
    recs = []
    for n in range(16, 400):
        for ci in range(5, 78):
            c = ci / 100.0
            if c * n < 1.0:
                continue
            m = m_of(n, 0.1)
            if not h1_true(n, m, c):
                continue
            y0, y1, ds = _collar(n, c)
            us = (y1 - (math.floor(y0) + 1)) / ds
            t = 1.0 - 1.0 / ds
            J = 1.0 - float(step(us))
            Q = 1.0 - float(step(t))
            chi, _, _, _ = compact_chi_step(n, c, step)
            sup = float(np.abs(np.diff(chi)).max())
            bound = m1 / ds
            ef = J > bound
            cf = Q > bound
            mf = sup > bound + 1e-12
            y0_exact = Fraction(n, 2) - Fraction(ci, 100) * Fraction(n, 2)
            recs.append(dict(n=n, ci=ci, c=c, y0=y0, y1=y1, ds=ds, us=us,
                             J=J, Q=Q, bound=bound, sup=sup, ef=ef, cf=cf, mf=mf,
                             int_exact=(y0_exact.denominator == 1),
                             int_float=bool(float(y0).is_integer())))
    return recs


def counts(recs):
    d = {}
    d['n_set'] = len(recs)
    d['eq'] = sum(1 for r in recs if abs(r['J'] - r['Q']) <= 1e-15)
    d['lt'] = sum(1 for r in recs if abs(r['J'] - r['Q']) > 1e-15)
    d['int_exact'] = sum(1 for r in recs if r['int_exact'])
    d['eq_and_int_exact'] = sum(1 for r in recs
                                if r['int_exact'] and abs(r['J'] - r['Q']) <= 1e-15)
    d['int_exact_not_eq'] = sum(1 for r in recs
                                if r['int_exact'] and abs(r['J'] - r['Q']) > 1e-15)
    d['eq_and_not_int_exact'] = sum(1 for r in recs
                                    if not r['int_exact'] and abs(r['J'] - r['Q']) <= 1e-15)
    d['float_int'] = sum(1 for r in recs if r['int_float'])
    d['eq_and_float_int'] = sum(1 for r in recs
                                if r['int_float'] and abs(r['J'] - r['Q']) <= 1e-15)
    d['eq_and_not_float_int'] = sum(1 for r in recs
                                    if not r['int_float'] and abs(r['J'] - r['Q']) <= 1e-15)
    d['dis_exact'] = sum(1 for r in recs if r['ef'] != r['mf'])
    d['dis_cons'] = sum(1 for r in recs if r['cf'] != r['mf'])
    d['exact_only'] = sum(1 for r in recs if r['ef'] and not r['cf'])
    d['cons_only'] = sum(1 for r in recs if r['cf'] and not r['ef'])
    d['both'] = sum(1 for r in recs if r['ef'] and r['cf'])
    d['neither'] = sum(1 for r in recs if not r['ef'] and not r['cf'])
    return d


def main():
    W('Package 321 round 6: verification of the three record corrections')
    W('=' * 74)

    # ---- (0) the pins this round depends on --------------------------------
    # PINS_R5: the four r5 artifacts as recorded in proposal-r5.md's own
    # supersession table (an earlier, independently written record), plus
    # proposal-r5.md itself, whose size and hash prefix review-r5.md pins.
    PINS_R5 = {
        'pin_check_321r5.py': (14818, '0fb44717bd466ae7b8dd113d9c438882ff2f7c966ac64229775e64e93f45f58d'),
        'out-pins-r5.txt': (8651, 'a4610e69031d1ddcf5b176d3dba621574b7a0158ae514fc4452b6034af9a2828'),
        'criterion_check_321r5.py': (10108, '8acf1a81cba5c0502ee9df700cb821136b272e293f295c27c790ce3aa02370e1'),
        'out-criterion-r5.txt': (4439, '2fb0d4726cca37de9bf2b62bb59e5a2ea154f1889596e0260341cc1ac0ff0b3b'),
        'payload_src_r3.tex': (6850, '8e71c16d714f19a78a4030f3bbe0fe5a93231eae0cae8eef8baa1bb7093c7c22'),
        'mc_321r3.py': (20333, '37c37728aa6488e7f662d28fde034a0ca27a49df3ef9d4200c3223b9f270c667'),
        'explore_321r2.py': (14976, '3106efc316a20e1d2c10f1c6243bb9f35463d47510c331b5c14f0deaf1e4044c'),
        'review-r4.md': (42588, '20690be55d984f1a87a5b996a564fdd2434586c7102fdb07ee1bfd11f4a30431'),
    }
    W('')
    W('(0) inputs this round reads: asserted against the pins recorded in')
    W('    proposal-r5.md / review-r4.md (an earlier record), not self-referentially')
    for f, (ln, h) in sorted(PINS_R5.items()):
        b = open(os.path.join(HERE, f), 'rb').read()
        assert (len(b), sha(b)) == (ln, h), 'PIN MISMATCH %s' % f
        W('    MATCH       %-26s %9d B  %s' % (f, len(b), h))
    b = open(os.path.join(HERE, 'proposal-r5.md'), 'rb').read()
    assert len(b) == 86371 and sha(b).startswith('5a50ba3193f3302e'), (len(b), sha(b))
    W('    MATCH       %-26s %9d B  %s  (size + hash prefix as pinned by review-r5.md)'
      % ('proposal-r5.md', len(b), sha(b)))
    b = open(os.path.join(HERE, 'review-r5.md'), 'rb').read()
    assert len(b) == 25602, len(b)
    W('    recorded      %-26s %9d B  %s  (first pinned in proposal-r6.md)'
      % ('review-r5.md', len(b), sha(b)))

    # ---- (1) Minor 2: the 704 / 15 / 689 counts ----------------------------
    W('')
    W('(1) Minor 2: J == Q is not a biconditional in "y_0 integer"')
    recs = scan(pack_step, M1, 'pack')
    d = counts(recs)
    W('    grid: n = 16..399, c in {0.05,...,0.77}, delta_s >= 1, H1 true;')
    W('    pack builder + pack non-gluing step (M_1 = 1.40)')
    W('    settings scanned: %d' % d['n_set'])
    W('    J == Q at %d;  J < Q at %d' % (d['eq'], d['lt']))
    W('    fire classes: both %d;  exact-only %d;  conservative-only %d;  neither %d'
      % (d['both'], d['exact_only'], d['cons_only'], d['neither']))
    W('    exact-form vs measured disagreements: %d;  conservative-form vs measured: %d'
      % (d['dis_exact'], d['dis_cons']))
    assert d['both'] == 21446 and d['exact_only'] == 0, d
    assert d['cons_only'] == 445 and d['neither'] == 5548, d
    assert d['dis_exact'] == 2 and d['dis_cons'] == 447, d
    W('    => the r5 headline counts reproduce exactly (asserted): necessity holds')
    W('       pointwise (0 exact-only) and sufficiency fails 445 times.')
    W('    mathematically integer y_0 (exact: n(100-ci) %% 200 == 0): %d' % d['int_exact'])
    W('    float-integral y_0 (float(y_0).is_integer()): %d' % d['float_int'])
    W('')
    W('    integer-y_0 decomposition:')
    W('      integer-y_0 AND J == Q              : %d' % d['eq_and_int_exact'])
    W('      integer-y_0 AND J != Q              : %d' % d['int_exact_not_eq'])
    W('      non-integer-y_0 AND J == Q          : %d' % d['eq_and_not_int_exact'])
    W('      float-integral y_0 AND J == Q       : %d' % d['eq_and_float_int'])
    W('      non-float-integral y_0 AND J == Q   : %d' % d['eq_and_not_float_int'])
    assert d['n_set'] == 27439, d['n_set']
    assert d['eq'] == 689, d['eq']
    assert d['lt'] == 26750, d['lt']
    assert d['int_exact'] == d['eq_and_int_exact'] + d['int_exact_not_eq']
    assert d['int_exact_not_eq'] == 15, d['int_exact_not_eq']
    assert d['eq_and_int_exact'] == 689, d['eq_and_int_exact']
    assert d['eq_and_not_int_exact'] == 0, d['eq_and_not_int_exact']
    assert d['eq_and_float_int'] + d['eq_and_not_float_int'] == 689
    W('')
    W('    => 704 = 689 + 15 asserted;  no non-integer-y_0 setting gives J == Q.')

    # the 15 individually
    bad = [r for r in recs if r['int_exact'] and abs(r['J'] - r['Q']) > 1e-15]
    assert len(bad) == 15
    W('')
    W('    the %d integer-y_0 settings with J != Q, individually:' % len(bad))
    n_below = n_above = 0
    for r in bad:
        k = round(r['y0'])
        gap = r['y0'] - k
        if gap < 0:
            n_below += 1
        else:
            n_above += 1
        W('      n=%-4d c=%.2f  y_0 = %r  (integer %d, float sits %.3e %s)'
          % (r['n'], r['c'], r['y0'], k, abs(gap), 'below' if gap < 0 else 'above'))
        W('              floor drops a site: u* = %r ~ 1, J = %r, Q = %r, bound = %r'
          % (r['us'], r['J'], r['Q'], r['bound']))
        assert r['ef'] == r['mf'], (r['n'], r['c'], 'exact-vs-measured disagreement')
    W('    float y_0 below the integer at %d of the 15, above at %d.' % (n_below, n_above))
    gaps15 = [abs(r['y0'] - round(r['y0'])) for r in bad]
    umax15 = max(1.0 - r['us'] for r in bad)
    n_dsinex = 0
    for r in bad:
        ds_exact = Fraction(r['ci'], 100) * r['n']
        assert Fraction(r['ds']) != ds_exact, (r['n'], r['c'], 'delta_s exact?')
        n_dsinex += 1
    W('    gap range %.4g .. %.4g;  max (1 - u*) = %.4g;  delta_s = c*n not exactly'
      % (min(gaps15), max(gaps15), umax15))
    W('    representable at %d of the 15 (asserted): the same float evaluation of' % n_dsinex)
    W('    y_0 = n/2 - (cn)/2 that produces the branch-shift corners, rounding the')
    W('    other way (below the integer instead of above).')
    W('    NONE of the 15 is an exact-vs-measured disagreement (asserted per setting):')
    n_jle = sum(1 for r in bad if r['J'] <= r['bound'])
    n_jgt = len(bad) - n_jle
    n_cons_only = sum(1 for r in bad if r['cf'] and not r['ef'])
    n_both = sum(1 for r in bad if r['ef'] and r['cf'])
    W('      J <= bound (exact form says (L1) holds, measurement agrees): %d' % n_jle)
    W('      J >  bound (exact form says (L1) fails; the shifted stencil also')
    W('                 measures sup > bound, so they agree):              %d' % n_jgt)
    W('      of these, conservative-only fires: %d;  both forms fire: %d'
      % (n_cons_only, n_both))
    W('    (review-r5 records "all have J <= bound"; measured here it holds at %d of'
      % n_jle)
    W('     the 15, the other %d firing in both forms.  The load-bearing claim -- none' % n_jgt)
    W('     is an exact-vs-measured disagreement -- holds at all 15, so the correction')
    W('     wording and the "2 corners" count are unaffected either way.)')

    # the 6 ulp-above settings inside the 689
    six = [r for r in recs if r['int_exact'] and not r['int_float']
           and abs(r['J'] - r['Q']) <= 1e-15]
    W('')
    W('    the %d integer-y_0 settings inside the 689 whose float y_0 is not'
      % len(six))
    W('    float-integral (landing an ulp ABOVE the integer):')
    for r in six:
        k = round(r['y0'])
        W('      n=%-4d c=%.2f  y_0 = %r  (integer %d, +%.3e);  |u* - (1-1/ds)| = %.3e'
          % (r['n'], r['c'], r['y0'], k, r['y0'] - k, abs(r['us'] - (1.0 - 1.0 / r['ds']))))
        assert r['y0'] > k, (r['n'], r['c'], r['y0'])
        assert abs(r['us'] - (1.0 - 1.0 / r['ds'])) <= 1e-15
    assert d['eq_and_float_int'] == 683, d['eq_and_float_int']
    assert d['eq_and_not_float_int'] == 6, d['eq_and_not_float_int']
    W('    => 689 = 683 (float-integral) + 6 (ulp above), as review-r5 records.')

    # ---- (2) Minor 1: the range condition is load-bearing ------------------
    W('')
    W('(2) Minor 1: S(t) = 2t is in (star) as r5 stated it, and the criterion fails')
    W('    S(t) = 2t: S(0) = 0; nondecreasing; |S\'| = 2 = M_1 (Lipschitz).')
    W('    It violates the range condition: S(1) = 2 > 1.  Criterion as written')
    W('    (1 - S(u*) > M_1/delta_s) uses the left-end jump 1 - S(u*), which is the')
    W('    absolute value of the first difference only when S(u*) <= 1.')
    lin2 = lambda t: 2.0 * np.asarray(t, dtype=float)
    recs2 = scan(lin2, 2.0, 'lin2')
    d2 = counts(recs2)
    W('    my grid, %d H1-true settings:' % d2['n_set'])
    W('      exact-form disagreements with the measured (L1) outcome: %d of %d'
      % (d2['dis_exact'], d2['n_set']))
    W('      conservative-form disagreements: %d of %d' % (d2['dis_cons'], d2['n_set']))
    W('    controls on the same grid:')
    lin09 = lambda t: 0.9 * np.asarray(t, dtype=float)
    recs3 = scan(lin09, 0.9, 'lin09')
    d3 = counts(recs3)
    dis3 = [r for r in recs3 if r['ef'] != r['mf']]
    for r in dis3:
        W('      the S = 0.9t disagreement: n=%d c=%.2f  y_0 = %r  delta_s = %r'
          % (r['n'], r['c'], r['y0'], r['ds']))
        W('        J = %r > bound = %r while measured sup = %r (the shifted stencil'
          % (r['J'], r['bound'], r['sup']))
        W('        lands on the bound): the same float-corner family, not a criterion')
        W('        failure; y_0 integral and delta_s inexact.')
        assert float(r['y0']).is_integer()
        assert Fraction(r['ds']) != Fraction(r['ci'], 100) * r['n']
    W('      S(t) = 0.9 t (in range, S(1) = 0.9): exact-form disagreements %d of %d'
      % (d3['dis_exact'], d3['n_set']))
    W('      pack step (in range, S(1) = 0.95):  exact-form disagreements %d of %d'
      % (d['dis_exact'], d['n_set']))
    assert d2['dis_exact'] > 0.5 * d2['n_set'], d2['dis_exact']
    assert d3['dis_exact'] <= 2, d3['dis_exact']
    assert d['dis_exact'] == 2, d['dis_exact']
    W('    => the out-of-range step breaks the criterion at %.1f%% of settings while'
      % (100.0 * d2['dis_exact'] / d2['n_set']))
    W('       both in-range controls stay at the documented floating-point corners.')
    W('       The range condition 0 <= S <= 1 is the real hypothesis dependency, and')
    W('       H2 already states it (payload_src_r3.tex line 27: "S(0)=0, S(1)=1 and')
    W('       0<=S<=1"; proposal-r3.md L334), so correction 1 records an existing')
    W('       hypothesis rather than adding one.')

    # ---- (3) Trivial (a): the witness delta_s ------------------------------
    W('')
    W('(3) Trivial (a): witness n = 38, c = 0.66 in exact arithmetic')
    n, c = 38, 0.66
    ds_x = Fraction('0.66') * n
    y0_x = Fraction(n, 2) - ds_x / 2
    y1_x = Fraction(n, 2) + ds_x / 2
    W('    exact:  delta_s = 0.66 x 38 = %s = %.2f' % (ds_x, float(ds_x)))
    W('            y_0 = %.2f   y_1 = %.2f   y_1 - y_0 = %.2f'
      % (float(y0_x), float(y1_x), float(y1_x - y0_x)))
    assert ds_x == Fraction(2508, 100)
    assert y1_x - y0_x == ds_x
    assert '%.2f' % float(y1_x) == '31.54' and '%.2f' % float(y0_x) == '6.46'
    assert '%.2f' % float(ds_x) == '25.08'
    assert '%.1f' % float(ds_x) == '25.1'
    W('    asserted: 31.54 - 6.46 = 25.08 = delta_s exactly; the r5 parenthetical\'s')
    W('              "25.1" is the %.1f rendering of the same value.')
    y0, y1, ds = _collar(n, c)
    m = m_of(n, 0.1)
    us = (y1 - (math.floor(y0) + 1)) / ds
    S = pack_step
    J = 1.0 - float(S(us))
    Q = 1.0 - float(S(1.0 - 1.0 / ds))
    bound = M1 / ds
    chi, _, _, _ = compact_chi_step(n, c, S)
    sup = float(np.abs(np.diff(chi)).max())
    W('    float builder: y_0 = %r  y_1 = %r  delta_s = %r' % (y0, y1, ds))
    W('    u* = %.9f  J = %.9f  bound = %.9f  Q = %.9f  sup = %.9f  m = %d'
      % (us, J, bound, Q, sup, m))
    W('    H1: m+1 = %d < y_0 = %.2f  and  n-m-2 = %d > y_1 = %.2f' % (m + 1, y0, n - m - 2, y1))
    assert abs(ds - 25.08) < 1e-12
    assert abs(y0 - 6.46) < 1e-12 and abs(y1 - 31.54) < 1e-12
    assert abs(us - 0.978468900) < 5e-10
    assert abs(J - 0.052310277) < 5e-10
    assert abs(bound - 0.055821372) < 5e-10
    assert abs(Q - 0.056172003) < 5e-10
    assert abs(sup - 0.055707270) < 5e-10
    assert J <= bound < Q and sup < Q
    assert (m + 1 < y0) and (n - m - 2 > y1)
    W('    all six printed witness values re-confirmed against the floats; the r5')
    W('    inequalities J <= bound < Q, sup < Q and H1 hold.')

    # ---- (4) Minor 3: the A/B counts, traced -------------------------------
    W('')
    W('(4) Minor 3: the A/B construction counts are survivor counts in the record')
    rv = open(os.path.join(HERE, 'review-r4.md'), 'r', encoding='utf-8').read().splitlines()
    l70 = rv[69]
    l186 = rv[185]
    assert 'A` fires at **13 of 15**' in l70 and 'B` at **15 of 15**' in l70, l70[:80]
    assert '3 of 12 for the researcher' in l186 and '2 of 15 for my `A`' in l186 \
        and '0 of 15 for my `B`' in l186, l186[:80]
    W('    review-r4.md L70 (fire counts, verbatim fragment):')
    W('      "%s"' % l70[l70.index('2. **'):l70.index('2. **') + 120].replace(u'\u2014', '--'))
    W('    review-r4.md L186 (survivor counts, verbatim fragment; the source line')
    W('    carries two em dashes, rendered here as -- so the capture stays ASCII):')
    W('      "%s"' % l186[l186.index('The survivor count'):][:150].replace(u'\u2014', '--'))
    W('    => 13 of 15 (A fires), 15 of 15 (B fires); complements 2 of 15 and 0 of 15')
    W('       are survivors.  15 - 13 = 2 and 15 - 15 = 0 asserted; the pack step\'s')
    W('       9 fires of 12 leave 3 survivors.  Correction 3 states the counts in one')
    W('       frame with the complements labelled.')
    assert 15 - 13 == 2 and 15 - 15 == 0 and 12 - 9 == 3

    W('')
    W('ALL ROUND-6 RECORD CHECKS COMPLETE')


if __name__ == '__main__':
    main()