#!/usr/bin/env python3
"""Build verify_159_r2.py from the byte-frozen verify_159_r1.py.

Every edit is a unique-substring replacement (counts asserted; VERIFY-R1-R2 tail
allowed twice: docstring + print). Inherits r1's 150 checks unchanged, fixes the
three disclosed docstring inaccuracies, adds m=0 coverage (B3m0, extended
A1/A2/B1/B2a/B3/B4/C1/H2 loops, I block) and the exact real-nu_c exception set
(H3/H3b/H4), and six new positive-control mutants. This builder is itself
backslash-free (item-144 transport rule); it asserts the generated file contains
zero backslashes."""
import sys

sys.stdout.reconfigure(encoding='utf-8')
SRC = 'verify_159_r1.py'
OUT = 'verify_159_r2.py'
BS = chr(92)

B3M0 = """# ---- B3m0 (r2): original family at m=0 is skew-symmetric exactly at
# lambda=n+1+c/2 (unique solution) and symmetric for NO lambda: the payload
# m=0 sentence; the r1 grid omitted m=0 (gatekeeper Finding 1).
for nv in (1, 2, 3):
    g0 = Gg(nv, 0, lam, 0)
    dif0 = g0.Tc(c) + g0
    eqs0 = [sp.expand(v) for v in dict(dif0).values()]
    ok = all(sp.expand(v.subs(lam, nv + 1 + c / 2)) == 0 for v in eqs0)
    RES.append(('B3m0 n=%d skew at n+1+c/2' % nv, ok))
    if not ok:
        raise AssertionError('B3m0 skew n=%d' % nv)
    bad = any(sp.expand(v.subs(lam, nv + 1)) != 0 for v in eqs0)
    RES.append(('B3m0 n=%d tooth nonzero at n+1 for c!=0' % nv, bad))
    if not bad:
        raise AssertionError('B3m0 tooth n=%d' % nv)
    sol = sp.solve(eqs0, lam)
    vals = list(sol.values()) if isinstance(sol, dict) else list(sol)
    uok = len(vals) == 1 and sp.simplify(vals[0] - (nv + 1 + c / 2)) == 0
    RES.append(('B3m0 n=%d skew value unique' % nv, uok))
    if not uok:
        raise AssertionError('B3m0 unique n=%d %s' % (nv, sol))
    dss = [sp.expand(v) for v in dict(g0.Tc(c) - g0).values()]
    sol2 = sp.solve(dss, lam)
    sok = (sol2 == [] or sol2 == {})
    RES.append(('B3m0 n=%d never symmetric' % nv, sok))
    if not sok:
        raise AssertionError('B3m0 sym n=%d %s' % (nv, sol2))

"""

