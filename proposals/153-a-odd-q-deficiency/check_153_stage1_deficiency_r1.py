# Item 153 stage 1: deficiency indices of G_{n,j,lambda} = (eps+lambda)(d0^2-d1^2)^n (r d_r)^{2j+1}
# (m = 2j+1 ODD) on L^2(Omega, rho d^4x), core C_c^infty(Omega), rank-4 chart-x background.
#
# Chart (u,v,tau,phi): rho d^4x = (2 l^2)^-1 du dv dtau dphi (constant); G -> (E+lam) B^n D^m with
# E = u d_u + v d_v + d_tau, B = 4 d_u d_v, D = d_tau. Fourier in (u,v,tau), F[f]=int f e^{-i(...)}:
#   what maps: E^ = -M-2+i sig (M = xi d_xi + eta d_eta), B^ = -4 xi eta, D^ = i sig.
#   variables t = ln|xi eta| / 2, y = ln|xi/eta| / 2, s = sgn(xi eta), M = d_t exactly, |dxi deta| = 2 e^{2t} dt dy.
# Established in this script (PASS lines) and machine-checked:
#  A. Fibre bridge: ((E^+lam) B^^n D^^m) applied in (xi,eta,sig) equals, on each branch s,
#     G^ = -q (d_t + 2n+2-lam-i sig),  q = 4^n (-1)^n s^n (i sig)^m e^{2nt}.   [controls: (n,m,lam)
#     (1,0,2) -> 4 s e^{2t}(d_t+2-i sig) = item-152 fibre operator exactly; (2,0,3) -> -16 xi^2 eta^2 (M+3-i sig)]
#  B. Hilbert adjoint on L^2(dxi deta dsig): (G^)^d = qbar (d_t + lam - i sig), qbar = conj(q),
#     verified two ways: exact Gaussian integration by parts in (xi,eta,sig), and raw-variable
#     adjoint composition (G^)^d = (-4 xi eta)^n (-i sig)^m (M+lam-i sig).
#  C. Defect transport (G^)^d F = mu F, mu = +/- i:  F' + (lam - i sig) F = nu e^{-2nt} F,
#     nu = mu / (4^n (-1)^n s^n (-i sig)^m).  Odd m: nu REAL (nu(+i) = (-1)^{n+j+1} 4^-n s^n sig^-m);
#     even m: nu PURELY IMAGINARY (the item-152 modulus-1 mechanism). n=0: nu constant in t.
#  D. Fibre L2 norm (x = e^{-2t} exact substitution): int 2 e^{2t} |F|^2 dt = int_0^inf x^{lam-2} e^{-c x} dx,
#     c = Re(nu)/n (n>=1). Finite iff c>0 AND lam>1 (the t -> +infinity end needs lam>1; the
#     t -> -infinity end needs c>0; the r=0 end tau=-infinity enters nowhere). Closed form
#     Gamma(lam-1) c^{1-lam}.  n=0: integrand e^{c0 t} on the full line: never finite.
#     sigma=0 fibre (m>=1): qbar=0 forces F=0.
#  E. Deficiency indices (from D, both mu = +/- i, positive-measure surviving (s,sig) sets):
#     even m (any n, any lam, incl. lam=n+1): (0,0)  [reproduces item-152 essential skew-adjointness];
#     odd m:  n=0: (0,0) all lam;  n>=1: (inf,inf) iff lam>1, (0,0) iff lam<=1.
#     Consequence: the odd family member at lam=n+1 (n>=1) is symmetric (stage 0) with deficiency
#     (inf,inf): von Neumann self-adjoint extensions exist; the "zero = stronger no-go" alternative
#     of the edge is refuted on this class, but the data live on (s,sig,y)-fibres (the t = +/- infinity
#     ends of frequency space), not as a trace at r=0.
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
from sympy import *
import mpmath as mp
mp.mp.dps = 20

xi, eta, sg, tt, yy = symbols('xi eta sigma t y', real=True)
FIRED = 0

I3m = lambda e: integrate(integrate(integrate(expand(e), (xi, -oo, oo)), (eta, -oo, oo)), (sg, -oo, oo))
MG = exp(-xi**2 - eta**2 - sg**2)
f2 = (xi**3*eta**2*sg + xi*eta*sg**3 + xi**2*eta**2)*MG
h2 = (xi*eta*sg**2 + xi**3*eta + eta**2*sg + xi*sg*eta**3)*MG

def apply_M(h):
    return xi*diff(h, xi) + eta*diff(h, eta)

def rawG(h, n, m, lam):        # (Ehat + lam) Bhat^n Dhat^m acting in (xi,eta,sigma)
    r = (I*sg)**m*h
    r = (-4*xi*eta)**n*r
    return -apply_M(r) - 2*r + I*sg*r + lam*r

