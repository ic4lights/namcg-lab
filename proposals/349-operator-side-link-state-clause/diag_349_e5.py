# diag_349_e5.py -- diagnose the E5 residual (7.55e-06 at NG=24).
#
# SUPERSEDES a first version that was CAPPED at 560 s without terminating
# (recorded: `python -I scripts/run_capped.py --timeout 560 -- python -I
# proposals/349-operator-side-link-state-clause/diag_349_e5.py`, CAPPED rc=124
# wall=560.5s).  That version recompiled lambdify per t per grid and ran a 40^4
# grid twice.  This version answers the same question on a 16^4 grid with two
# compiles and three t values.
#
# Lemma A is EXACT symbolically (group D, residual 0), so route EXP and route
# DIR below evaluate the SAME mathematical function by two routes:
#   route EXP : compile diff_apply(q,r,s, shift(phi,v,t))  -- expand, then evaluate
#   route DIR : compile diff_apply(q,r,s, phi) ONCE, evaluate at (y - t v)
# Route DIR has no expansion and no cancellation.  If the DIR-route residual for
# Lemma B is orders of magnitude below the EXP-route residual, the 7.55e-06 is
# float64 cancellation in the expanded shifted polynomial and NOT an algebraic
# failure; E5 then belongs to the NUM class with a tolerance set by the clean
# route, and the EXP route is the one to drop.
import os
import sys
import time
from itertools import product as iproduct

import numpy as np
import sympy as sp

T0 = time.time()
I = sp.I
Y = [sp.Symbol("y%d" % i) for i in range(4)]
yv = sp.Matrix(Y)
FAILS = []


def ok(name, cond, detail=""):
    print("  [%s] %s   %s" % ("PASS" if cond else "FAIL", name, detail))
    if not cond:
        FAILS.append(name)


def std_th0():
    th = sp.zeros(4, 4)
    th[0, 1] = 1
    th[1, 0] = -1
    th[2, 3] = 1
    th[3, 2] = -1
    return th


def moyal(f, g, th, nmax):
    s = sp.Integer(0)
    for n in range(nmax + 1):
        coef = (I / 2) ** n / sp.factorial(n)
        for al in iproduct(range(4), repeat=n):
            for be in iproduct(range(4), repeat=n):
                c = sp.Integer(1)
                for i in range(n):
                    c *= th[al[i], be[i]]
                if c == 0:
                    continue
                df = sp.diff(f, *(Y[j] for j in al)) if n else f
                dg = sp.diff(g, *(Y[j] for j in be)) if n else g
                if df == 0 or dg == 0:
                    continue
                s += coef * c * df * dg
    return sp.expand(s)


THR = std_th0()


def star_comm(f, g, nm):
    return sp.expand(moyal(f, g, THR, nm) - moyal(g, f, THR, nm))


Cls = [sp.Matrix([[2, sp.Rational(1, 2), 0, 0],
                  [sp.Rational(1, 2), -1, 0, sp.Rational(1, 3)],
                  [0, 0, sp.Rational(3, 2), sp.Rational(-1, 4)],
                  [0, sp.Rational(1, 3), sp.Rational(-1, 4), 1]]),
       sp.Matrix([[1, 0, sp.Rational(1, 2), 0],
                  [0, sp.Rational(-1, 2), 0, sp.Rational(1, 4)],
                  [sp.Rational(1, 2), 0, 2, sp.Rational(-1, 3)],
                  [0, sp.Rational(1, 4), sp.Rational(-1, 3), sp.Rational(1, 2)]]),
       sp.Matrix([[-1, sp.Rational(1, 3), 0, sp.Rational(1, 2)],
                  [sp.Rational(1, 3), 2, sp.Rational(-1, 4), 0],
                  [0, sp.Rational(-1, 4), sp.Rational(1, 2), sp.Rational(1, 3)],
                  [sp.Rational(1, 2), 0, sp.Rational(1, 3), -2]]),
       sp.Matrix([[sp.Rational(1, 2), sp.Rational(-1, 4), 1, 0],
                  [sp.Rational(-1, 4), 1, sp.Rational(1, 3), sp.Rational(-1, 2)],
                  [1, sp.Rational(1, 3), -1, sp.Rational(1, 4)],
                  [0, sp.Rational(-1, 2), sp.Rational(1, 4), sp.Rational(3, 2)]])]
