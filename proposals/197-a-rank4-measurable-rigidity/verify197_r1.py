# -*- coding: utf-8 -*-
"""Verification pack for proposal 197 round 1 (measurable a.e.-character rigidity on C*).

Checks, in order:
  Part A  symbolic transport identities (sympy): the composition law carries to
          the product; the family condition carries to psi(r)=conj(psi(1/r));
          the singular locus {1+q1+q2=0} is the antidiagonal {r1 r2=1}; the
          transport Jacobian density |r-1|^4; the polar Jacobian r; the Haar
          measure is Lebesgue in log-polar coordinates (dr/r = ds).
  Part B  numeric measure bookkeeping: the Radon-Nikodym density
          dmu = dA/|q|^2 verified as a converging disk ratio at five off-default
          centres (including one near the q=0 density singularity); the
          transport Jacobian |dr/dq|^2 = |r-1|^4 verified by finite differences
          at five points; the removed null sets (the two lines and the
          antidiagonal) verified to have vanishing pair-sampling fraction, with
          a fat-set control proving the procedure discriminates null from fat.
  Part C  rigidity instances: characters satisfy the homomorphism equation at
          off-default (alpha, n) pairs including the radial factor (the same
          Steinhaus-Weil step delivers it); a character modified on a thin
          null annulus satisfies the equation almost everywhere (failure
          fraction vanishes), with a fat-modification control that fires; the
          item-196 F-1 counterexample structure (modified on the null circle
          N = {|q+1/2|=1/2}, defect zero almost everywhere, not pointwise
          lifted); and the contrapositive instance (a non-character multiplier
          fails the equation on a fat set), with a character control that fires.
  Part D  spliced-file text checks: the payload occurs once, immediately
          before the unique two-line anchor; the item-196 equivalence sentence
          occurs once and precedes the payload; the payload sits inside the
          Problem A ledger section.

Every numeric check carries a positive control that must FIRE (the same
procedure applied to a deliberately wrong input must fail the check), so a
vacuous check is impossible.  Fixed seed throughout.

Run:  python proposals/197-a-rank4-measurable-rigidity/verify197_r1.py
Expected final line:  VERIFY PASS
"""
import cmath
import math
import os
import random
import sys

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))

SEED = 1970197
random.seed(SEED)
TOL_FAIL = 0.5       # equation-failure threshold (phase jumps are 1 or 2 rad)

FAILURES = []


def check(name, ok, detail=''):
    tag = 'PASS' if ok else 'FAIL'
    print('%s  %s%s' % (tag, name, ('  | ' + detail) if detail else ''))
    if not ok:
        FAILURES.append(name)


# ---------------------------------------------------------------- Part A ----
print('=== Part A: symbolic transport identities ===')
q1, q2, r1, r2, rr, ss = sp.symbols('q1 q2 r1 r2 r s')

# A1: r(q3) = r(q1) r(q2) for q3 = q1 q2 / (1 + q1 + q2), r(q) = (1+q)/q
q3 = q1 * q2 / (1 + q1 + q2)
rq = lambda z: (1 + z) / z
a1 = sp.simplify(rq(q3) - rq(q1) * rq(q2))
check('A1 composition law carries to the product: r(q3) - r(q1)r(q2) = 0',
      a1 == 0, 'simplified difference = %s' % a1)
ctrl = sp.simplify(rq(q3) - rq(q1) - rq(q2))
check('A1-ctrl the same procedure on a wrong RHS does not vanish',
      ctrl != 0, 'wrong-RHS difference = %s' % ctrl)

# A2: q(1/r) = -1 - q(r) for q(r) = 1/(r-1)  (family condition transport)
qof = lambda z: 1 / (z - 1)
a2 = sp.simplify(qof(1 / rr) - (-1 - qof(rr)))
check('A2 family condition transport: q(1/r) - (-1 - q(r)) = 0',
      a2 == 0, 'simplified difference = %s' % a2)
ctrl = sp.simplify(qof(1 / rr) - (-1 - rr))
check('A2-ctrl the same procedure on a wrong image does not vanish',
      ctrl != 0, 'wrong-image difference = %s' % ctrl)