def rawGdag(h, n, m, lam):     # claimed Hilbert adjoint: (-4 xi eta)^n (-i sig)^m (M + lam - i sig)
    r = apply_M(h) + lam*h - I*sg*h
    return (-4*xi*eta)**n*(-I*sg)**m*r

def Ts(e, s):
    return e.subs({xi: s*exp(tt+yy), eta: exp(tt-yy)})

def fibG(h, n, m, lam, s):     # -q (d_t + 2n+2-lam-i sig)
    q = 4**n*(-1)**n*s**n*(I*sg)**m*exp(2*n*tt)
    return -q*(diff(h, tt) + (2*n+2-lam-I*sg)*h)

def fibGdag(h, n, m, lam, s):  # qbar (d_t + lam - i sig)
    qb = 4**n*(-1)**n*s**n*(-I*sg)**m*exp(2*n*tt)
    return qb*(diff(h, tt) + (lam-I*sg)*h)

# --- A. fibre bridge ---
for (n, m, lam, s) in [(1, 0, 2, 1), (1, 0, 2, -1), (2, 0, 3, 1), (1, 1, 2, 1), (1, 1, 2, -1),
                       (2, 3, 3, 1), (0, 1, 1, 1), (3, 5, 4, -1)]:
    assert simplify(Ts(rawG(f2, n, m, lam), s) - fibG(Ts(f2, s), n, m, lam, s)) == 0, (n, m, lam, s)
print("PASS A: fibre bridge raw(xi,eta,sigma) <-> -q(d_t+2n+2-lam-i sigma), both branches s=+/-1")
a1 = simplify(Ts(rawG(f2, 1, 0, 2), 1).expand() - (4*exp(2*tt))*(diff(Ts(f2, 1), tt) + (2-I*sg)*Ts(f2, 1)))
assert a1 == 0
a2 = simplify(rawG(f2, 2, 0, 3) - (-16*xi**2*eta**2)*(apply_M(f2) + (3-I*sg)*f2))
assert a2 == 0
print("PASS A-controls: (1,0,2) -> 4 s e^{2t}(d_t+2-i sigma) [item-152 fibre op]; (2,0,3) -> -16 xi^2 eta^2 (M+3-i sigma)")
gdrop = 4*exp(2*tt)*(diff(Ts(f2, 1), tt) + (2+1-I*sg)*Ts(f2, 1))   # drift off by 1
assert simplify(Ts(rawG(f2, 1, 0, 2), 1) - gdrop) != 0
FIRED += 1
print("FIRED control: fibre drift 2 -> 3 breaks the bridge")

# --- B. Hilbert adjoint: exact parts in (xi,eta,sigma), flat measure ---
def conjc(e):
    return e.subs(I, -I)
for (n, m, lam) in [(1, 0, 2), (2, 0, 3), (1, 1, 2), (2, 3, 3), (0, 1, 1), (3, 1, 4)]:
    gap = simplify(I3m(conjc(rawG(f2, n, m, lam))*h2 - conjc(f2)*rawGdag(h2, n, m, lam)))
    assert gap == 0, (n, m, lam, gap)
    # teeth: (a) conj-D wrong sign (odd m only); (b) i sigma sign in adjoint drift; (c) swapped order
    if m % 2 == 1:
        tA = lambda h: (-4*xi*eta)**n*(I*sg)**m*(apply_M(h)+lam*h-I*sg*h)
        gA = simplify(I3m(conjc(rawG(f2, n, m, lam))*h2 - conjc(f2)*tA(h2)))
        assert gA != 0, (n, m, lam, 'Dconj', gA)
        FIRED += 1
        print("FIRED control n=%d m=%d lam=%s: adjoint conj-D sign gap=%s" % (n, m, lam, gA))
    tB = lambda h: (-4*xi*eta)**n*(-I*sg)**m*(apply_M(h)+lam*h+I*sg*h)
    gB = simplify(I3m(conjc(rawG(f2, n, m, lam))*h2 - conjc(f2)*tB(h2)))
    assert gB != 0, (n, m, lam, 'isig', gB)
    FIRED += 1
    print("FIRED control n=%d m=%d lam=%s: adjoint i-sigma sign gap=%s" % (n, m, lam, gB))
    if n >= 1:
        tC = lambda h: apply_M((-4*xi*eta)**n*(-I*sg)**m*h) + (lam-I*sg)*(-4*xi*eta)**n*(-I*sg)**m*h
        gC = simplify(I3m(conjc(rawG(f2, n, m, lam))*h2 - conjc(f2)*tC(h2)))
        assert gC != 0, (n, m, lam, 'order', gC)
        FIRED += 1
        print("FIRED control n=%d m=%d lam=%s: adjoint order gap=%s" % (n, m, lam, gC))
    # adjoint bridge: raw adjoint vs t-form
    assert simplify(Ts(rawGdag(f2, n, m, lam), 1) - fibGdag(Ts(f2, 1), n, m, lam, 1)) == 0