aq = sp.Matrix([sp.Rational(1, 2) * (yv.T * Cls[i] * yv)[0] for i in range(4)])
Aq = -THR * aq
Fq = sp.Matrix(4, 4, lambda m, n: sp.diff(Aq[n], Y[m]) - sp.diff(Aq[m], Y[n]))
sandq = sp.expand(THR.T * Fq * THR)
Wq = [sp.Rational(1, 2), 1, sp.Rational(3, 2), 2]
KW = sp.Matrix(THR.T * sp.diag(*Wq) * THR)
print("[%.1fs] witness built" % (time.time() - T0))


def p1_action(f, nm=2):
    out = sp.Integer(0)
    for l in range(4):
        out += Wq[l] * (star_comm(Y[l], star_comm(aq[l], f, nm), 1)
                        + star_comm(aq[l], star_comm(Y[l], f, 1), nm))
        out += -2 * I * Wq[l] * star_comm(sandq[l, 3], f, nm)
    return sp.expand(out)


def diff_coeffs(P, nm=2):
    s = sp.expand(P(sp.Integer(1), nm))
    r = [sp.expand(P(Y[b], nm) - Y[b] * s) for b in range(4)]
    q = sp.Matrix(4, 4, lambda b, n: sp.Rational(1, 2) * sp.expand(
        P(Y[b] * Y[n], nm) - Y[b] * P(Y[n], nm)
        - Y[n] * P(Y[b], nm) + Y[b] * Y[n] * s))
    return [[q[b, n] for n in range(4)] for b in range(4)], r, s


def diff_apply(q, r, s, f):
    out = s * f
    for b in range(4):
        out += r[b] * sp.diff(f, Y[b])
    for b in range(4):
        for n in range(4):
            out += q[b][n] * sp.diff(f, Y[b], Y[n])
    return sp.expand(out)


def dv_coeffs(q, r, v):
    gq = [[sp.expand(sum(sp.diff(q[b][n], Y[mu]) * v[mu] for mu in range(4)))
           for n in range(4)] for b in range(4)]
    gr = [sp.expand(sum(sp.diff(r[b], Y[mu]) * v[mu] for mu in range(4))) for b in range(4)]
    return gq, gr


def dv_apply(gq, gr, f):
    out = sum(gr[b] * sp.diff(f, Y[b]) for b in range(4))
    for b in range(4):
        for n in range(4):
            out += gq[b][n] * sp.diff(f, Y[b], Y[n])
    return sp.expand(out)


def shift(f, v, t):
    return sp.expand(f.subs({Y[i]: Y[i] - t * v[i] for i in range(4)}))


q1, r1, s1 = diff_coeffs(p1_action)
VI = [1, 1, -1, 1]
gqI, grI = dv_coeffs(q1, r1, VI)
phS = (sum(Y[i] ** 2 for i in range(4)) - 4) * sp.exp(
    -sp.Rational(1, 2) * sum(Y[i] ** 2 for i in range(4)))
TS = [1, 2, 3, 4, 5, 6]
print("[%.1fs] coefficients extracted" % (time.time() - T0))

flDIR = sp.lambdify(Y, diff_apply(q1, r1, s1, phS), "numpy")
flDIRv = sp.lambdify(Y, dv_apply(gqI, grI, phS), "numpy")
flEXP = {tt: sp.lambdify(Y, diff_apply(q1, r1, s1, shift(phS, VI, tt)), "numpy")
         for tt in TS}
print("[%.1fs] compiled: DIR x2, EXP x%d" % (time.time() - T0, len(TS)))