# A3: 1 + q1 + q2 = (r1 r2 - 1) / ((r1-1)(r2-1)):  singular locus <-> antidiagonal
a3 = sp.simplify(1 + qof(r1) + qof(r2) - (r1 * r2 - 1) / ((r1 - 1) * (r2 - 1)))
check('A3 singular locus is the antidiagonal: 1+q1+q2 - (r1r2-1)/((r1-1)(r2-1)) = 0',
      a3 == 0, 'simplified difference = %s' % a3)

# A4: transport Jacobian density: dq/dr = -1/(r-1)^2, hence |dr/dq|^2 = |r-1|^4
a4 = sp.simplify(sp.diff(qof(rr), rr) - (-1 / (rr - 1) ** 2))
check('A4 transport Jacobian: dq/dr + 1/(r-1)^2 = 0 (so |dr/dq|^2 = |r-1|^4)',
      a4 == 0, 'simplified difference = %s' % a4)
ctrl = sp.simplify(sp.diff(qof(rr), rr) - (-1 / (rr - 1)))
check('A4-ctrl the same procedure on a wrong power does not vanish',
      ctrl != 0, 'wrong-power difference = %s' % ctrl)

# A5: polar Jacobian: det d(x,y)/d(r,theta) = r  (dA = r dr dtheta)
th = sp.symbols('theta')
J = sp.Matrix([[sp.diff(rr * sp.cos(th), rr), sp.diff(rr * sp.sin(th), rr)],
               [sp.diff(rr * sp.cos(th), th), sp.diff(rr * sp.sin(th), th)]])
a5 = sp.simplify(J.det() - rr)
check('A5 polar Jacobian: det - r = 0 (dA = r dr dtheta)', a5 == 0,
      'det = %s' % sp.simplify(J.det()))

# A6: Haar measure is Lebesgue in log-polar coordinates: dr/r = ds for r = e^s
a6 = sp.simplify(sp.diff(sp.exp(ss), ss) / sp.exp(ss) - 1)
check('A6 Haar measure log-polar: d(e^s)/ds / e^s - 1 = 0 (dmu = ds dtheta)',
      a6 == 0, 'simplified difference = %s' % a6)

# ---------------------------------------------------------------- Part B ----
print('=== Part B: numeric measure bookkeeping ===')


def disk_haar_ratio(q0, delta, nr=60, nth=400):
    """(1/area) * integral_D dA/|q|^2 over the disk D(q0,delta) via a polar grid."""
    tot_a = 0.0
    tot_m = 0.0
    for ir in range(nr):
        rho = delta * (ir + 0.5) / nr
        for it in range(nth):
            ang = 2 * math.pi * (it + 0.5) / nth
            q = q0 + rho * cmath.exp(1j * ang)
            w = rho * (delta / nr) * (2 * math.pi / nth)   # polar cell area
            tot_a += w
            tot_m += w / abs(q) ** 2
    return tot_m / tot_a


# centres avoid q=0 (|q0| > 0.05 > delta_max) so the disk never contains the
# density singularity; 0.05+0.05i sits near it, -1.2 near the transport pole q=-1
centres = [complex(0.5, 0.5), complex(-1.2, 0), complex(3, -4),
           complex(0.05, 0.05), complex(-0.5, 0.05)]
ok_all = True
detail = []
for c in centres:
    preds = 1.0 / abs(c) ** 2
    errs = []
    for delta in (0.02, 0.01, 0.005):
        errs.append(abs(disk_haar_ratio(c, delta) - preds))
    trend = errs[2] < errs[1] < errs[0]
    close = errs[2] / preds < 0.10
    ok_all &= trend and close
    detail.append('|q0|=%.3f errs %s %s' % (abs(c),
                  ['%.2e' % e for e in errs], 'ok' if (trend and close) else 'BAD'))
check('B1 Radon-Nikodym density dmu = dA/|q|^2: disk ratios converge to 1/|q0|^2 '
      'at 5 off-default centres (incl. near the q=0 singularity), errors shrink '
      'and the finest ratio is within 10%',
      ok_all, '; '.join(detail))
