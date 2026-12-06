# -*- coding: utf-8 -*-
"""Item 170: numerical check of the Moyal-remainder Hilbert-Schmidt lemma (one degree
of freedom; the proof is dimension-independent).  ASCII output only.

Conventions: y=(q,p), Fhat(a)=int F e^{-i a.y} dy, sigma(a,b)=a_q b_p - a_p b_q,
(F#G)^(xi) = (2pi)^-2 int Fhat(xi-b) Ghat(b) exp(-i sigma(xi-b,b)/2) db,
R_N = F#G - sum_{n<N} M_n(F,G),  M_n <-> (1/n!)(-i sigma/2)^n.
Lemma (d=1 form):  ||R_N||_2 <= 2^-N sum_{aq+ap=N} 1/(aq! ap!) ||d^a F||_A ||d^{a'} G||_2,
||H||_A=(2pi)^-2 ||Hhat||_1, a'=(ap,aq) acting as (q-derivs, p-derivs) = swapped.
Checks over 8 off-default parameter sets x N=1..4: L1 ratio LHS/RHS <= 1.
L2 scaling: at fixed profiles, LHS/||G||_2 ~ eps^N with eps=1/(s_q s_p) (fitted slope).
L3 Wiener bound in d=2 (R^4, zeta-block x p-block, separable Gaussian test functions):
   ||Hhat||_1 <= (pi/(lam mu)) ||(1+lam^2|a_z|^2)(1+mu^2|a_p|^2) Hhat||_2 (Cauchy-Schwarz).
Teeth: T1 the bound with constant 2^-N replaced by 2^-N/20 fails somewhere (non-vacuous);
T2 omitting the order-(N-1) term makes the N-bound fail (the bound sees truncation).
"""
import math, itertools
import numpy as np

def fhat(a_q, a_p, prof):
    # Gaussian (optionally times (q-cq)) with widths sq, sp and centre (cq, cp), analytic FT
    sq, sp_, cq, cp, herm = prof
    g = 2*np.pi*sq*sp_*np.exp(-0.5*(sq**2*a_q**2 + sp_**2*a_p**2))*np.exp(-1j*(a_q*cq + a_p*cp))
    if herm:
        g = g*(-1j*sq**2*a_q)
    return g

def grid(prof_f, prof_g, n):
    smin = min(prof_f[0], prof_f[1], prof_g[0], prof_g[1])
    L = 7.0/smin
    ax = np.linspace(-L, L, n)
    h = ax[1]-ax[0]
    return ax, h

def lhs(prof_f, prof_g, N, n=81, drop=None):
    ax, h = grid(prof_f, prof_g, n)
    BQ, BP = np.meshgrid(ax, ax, indexing='ij')
    Gb = fhat(BQ, BP, prof_g)
    tot = 0.0
    for iq, xq in enumerate(ax):
        for ip, xp in enumerate(ax):
            aq, ap = xq-BQ, xp-BP
            sig = aq*BP - ap*BQ
            phi = -sig/2.0
            ph = np.exp(1j*phi)
            for k in range(N):
                if k == drop:
                    continue
                ph = ph - (1j*phi)**k/math.factorial(k)
            val = (2*np.pi)**-2*np.sum(fhat(aq, ap, prof_f)*Gb*ph)*h*h
            tot += abs(val)**2
    return math.sqrt(tot*h*h)/(2*np.pi)   # ||R_N||_2 = (2pi)^-1 ||Rhat||_2

def norms(prof, n=161):
    ax, h = grid(prof, prof, n)
    AQ, AP = np.meshgrid(ax, ax, indexing='ij')
    F = fhat(AQ, AP, prof)
    def A(i, j):   # ||d_q^i d_p^j F||_A
        return (2*np.pi)**-2*np.sum(np.abs(AQ)**i*np.abs(AP)**j*np.abs(F))*h*h
    def L2(i, j):
        return math.sqrt(np.sum(np.abs(AQ)**(2*i)*np.abs(AP)**(2*j)*np.abs(F)**2)*h*h)/(2*np.pi)
    return A, L2

def rhs(prof_f, prof_g, N):
    Af, _ = norms(prof_f); _, Lg = norms(prof_g)
    s = 0.0
    for aq in range(N+1):
        ap = N-aq
        # F gets d_q^aq d_p^ap ; G gets d_q^ap d_p^aq
        s += Af(aq, ap)*Lg(ap, aq)/(math.factorial(aq)*math.factorial(ap))
    return s/2**N