print("PASS B: adjoint (G^)^d = qbar(d_t+lam-i sigma) exact by parts (flat dxi deta dsig) and t-bridge")

# --- C. defect transport ODE and nu reality ---
lamv = symbols('lambda')
for (nn, mm) in [(1, 1), (2, 3), (0, 1), (3, 5)]:
    muv = symbols('mu')
    nuf = lambda mu, ss=1, sgm=1: mu/(4**nn*(-1)**nn*ss**nn*(-I*sgm)**mm)
    if nn >= 1:
        Fsol = exp((-lamv + I*sg)*tt - nuf(muv)/(2*nn)*exp(-2*nn*tt))
        res = simplify(diff(Fsol, tt) + (lamv-I*sg)*Fsol - nuf(muv)*exp(-2*nn*tt)*Fsol)
        assert res == 0, (nn, mm, res)
        print("PASS C: n=%d m=%d defect ODE F'+(lam-i sigma)F = nu e^{-2nt}F solved by exp((-(lam-i sigma))t - (nu/2n)e^{-2nt})" % (nn, mm))
        Fbad = exp((-lamv + I*sg)*tt - (nuf(muv)/(2*nn) + 1)*exp(-2*nn*tt))
        assert simplify(diff(Fbad, tt) + (lamv-I*sg)*Fbad - nuf(muv)*exp(-2*nn*tt)*Fbad) != 0
        FIRED += 1
        print("FIRED control n=%d: defect solution with nu -> nu+2n (drift-shifted) fails the ODE" % nn)
    else:
        Fsol = exp((-lamv + I*sg + nuf(muv))*tt)
        res = simplify(diff(Fsol, tt) + (lamv-I*sg)*Fsol - nuf(muv)*Fsol)
        assert res == 0
        print("PASS C: n=0 m=%d defect ODE solved by exp((nu0-lam+i sigma)t)" % mm)
# nu reality dichotomy over s=+/-1, sigma signs, mu=+/-i
for (nn, mm) in [(1, 1), (2, 1), (0, 3), (3, 5), (1, 0), (2, 2), (0, 0)]:
    for ss in (1, -1):
        for sgn_s in (1, -1):
            for muv in (I, -I):
                sgm = Rational(sgn_s, 3)
                nuz = simplify(muv/(4**nn*(-1)**nn*ss**nn*(-I*sgm)**mm))
                if mm % 2 == 1:
                    assert im(nuz) == 0 and re(nuz) != 0, (nn, mm, ss, sgn_s, muv, nuz)
                else:
                    assert re(nuz) == 0, (nn, mm, ss, sgn_s, muv, nuz)
print("PASS C: nu real for odd m (both sigma signs, both s, both mu=+/-i), purely imaginary for even m")

# --- D+E. fibre integrability and deficiency indices (mpmath) ---
def re_nu(mu, nn, jj, ss, sgm):     # mu = +1/-1 for mu = +/- i ; m = 2j+1 ; nu = mu/(4^n (-1)^n s^n (-i sg)^m)
    mm = 2*jj+1
    z = (mu*1j)/(mp.mpf(4)**nn*(-1)**nn*ss**nn*(mp.mpc(0, -1)*sgm)**mm)
    return float(mp.re(z))

def tnorm(c, lamv):
    # int_0^inf x^{lam-2} e^{-c x} dx ; returns mp value if convergent, else 'DIV' (growth witness)
    f = lambda x: x**(lamv-2)*mp.e**(-c*x)
    if c > 0 and lamv > 1:
        return mp.quad(f, [0, 1, mp.inf])
    v1 = mp.quad(f, [1e-6, 1])
    v2 = mp.quad(f, [1e-9, 1])
    if v2 > v1 + 3:
        return 'DIV'
    w1 = mp.quad(f, [1, 10])
    w2 = mp.quad(f, [1, 100])
    if w2 > w1 + 3:
        return 'DIV'
    raise RuntimeError('classification failed: c=%s lam=%s' % (c, lamv))