# control: the wrong density dmu = dA would give ratio 1, not 1/|q0|^2
wrong_pred = 1.0
ratio_at = disk_haar_ratio(complex(0.5, 0.5), 0.005)
check('B1-ctrl the wrong density dmu=dA predicts ratio 1; the measured ratio is '
      'far from it (check has teeth)',
      abs(ratio_at - wrong_pred) > 0.5,
      'measured ratio %.4g vs wrong-density prediction 1' % ratio_at)


def fd_jacobian(q, h=1e-6):
    """Finite-difference |det d(Re r,Im r)/d(Re q,Im q)| at q, and the formula."""
    r = lambda z: (1 + z) / z
    d = (r(q + h) - r(q - h)) / (2 * h)          # approximates dr/dq
    det = abs(d) ** 2
    formula = abs(r(q) - 1) ** 4
    return det, formula


pts = [complex(0.7, -0.3), complex(-1.5, 2), complex(0.05, 0.05),
       complex(-1.05, 0), complex(-0.5, 0.5)]
ok_all = True
detail = []
for q in pts:
    det, formula = fd_jacobian(q)
    ok = abs(det - formula) / max(formula, 1e-30) < 1e-4
    ok_all &= ok
    detail.append('|q|=%.3f det=%.6g formula=%.6g %s'
                  % (abs(q), det, formula, 'ok' if ok else 'BAD'))
check('B2 transport Jacobian |dr/dq|^2 = |r-1|^4: finite differences match the '
      'formula at 5 points (incl. near q=0 and q=-1)',
      ok_all, '; '.join(detail))
# control: the wrong formula |r-1|^2 does not match; at |q|=0.05+0.05i,
# |r-1| = 14.14 so |r-1|^4 / |r-1|^2 = 200 and the disagreement is ~99.5%
q_c = complex(0.05, 0.05)
det0, _ = fd_jacobian(q_c)
wrong0 = abs((1 + q_c) / q_c - 1) ** 2
check('B2-ctrl the wrong formula |r-1|^2 disagrees with the measured Jacobian '
      '(check has teeth)',
      abs(det0 - wrong0) / det0 > 0.5,
      'det %.6g vs wrong formula %.6g' % (det0, wrong0))


def pair_fraction(box, test, n=40000, seed_off=0):
    rng = random.Random(SEED + seed_off)
    hits = 0
    for _ in range(n):
        z1 = complex(rng.uniform(*box[0]), rng.uniform(*box[1]))
        z2 = complex(rng.uniform(*box[0]), rng.uniform(*box[1]))
        if test(z1, z2):
            hits += 1
    return hits / n


box = ((-2.0, 2.0), (-2.0, 2.0))
# B3: the removed null sets: antidiagonal {r1 r2 = 1} and lines {r_i = 1}
fracs = []
for eps in (1e-2, 1e-3, 1e-4):
    f = pair_fraction(box, lambda a, b: abs(a * b - 1) < eps
                      or abs(a - 1) < eps or abs(b - 1) < eps,
                      n=40000, seed_off=int(eps * 1e6))
    fracs.append(f)
ok = fracs[0] >= fracs[2] and fracs[2] < 1e-3
check('B3 removed null sets (antidiagonal + two lines): pair-sampling fraction '
      'vanishes as the neighbourhood thins',
      ok, 'fractions %s' % ['%.2e' % f for f in fracs])
fat = pair_fraction(box, lambda a, b: abs(a) < 0.5, n=40000, seed_off=7)
check('B3-ctrl a fat set (|r1|<1/2, sampling fraction pi/4/16 = 0.049) is '
      'bounded far below the null-set fractions (procedure discriminates)',
      fat > 0.01, 'fat fraction = %.3f' % fat)

# ---------------------------------------------------------------- Part C ----
print('=== Part C: rigidity instances ===')


def character(r, alpha, n):
    """psi(r) = |r|^{i alpha} e^{i n arg r}."""
    return cmath.exp(1j * alpha * math.log(abs(r))) * cmath.exp(1j * n * cmath.phase(r))