PROFS = [
    ((1.0, 1.0, 0, 0, False), (1.0, 1.0, 0, 0, False)),
    ((1.5, 0.7, 0.3, -0.2, False), (0.9, 1.2, -0.4, 0.5, False)),
    ((2.0, 2.0, 0.0, 0.0, True), (2.0, 2.0, 0.5, 0.0, False)),
    ((0.8, 1.6, 0.1, 0.1, True), (1.1, 0.9, 0.0, -0.3, True)),
    ((3.0, 0.5, 0, 0, False), (0.5, 3.0, 0, 0, False)),
    ((1.2, 1.2, 1.0, 1.0, False), (1.2, 1.2, -1.0, -1.0, True)),
    ((0.7, 0.7, 0, 0, True), (0.7, 0.7, 0.2, 0.2, False)),
    ((2.5, 1.0, 0.0, 0.3, False), (1.0, 2.5, 0.3, 0.0, True)),
]
PASS = FAIL = TEETH = 0
worst = 0.0
t1 = False
for pf, pg in PROFS:
    for N in range(1, 5):
        Lv = lhs(pf, pg, N, n=61)
        Rv = rhs(pf, pg, N)
        r = Lv/Rv
        worst = max(worst, r)
        if r > 1/20:
            t1 = True
        good = r <= 1.0 + 1e-6
        PASS += good; FAIL += (not good)
        print('N=%d f=%s g=%s  LHS=%.4e RHS=%.4e ratio=%.4f %s' % (N, pf, pg, Lv, Rv, r, 'ok' if good else 'VIOLATION'))
print('L1 worst ratio LHS/RHS = %.4f' % worst)
# L2 scaling at sq=sp=s, eps=1/s^2
for N in (1, 2, 3):
    es, vs = [], []
    for s in (2.0, 2.8, 4.0):
        pf = (s, s, 0, 0, False); pg = (s, s, 0.3*s, 0, True)
        _, Lg = norms(pg)
        es.append(1/s**2); vs.append(lhs(pf, pg, N, n=61)/Lg(0, 0))
    slope = np.polyfit(np.log(es), np.log(vs), 1)[0]
    good = abs(slope-N) < 0.15
    PASS += good; FAIL += (not good)
    print('L2 N=%d fitted exponent of eps = %.3f (expected %d) %s' % (N, slope, N, 'ok' if good else 'BAD'))
# L3 Wiener bound, 2D blocks
def block(sig, lam, n=401):
    L = 9.0/sig; ax = np.linspace(-L, L, n); h = ax[1]-ax[0]
    U, V = np.meshgrid(ax, ax, indexing='ij'); A2 = U**2+V**2
    g = 2*np.pi*sig**2*np.exp(-0.5*sig**2*A2)*(1+0.3*U*sig)  # non-radial
    return np.sum(np.abs(g))*h*h, math.sqrt(np.sum(((1+lam**2*A2)*np.abs(g))**2)*h*h)
worstw = 0.0
for sz, sp_, lam, mu in ((1.0, 1.0, 1.0, 1.0), (2.0, 0.5, 0.7, 3.0), (0.6, 1.7, 2.0, 0.4), (1.3, 1.3, 0.2, 5.0)):
    l1a, l2a = block(sz, lam); l1b, l2b = block(sp_, mu)
    r = (l1a*l1b)/((math.pi/(lam*mu))*l2a*l2b)
    worstw = max(worstw, r)
    good = r <= 1+1e-6
    PASS += good; FAIL += (not good)
    print('L3 widths (%.1f,%.1f) lam=%.1f mu=%.1f ratio=%.4f %s' % (sz, sp_, lam, mu, r, 'ok' if good else 'VIOLATION'))
print('L3 worst Wiener ratio = %.4f' % worstw)
# T2: drop the order N-1 term in the subtraction: remainder no longer O(eps^N) -> violates N-bound
pf, pg = (2.5, 2.5, 0, 0, False), (2.5, 2.5, 0.3, 0, True)
t2 = lhs(pf, pg, 3, n=61, drop=2) > rhs(pf, pg, 3)
for nm, fired in (('T1 constant 2^-N/20 fails somewhere', t1), ('T2 dropping M_{N-1} violates the N=3 bound', t2)):
    TEETH += fired
    print(('TOOTH-FIRED ' if fired else 'TOOTH-SILENT ') + nm)
print('REM170 PASS=%d FAIL=%d TEETH_FIRED=%d' % (PASS, FAIL, TEETH))
print('ALL REMAINDER CHECKS PASS' if FAIL == 0 and TEETH == 2 else 'REMAINDER CHECKS INCOMPLETE')