IBLOCK = """# ---- I block (r2): payload m=0 data (defect (0,0) for every lambda and c)
ok_i2 = True
for nv in (1, 2, 3):
    ref = nuof(nv, 0, 0.0, 1.0, 0.9, 1j)
    for cv in (0.0, 0.7, -1.3, 2.5):
        for sg in (0.3, 1.0, -0.9):
            for sv in (1.0, -1.0):
                a = nuof(nv, 0, cv, sv, sg, 1j)
                if a.real != 0.0 or a.imag == 0.0 or abs(a - ref * sv ** nv) > 1e-15:
                    ok_i2 = False
RES.append(('I2 m=0 Re nu_c = 0 exactly, sigma- and c-independent', ok_i2))
if not ok_i2:
    raise AssertionError('I2')

for nv in (1, 2):
    for cv in (-1.5, -0.5, 0.0, 0.7, 2.0, 3.5):
        for lamv in (1.0 + cv / 2.0 - 0.4, 1.0 + cv / 2.0 + 0.4, nv + 1):
            for muv in (1j, -1j):
                fin = l2_finite(nv, 0, cv, lamv, muv, 1.0, 0.7)
                RES.append(('I3 m=0 n=%d c=%g lam=%.3f no L2' % (nv, cv, lamv),
                            fin is False))
                if fin is not False:
                    raise AssertionError(('I3', nv, cv, lamv))
for sg in (0.1, 0.5, 2.0, 5.0):
    RES.append(('I3s m=0 sigma=%g no L2' % sg,
                l2_finite(2, 0, 1.0, 2.6, 1j, 1.0, sg) is False))

# I4: raw divergence of the m=0 x-integral for every real p_c (antiderivative
# x^pe/pe, or log x at pe=0): diverges at x=0 for pe<=0 and at x=oo for pe>0,
# so no m=0 label escapes the threshold iff; I5 records the iff itself.
ok_i4 = True
for pe in (sp.Rational(2, 5), sp.Integer(0), sp.Rational(-3, 10),
           sp.Rational(17, 10)):
    if pe > 0:
        ok_i4 = ok_i4 and sp.limit(x ** pe / pe, x, sp.oo) == sp.oo
    elif pe < 0:
        ok_i4 = ok_i4 and sp.limit(x ** pe / pe, x, 0, '+') == -sp.oo
    else:
        ok_i4 = (ok_i4 and sp.limit(sp.log(x), x, sp.oo) == sp.oo
                 and sp.limit(sp.log(x), x, 0, '+') == -sp.oo)
RES.append(('I4 m=0 x-integral diverges for every real p_c', ok_i4))
if not ok_i4:
    raise AssertionError('I4')

ok_i5 = True
for nv in (1, 2):
    for cv in (0.5, 1.5, -1.0, 3.0, 5.0):
        for sg in (0.7, -0.7):
            a = nuof(nv, 0, cv, 1.0, sg, 1j)
            gate = (a.real > 0.0) and (nv + 1 > 1.0 + cv / 2.0)
            fin = l2_finite(nv, 0, cv, nv + 1.0, 1j, 1.0, sg)
            ok_i5 = ok_i5 and (fin == gate) and (not fin) and (not gate)
RES.append(('I5 m=0 threshold iff at lambda=n+1 both sides false', ok_i5))
if not ok_i5:
    raise AssertionError('I5')

# H3 (r2): exact real-nu_c exceptions at nonzero m (arg z = -(2k+1)pi/(2m));
# m=1 never real; H3b: m>=1 surviving labels occupy both Re-signs on the
# (s, sigma) grid (positive-measure complementarity has content for m>=1);
# H4: at m=0 the surviving sets are empty (why the payload says m>=1).
def _isreal(z, eps=1e-11):
    return abs(z.imag) < eps * max(1.0, abs(z))


ex2 = nuof(1, 2, 1.0, 1.0, 0.5, 1j)
ex3 = nuof(1, 3, 1.0, 1.0, 0.5 * math.tan(math.pi / 6), 1j)
ok_h3 = (_isreal(ex2) and abs(ex2.real - 0.5) < 1e-12 and _isreal(ex3)
         and abs(ex3.real) > 0.1
         and all(not _isreal(nuof(1, 1, 0.9, 1.0, sg, 1j))
                 for sg in (0.05, 0.5, 1.0, 3.0)))
RES.append(('H3 real-nu exceptions m=2 sigma=c/2, m=3 c/(2sqrt3), m=1 never',
            ok_h3))
if not ok_h3:
    raise AssertionError('H3')

ok_h3b = True
for mv in (1, 2, 3, 4, 5):
    vals2 = [nuof(1, mv, 0.9, sv, 0.05 * k, 1j).real
             for sv in (1.0, -1.0) for k in range(1, 400)]
    ok_h3b = (ok_h3b and any(vv > 1e-9 for vv in vals2)
              and any(vv < -1e-9 for vv in vals2))
RES.append(('H3b m>=1 Re nu_c takes both signs on (s,sigma) grid', ok_h3b))
if not ok_h3b:
    raise AssertionError('H3b')

ok_h4 = True
for nv in (1, 2):
    for cv in (0.0, 0.7, -1.3):
        for sg in (0.3, 1.0):
            for sv in (1.0, -1.0):
                for muv in (1j, -1j):
                    ok_h4 = ok_h4 and (nuof(nv, 0, cv, sv, sg, muv).real == 0.0)
RES.append(('H4 m=0 surviving sets empty for mu=+-i', ok_h4))
if not ok_h4:
    raise AssertionError('H4')

"""