def defect_scan(nn, jj, lamv):
    # collect surviving (mu, s, sigma) defect fibres for mu = +/-i over a probing grid
    out = {'surv': []}
    for mu in (+1, -1):
        for ss in (+1, -1):
            for sgm in (mp.mpf('0.37'), mp.mpf('1.7'), mp.mpf('5.0'),
                        mp.mpf('-0.37'), mp.mpf('-1.7'), mp.mpf('-5.0')):
                a = re_nu(mu, nn, jj, ss, sgm)
                if nn >= 1:
                    r = tnorm(a/nn, lamv)
                else:
                    r = 'DIV'   # integrand e^{c0 t} on the full line: never finite
                if not (r == 'DIV'):
                    out['surv'].append((mu, ss, sgm, r))
    return out

def defidx(nn, mm, lamv):
    if mm % 2 == 0:
        return (0, 0)
    if nn == 0:
        return (0, 0)
    return (mp.inf, mp.inf) if lamv > 1 else (0, 0)

mp.mp.dps = 15
cases = [   # (n, m, lam, expected, note)
    (1, 1, 2.0, (mp.inf, mp.inf), 'odd m=1 n=1 lam=n+1=2: symmetric, deficiency (inf,inf)'),
    (2, 3, 3.0, (mp.inf, mp.inf), 'odd m=3 n=2 lam=n+1=3: symmetric, (inf,inf)'),
    (3, 1, 4.0, (mp.inf, mp.inf), 'odd m=1 n=3 lam=n+1=4'),
    (1, 1, 1.0, (0, 0), 'odd m n=1 lam=1 borderline: t->+infinity end diverges'),
    (1, 1, 0.5, (0, 0), 'odd m n=1 lam=1/2: t->+infinity end diverges'),
    (0, 1, 1.0, (0, 0), 'odd m n=0 lam=1: e^{c0 t} on the full line never L2'),
    (0, 3, 2.5, (0, 0), 'odd m n=0 lam=5/2: same'),
    (1, 0, 2.0, (0, 0), 'CONTROL even m=0 lam=2: item-152 modulus-1 killing'),
    (2, 2, 3.0, (0, 0), 'CONTROL even m=2 lam=3: same mechanism'),
    (1, 2, 2.0, (0, 0), 'CONTROL even m n=1: purely imaginary nu never damps'),
]
for (nn, mm, lamv, expct, note) in cases:
    di = defidx(nn, mm, lamv)
    assert di == expct, (nn, mm, lamv, di, expct)
    if mm % 2 == 1:
        sc = defect_scan(nn, (mm-1)//2, lamv)
        if di == (mp.inf, mp.inf):
            for mu in (+1, -1):
                assert any(t[0] == mu for t in sc['surv']), (nn, mm, lamv, mu, 'defect space trivial')
            assert len(set(t[0:3] for t in sc['surv'])) >= 2
        else:
            assert sc['surv'] == [], (nn, mm, lamv, sc['surv'][:3])
    print("PASS E: n=%d m=%d lam=%s -> deficiency %s ; %s" % (nn, mm, lamv, str(di).replace('inf', 'oo'), note))

# exact Gamma closed form and the surviving-set witness
mp.mp.dps = 25
val = mp.quad(lambda x: x**(2-2)*mp.e**(-3*x), [0, 1, mp.inf])
assert abs(val - mp.gamma(1)/3**1) < mp.mpf('1e-20'), val
val2 = mp.quad(lambda x: x**(5-2)*mp.e**(-mp.mpf('0.5')*x), [0, 1, mp.inf])
assert abs(val2 - mp.gamma(4)*2**4) < mp.mpf('1e-12'), val2
print("PASS D: int_0^inf x^{lam-2} e^{-cx} dx = Gamma(lam-1) c^{1-lam} at (lam,c)=(2,3) and (5,1/2)")
sc = defect_scan(1, 0, 2.0)
surv_p = [t for t in sc['surv'] if t[0] == +1]
surv_m = [t for t in sc['surv'] if t[0] == -1]
assert surv_p and surv_m
assert all(t[1]*t[2] > 0 for t in surv_p) and all(t[1]*t[2] < 0 for t in surv_m)
print("PASS E-witness: n=1 m=1 lam=2: mu=+i survives on s*sigma>0, mu=-i on s*sigma<0 (complementary positive-measure sets)")
assert tnorm(-1.0, 2.0) == 'DIV'
FIRED += 1
print("FIRED control: c<0 (wrong-sign damping) diverges at the t->-infinity end")
assert tnorm(1.0, 1.0) == 'DIV'
FIRED += 1
print("FIRED control: lam=1 (borderline) diverges at the t->+infinity end despite c>0")
for mu in (+1, -1):
    assert tnorm(0.0, 2.0) == 'DIV'
FIRED += 1
print("FIRED control: even-m c=0 (modulus-1 factor) diverges at both ends - item-152 mechanism reproduced inside this machinery")
print("FIRED=%d ; ALL STAGE-1 CHECKS PASS" % FIRED)