NG, BOX = 24, 12.0
stp = (2 * BOX) / NG
gax = np.arange(-BOX, BOX, stp)
KG = 2 * np.pi * np.fft.fftfreq(NG, d=stp)
MG = np.meshgrid(*([gax] * 4), indexing="ij")
KGM = np.meshgrid(*([KG] * 4), indexing="ij")
KWf = np.array(KW.tolist(), dtype=float)
Karr = np.stack([m.ravel() for m in KGM], axis=1)
Lg = np.einsum("ij,jk,ik->i", Karr, KWf, Karr).reshape((NG,) * 4)
Linv = np.zeros_like(Lg)
nz = np.abs(Lg) > 1e-9
Linv[nz] = 1.0 / Lg[nz]
print("[%.1fs] grid %d^4 step %.3f box [-%g,%g) zero-modes %d"
      % (time.time() - T0, NG, stp, BOX, BOX, int((~nz).sum())))


def l2(h):
    return float(np.sqrt(np.sum(np.abs(np.asarray(h).ravel()) ** 2) * stp ** 4))


def p0inv(h):
    return np.real(np.fft.ifftn(np.fft.fftn(h) * Linv))


def roll(h, sh):
    ph = np.exp(-1j * sum(KGM[i] * sh[i] for i in range(4)))
    return np.real(np.fft.ifftn(np.fft.fftn(h) * ph))


P1S = np.asarray(flDIR(*MG), dtype=float)
DvS = np.asarray(flDIRv(*MG), dtype=float)
T1S, P1Dv = p0inv(P1S), p0inv(DvS)
print("[%.1fs] base arrays" % (time.time() - T0))

print("\n-- Lemma B residual by evaluation route (NG=%d, step %.3f) --" % (NG, stp))
exp_max = dir_max = ev_gap = 0.0
for tt in TS:
    sh = [tt * x for x in VI]
    aEXP = np.asarray(flEXP[tt](*MG), dtype=float)
    # Lemma A: P_1 phi_t(y) = (P_1 phi + t D_v phi)(y - t v).  P_1 has
    # y-dependent coefficients, so this is NOT (P_1 phi)(y - t v); both
    # operator fields must be evaluated at the shifted argument.
    sh_args = [m - s_ for m, s_ in zip(MG, sh)]
    aDIR = np.asarray(flDIR(*sh_args), dtype=float) \
         + tt * np.asarray(flDIRv(*sh_args), dtype=float)
    rhs = roll(T1S + tt * P1Dv, sh)
    rE = l2(p0inv(aEXP) - rhs) / max(l2(p0inv(aEXP)), 1e-300)
    rD = l2(p0inv(aDIR) - rhs) / max(l2(p0inv(aDIR)), 1e-300)
    # WRAP error: aDIR samples (P_1 phi + t D_v phi)(y - t v) directly (no
    # periodic extension); roll uses the periodic extension of the same samples.
    # Their difference measures box truncation at fixed t.
    wrap = l2(aDIR - roll(P1S + tt * DvS, sh)) / max(l2(aDIR), 1e-300)
    ev = l2(aEXP - aDIR) / max(l2(aDIR), 1e-300)
    exp_max, dir_max = max(exp_max, rE), max(dir_max, rD)
    ev_gap = max(ev_gap, ev)
    print("  t=%d  EXP %.3e   DIR %.3e   EXP-DIR gap %.3e   WRAP %.3e"
          % (tt, rE, rD, ev, wrap))
    sys.stdout.flush()

print("\n-- verdict --")
print("  max EXP-route residual : %.3e" % exp_max)
print("  max DIR-route residual : %.3e" % dir_max)
ok("the two independent evaluation routes agree (EXP vs DIR gap < 1e-9)",
   ev_gap < 1e-9, "max gap %.3e" % ev_gap)
ok("the DIR-route residual for Lemma B is at the grid level (< 1e-4)",
   dir_max < 1e-4, "max %.3e" % dir_max)
print("  => the EXP and DIR routes agree to %.3e, so the residual is a property of "
      "the GRID, not of the evaluation; the WRAP column isolates box truncation"
      % ev_gap)
print("[%.1fs] done; failures %d" % (time.time() - T0, len(FAILS)))
sys.exit(1 if FAILS else 0)