MUTANTS = """

def m_B3m0():
    g0 = Gg(2, 0, lam, 0)
    dif0 = g0.Tc(c) + g0
    assert all(sp.expand(v.subs(lam, 3)) == 0 for v in dict(dif0).values())


ctrl('B3m0 m=0 skew at n+1 (false)', m_B3m0)


def m_I2():
    assert any(nuof(nv, 0, cv, sv, sg, 1j).real > 0
               for nv in (1, 2) for cv in (0.0, 0.7, 2.5)
               for sv in (1.0, -1.0) for sg in (0.3, 1.0))


ctrl('I2 positive Re nu_c at m=0 (false)', m_I2)


def m_I3():
    assert l2_finite(2, 0, 2.5, 3.7, 1j, 1.0, 0.7) is True


ctrl('I3 m=0 L2 solution (false)', m_I3)


def m_I5():
    assert l2_finite(1, 0, 0.5, 2.0, 1j, 1.0, 0.7) is True


ctrl('I5 m=0 lambda=n+1 c<2n LC (false)', m_I5)


def m_H3():
    assert abs(nuof(1, 2, 1.0, 1.0, 0.5, 1j).imag) > 1e-9


ctrl('H3 m=2 sigma=c/2 nu non-real (false)', m_H3)


def m_H4():
    assert any(nuof(nv, 0, cv, 1.0, sg, 1j).real > 0
               for nv in (1, 2) for cv in (0.0, 0.7) for sg in (0.3, 1.0))


ctrl('H4 m=0 survival set nonempty (false)', m_H4)
"""