def equation_failure_fraction(psi, n=30000, box=((-2.5, 2.5), (-2.5, 2.5)), seed_off=0):
    rng = random.Random(SEED + seed_off)
    fails = 0
    tot = 0
    for _ in range(n):
        z1 = complex(rng.uniform(*box[0]), rng.uniform(*box[1]))
        z2 = complex(rng.uniform(*box[0]), rng.uniform(*box[1]))
        if abs(z1) < 1e-6 or abs(z2) < 1e-6 or abs(z1 * z2) < 1e-6:
            continue
        tot += 1
        lhs = psi(z1) * psi(z2)
        rhs = psi(z1 * z2)
        if abs(lhs - rhs) > TOL_FAIL:
            fails += 1
    return fails / tot


# C1: characters satisfy the equation at off-default (alpha, n), radial factor included
pairs = [(-2.5, -3), (0.0, 2), (1.0, 7), (math.sqrt(2), 0), (math.pi, -3)]
ok_all = True
detail = []
for alpha, n in pairs:
    f = equation_failure_fraction(lambda r, a=alpha, k=n: character(r, a, k), n=8000)
    ok = f == 0.0
    ok_all &= ok
    detail.append('(a,n)=(%.3g,%d) fail=%.3g' % (alpha, n, f))
check('C1 characters satisfy the homomorphism equation exactly at 5 off-default '
      '(alpha,n) pairs (radial factor |r|^{i alpha} included)',
      ok_all, '; '.join(detail))
# control: non-integer n fails (branch cut) - the classification needs n in Z
f_half = equation_failure_fraction(lambda r: character(r, 0.0, 0.5), n=8000)
check('C1-ctrl non-integer n=1/2 fails the equation (classification needs n in Z)',
      f_half > 0.05, 'failure fraction = %.3f' % f_half)


def thin_mod(alpha, n, eps):
    """psi = chi * e^{i h}, h = 1 on {1 <= |r| <= 1+eps}, 0 elsewhere."""
    def psi(r):
        h = 1.0 if (1.0 <= abs(r) <= 1.0 + eps) else 0.0
        return character(r, alpha, n) * cmath.exp(1j * h)
    return psi


fracs = {}
for eps in (1e-2, 1e-3, 1e-4):
    fracs[eps] = equation_failure_fraction(thin_mod(1.0, 2, eps), n=20000,
                                           seed_off=int(eps * 1e6))
ok = (fracs[1e-2] < 0.05 and fracs[1e-3] < 0.01 and fracs[1e-4] < 1e-3
      and fracs[1e-4] <= fracs[1e-2])
check('C2 character modified on a thin null annulus: equation failure fraction '
      'vanishes as the annulus thins (a.e. homomorphism structure)',
      ok, 'fractions %s' % {('eps=%g' % e): ('%.2e' % f) for e, f in fracs.items()})
fat_frac = equation_failure_fraction(thin_mod(1.0, 2, 0.4), n=20000, seed_off=11)
check('C2-ctrl fat annulus (eps=0.4): failure fraction is O(1), not vanishing '
      '(the a.e. check has teeth)',
      fat_frac > 0.05, 'fat fraction = %.3f' % fat_frac)

# C3: the item-196 F-1 counterexample structure: modified on the null circle
# N = {|q+1/2| = 1/2}, i on the upper half, -i on the lower half, 1 elsewhere.
def phi0(q, eps=0.0):
    """F-1 multiplier: eps widens N into a thin annulus for the a.e. check."""
    d = abs(q + 0.5) - 0.5
    if abs(d) <= eps:
        return 1j if q.imag >= 0 else -1j
    return 1.0 + 0j


def defect_failure_fraction(eps, n=15000, seed_off=0):
    rng = random.Random(SEED + seed_off)
    fails = 0
    tot = 0
    for _ in range(n):
        q1 = complex(rng.uniform(-2, 1), rng.uniform(-2, 2))
        q2 = complex(rng.uniform(-2, 1), rng.uniform(-2, 2))
        denom = 1 + q1 + q2
        if abs(denom) < 1e-6 or abs(q1) < 1e-6 or abs(q2) < 1e-6:
            continue
        tot += 1
        q3 = q1 * q2 / denom
        D = phi0(q1, eps) * phi0(q2, eps) - phi0(q3, eps)
        if abs(D) > TOL_FAIL:
            fails += 1
    return fails / tot