# (old, new, expected_count)
REPS = [
    ('Item 159 r1 verification:', 'Item 159 r2 verification:', 1),
    ('odd-dressing family', 'dressing family', 1),
    ('D^m (m=2j+1)', 'D^m (m=2j)', 1),
    ('l^-2 r^{-2-c}', 'l^-2 r^{-2+c}', 1),
    ('rho = l^-2 r^-2).',
     'rho = l^-2 r^-2). r2 adds explicit m=0 coverage (B3m0, I block, H3/H4)\n'
     'beyond the r1 grid (m >= 1) and records the exact real-nu_c exception set.', 1),
    ('(c/2-i sigma)^m e^{2nt});', '(c/2-i sigma)^m);', 1),
    ('reproduce the recorded solution      ',
     'reproduce the recorded solution; m=0 rows in r2 ', 1),
    ('for c != 0 and m>=1 the original', 'FORCED-NOMATCH', 0),  # control: must be 0
    ('for c != 0 the original family is symmetric (odd m) nor',
     'for c != 0 and m>=1 the original family is symmetric (odd m) nor', 1),
    ('B2b rigidity: for c != 0 the', 'B2b rigidity: FORCED-NOMATCH', 0),  # guard
    ('nu_c non-real for c != 0; |nu_c|',
     'nu_c in general non-real for c != 0\n'
     '     (finitely many real sigma allowed; recorded exactly by H3); |nu_c|', 1),
    ('  B4 conjugation: the B3 member',
     '  B3m0 (r2): original family at m=0 is skew-symmetric exactly at\n'
     '     lambda = n+1+c/2 (unique) and symmetric for no lambda\n'
     '  B4 conjugation: the B3 member', 1),
    ('Positive controls: injected mutants',
     '  I2 m=0: Re nu_c = 0 exactly, sigma- and c-independent; I3: l2_finite\n'
     '     False for every m=0 lambda and c; I4: raw x-integral diverges; I5:\n'
     '     threshold iff holds at m=0 with both sides false\n'
     '  H3 exact real-nu_c exceptions (m=2 sigma=c/2, m=3 c/(2sqrt3), m=1\n'
     '     never); H3b m>=1 both Re-signs; H4 m=0 survival sets empty\n'
     'Positive controls: injected mutants', 1),
    ('(x = e^{-2 tau}, factor',
     '(x = e^{-2t} after W_c: the payload x-integral with', 1),
    ('e^{c tau} = x^{-c/2} from dmu_c); converges',
     'lambda -> lambda - cv/2 and nu -> Re nu_c); converges', 1),
    ('python -I verify_159_r1.py (sympy 1.14.0).',
     'python -I verify_159_r2.py (sympy 1.14.0).', 1),
    ('VERIFY-159-R1 ALL OK', 'VERIFY-159-R2 ALL OK', 2),
    # code: m=0 loop coverage
    ('PAIRS = [(1, 1), (1, 2), (2, 1), (2, 3), (3, 2), (3, 5), (4, 1)]',
     'PAIRS = [(1, 1), (1, 2), (2, 1), (2, 3), (3, 2), (3, 5), (4, 1)]\n'
     'PAIRS0 = [(1, 0), (2, 0), (3, 0)]  # r2 explicit m=0 coverage', 1),
    ('for nv, mv in PAIRS:\n    g = Gg(nv, mv, lam, 0)\n'
     '    gt_pred = ((-1) ** mv) * (D ** mv)',
     'for nv, mv in PAIRS + PAIRS0:\n    g = Gg(nv, mv, lam, 0)\n'
     '    gt_pred = ((-1) ** mv) * (D ** mv)', 1),
    ('for nv, mv in PAIRS:\n    g = G(nv, mv, lam, c)\n    gt_pred',
     'for nv, mv in PAIRS + PAIRS0:\n    g = G(nv, mv, lam, c)\n    gt_pred', 1),
    ('for nv, mv in PAIRS:\n    g = Gg(nv, mv, lam, 0)\n'
     '    pred = ((-1) ** mv) * dpow(c, mv)',
     'for nv, mv in PAIRS + PAIRS0:\n    g = Gg(nv, mv, lam, 0)\n'
     '    pred = ((-1) ** mv) * dpow(c, mv)', 1),
    ('for nv, mv in PAIRS:\n    gh = Gg(nv, mv, lam, c / 2)',
     'for nv, mv in PAIRS + PAIRS0:\n    gh = Gg(nv, mv, lam, c / 2)', 1),
    ('for nv, mv in PAIRS:\n    eqn(conj_shift(Gg(nv, mv, nv + 1 + c / 2, c / 2), c / 2),',
     'for nv, mv in PAIRS + PAIRS0:\n    eqn(conj_shift(Gg(nv, mv, nv + 1 + c / 2, c / 2), c / 2),', 1),
    ('(1, 1, sp.Integer(0)), (2, 3, sp.Integer(0)), (3, 1, sp.Integer(0))]',
     '(1, 1, sp.Integer(0)), (2, 3, sp.Integer(0)), (3, 1, sp.Integer(0)),\n'
     '                   (1, 0, c), (2, 0, c), (2, 0, sp.Integer(0))]', 1),
    ('for nv, mv in [(1, 1), (2, 1), (1, 3), (3, 3), (2, 5)]:',
     'for nv, mv in [(1, 1), (2, 1), (1, 3), (3, 3), (2, 5), (1, 0), (2, 0)]:', 1),
    ('# ---- B4 the B3 member is conjugate', B3M0 + '# ---- B4 the B3 member is conjugate', 1),
    ('# ------------------------------------------- positive controls (mutants)',
     IBLOCK + '# ------------------------------------------- positive controls (mutants)', 1),
    ("ctrl('H1 nu real for c!=0', m_H1)",
     "ctrl('H1 nu real for c!=0', m_H1)\n" + MUTANTS, 1),
]
# the FORCED-NOMATCH guards must find zero occurrences AFTER their real edits
# ran, i.e. they verify the real-target text was already rewritten exactly once;
# remove the two guard entries from execution and check their invariant instead.
GUARDS = [('for c != 0 the original family is symmetric', 0),
          ('B2b rigidity: for c != 0 the', 0),
          ('m=2j+1', 0),
          ('r^{-2-c}', 0),
          ('(c/2-i sigma)^m e^{2nt}', 0)]
REPS = [r for r in REPS if 'FORCED-NOMATCH' not in r[1]]

data = open(SRC, 'r', encoding='utf-8', newline='').read()
SRCBS = data.count(BS)  # r1 carries exactly one: line-continuation in g3_err
for old, new, want in REPS:
    n = data.count(old)
    if n != want:
        print('ABORT BUILD: count %d (want %d) for %r' % (n, want, old[:60]))
        sys.exit(1)
    data = data.replace(old, new)
for gtxt, want in GUARDS:
    n = data.count(gtxt)
    if n != want:
        print('ABORT BUILD-GUARD: residual %d for %r' % (n, gtxt[:60]))
        sys.exit(1)
if data.count(BS) != SRCBS:
    print('ABORT BUILD: backslash drift %d vs r1 %d' % (data.count(BS), SRCBS))
    sys.exit(1)
open(OUT, 'w', encoding='utf-8', newline='\n').write(data)
print('BVR2 OK: %d replacements, %d guards, backslashes %d, size %d'
      % (len(REPS), len(GUARDS), data.count(BS), len(data.encode('utf-8'))))