fracs = {}
for eps in (1e-2, 1e-3, 1e-4):
    fracs[eps] = defect_failure_fraction(eps, n=15000, seed_off=int(eps * 1e6))
ok = fracs[1e-4] < 1e-3 and fracs[1e-4] <= fracs[1e-2]
check('C3 F-1 counterexample (modified on the null circle N): defect vanishes '
      'almost everywhere as N thins (D = 0 a.e. structure)',
      ok, 'fractions %s' % {('eps=%g' % e): ('%.2e' % f) for e, f in fracs.items()})
# not pointwise lifted: on N itself the multiplier differs from the lifted member 1
on_N = [complex(-0.5 + 0.5 * math.cos(t), 0.5 * math.sin(t))
        for t in (0.3, 1.1, 2.0, 3.5, 5.0)]
not_pointwise = all(abs(phi0(z, 1e-9) - 1.0) > 0.5 for z in on_N)
check('C3-ctrl the F-1 multiplier is NOT pointwise lifted (differs from the lifted '
      'member phi=1 on points of N)',
      not_pointwise, 'values on N: %s' % ['%+.2f%+.2fi' % (phi0(z, 1e-9).real, phi0(z, 1e-9).imag)
                                          for z in on_N[:3]])

# C4: contrapositive instance: a non-character multiplier fails on a fat set
def nonchar(r):
    return character(r, 1.0, 2) * cmath.exp(1j * r.real)


f_nonchar = equation_failure_fraction(nonchar, n=20000, seed_off=3)
check('C4 contrapositive instance: the non-character multiplier chi*e^{i Re r} '
      'fails the equation on a fat set',
      f_nonchar > 0.5, 'failure fraction = %.3f' % f_nonchar)
f_char = equation_failure_fraction(lambda r: character(r, 1.0, 2), n=20000, seed_off=3)
check('C4-ctrl the same check applied to the character gives failure fraction 0 '
      '(the check discriminates)',
      f_char == 0.0, 'character failure fraction = %.3g' % f_char)

# ---------------------------------------------------------------- Part D ----
print('=== Part D: spliced-file text checks ===')
BS = bytes([92])
CRLF = bytes([13, 10])
ANCHOR = (BS + b'paragraph{Missing step.}' + CRLF
          + b'An error-controlled identification of the algebraic inclusion generated')
EQUIV = (b'the statement that every member that is not almost-everywhere lifted '
         b'breaks the cubic term is therefore equivalent to the rigidity')
CONCL = b'the breaking statement in the almost-everywhere reading'

spliced = open(os.path.join(HERE, 'appH-spliced-r1.tex'), 'rb').read()
raw_src = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
payload = raw_src.replace(CRLF, b'\n').rstrip(b'\n') + b'\n\n'
payload = payload.replace(b'\n', CRLF)

check('D1 spliced file contains the payload exactly once',
      spliced.count(payload) == 1, 'count = %d' % spliced.count(payload))
check('D2 spliced file contains the two-line anchor exactly once',
      spliced.count(ANCHOR) == 1, 'count = %d' % spliced.count(ANCHOR))
i_pay = spliced.index(payload)
i_anch = spliced.index(ANCHOR)
check('D3 payload sits immediately before the anchor',
      i_anch == i_pay + len(payload), 'offset gap = %d' % (i_anch - i_pay - len(payload)))
check('D4 the item-196 equivalence sentence occurs exactly once and precedes the payload',
      spliced.count(EQUIV) == 1 and spliced.index(EQUIV) < i_pay,
      'equivalence count = %d, offset = %d' % (spliced.count(EQUIV),
                                                spliced.index(EQUIV) - i_pay))
i_concl = spliced.index(CONCL)
sec_a = spliced.index(BS + b'section{Problem A')
sec_b = spliced.index(BS + b'section{Problem B')
check('D5 the payload conclusion sits inside the Problem A ledger section',
      sec_a < i_concl < sec_b, 'Problem A at %d, conclusion at %d, Problem B at %d'
      % (sec_a, i_concl, sec_b))

print('')
if FAILURES:
    print('VERIFY FAIL: %d check(s) failed: %s' % (len(FAILURES), FAILURES))
    sys.exit(1)
print('VERIFY PASS')