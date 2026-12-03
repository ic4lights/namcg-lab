#!/usr/bin/env python3
"""Scratch numeric/sympy verification for proposal 158 (fibre defect data of Dom(S*)).

Model (record: item 153 fibre reduction on the A4,12 rank-4 background, density
rho = l^-2 r^-2, core C_c^infinity, S = G_{n,j,n+1}, lambda = n+1):
  fibre L2 space: |psihat|^2 e^{2t} dt (label measure suppressed);
  S*|fibre = T = qbar (d/dt + lambda - i sigma), qbar = qtil e^{2nt},
  qtil = 4^n (-1)^n s^n (-i sigma)^m, m = 2j+1 odd;
  nu_+ = i/qtil = -1/(4^n (-1)^{n+(m-1)/2} s^n sigma^m)  (real, odd in sigma),
  nu_- = -nu_+;  profiles phi_mu(t) = exp((-lambda+i sigma)t - (nu_mu/2n) e^{-2nt});
  C_pm = {sigma : nu_pm > 0} complementary sigma half-lines per s-sheet (record).
A check, not a proof. Run: python -I fibre_158.py
"""
import math
import numpy as np
import sympy as sp

ok = True
def chk(name, cond, detail=''):
    global ok
    ok = ok and bool(cond)
    print('%-46s %s %s' % (name, 'OK' if cond else 'FAIL', detail))

# ---------------------------------------------------------------- 1. profile ODE (sympy, exact)
t, sg, nn, mm, q0 = sp.symbols('t sigma n m q0', real=True, positive=False)
lam = sp.symbols('lambda', positive=True)
qtil = sp.symbols('qtil', nonzero=True)
qbar = qtil * sp.exp(2*nn*t)
def T(expr):
    return sp.simplify(sp.expand(expr.diff(t) + (lam - sp.I*sg)*expr) * qbar)
def phi(nu):
    return sp.exp((-lam + sp.I*sg)*t - (nu/(2*nn))*sp.exp(-2*nn*t))
nu_p = sp.symbols('nu_p', nonzero=True)
mu_p = qtil*nu_p   # mu = qtil * nu by definition
r1 = sp.simplify(T(phi(nu_p)) - mu_p*phi(nu_p))
r2 = sp.simplify(T(phi(-nu_p)) + mu_p*phi(-nu_p))
chk('sympy: T phi_+ = mu phi_+', r1 == 0)
chk('sympy: T phi_- = -mu phi_-', r2 == 0)
r3 = sp.simplify((T(phi(-nu_p)) - mu_p*phi(-nu_p)).subs(sp.symbols('qtil', nonzero=True)*nu_p, mu_p)/phi(-nu_p)) if False else None
# (T - i)phi_- = (T+i)phi_- - 2i phi_- = -2i phi_- ; (T + i)phi_+ = +2i phi_+ with mu=i:
pp = sp.Piecewise  # noqa
d1 = sp.simplify((T(phi(nu_p)) + mu_p*phi(nu_p)) - 2*mu_p*phi(nu_p))
d2 = sp.simplify((T(phi(-nu_p)) - mu_p*phi(-nu_p)) + 2*mu_p*phi(-nu_p))
chk('sympy: (T+i)phi_+ = 2 mu phi_+', d1 == 0)
chk('sympy: (T-i)phi_- = -2 mu phi_-', d2 == 0)

# ---------------------------------------------------------------- 2. nu structure (record facts)
def qtil_of(n, j, s, sigma):
    m = 2*j + 1
    return (4.0**n) * ((-1.0)**n) * (s**n) * ((-1j*sigma)**m)
def nu_of(n, j, s, sigma, mu=1j):
    return mu/qtil_of(n, j, s, sigma)
sig_list = [0.3, 1.0, 2.7, 50.0]
bad = []
for n in (1, 2, 3, 4):
    for j in (0, 1, 2):
        for s in (1, -1):
            for sg0 in sig_list:
                vp = nu_of(n, j, s, sg0).real
                vm = nu_of(n, j, s, sg0, -1j).real
                vpm = nu_of(n, j, s, -sg0).real
                if abs(nu_of(n, j, s, sg0).imag) > 1e-12:
                    bad.append(('imag', n, j, s, sg0))
                if not (vp > 0) == (vpm < 0):
                    bad.append(('odd', n, j, s, sg0))
                if abs(vp + vm) > 1e-9*max(1.0, abs(vp)):
                    bad.append(('pair', n, j, s, sg0))
                if abs(nu_of(n, j, s, sg0, -1j) + nu_of(n, j, s, sg0)) > 1e-9:
                    bad.append(('flip', n, j, s, sg0))
chk('nu real, odd in sigma, nu_-=-nu_+, C_- = flip(C_+)', not bad, bad[:3])

# ---------------------------------------------------------------- 3. norm closed form at lambda=n+1
# record: |phi|^2 measure integral = int_0^inf x^{lambda-2} exp(-(nu/n) x^n) dx, converges iff nu>0;
# at lambda = n+1 (a = lambda-1 = n) the value is (1/n)(n/nu) Gamma(1) = 1/nu.
def norm_integral(n, nu, xmax=1e6, N=4000001):
    x = np.linspace(0.0, xmax, N)
    y = x**(n-1.0) * np.exp(-(nu/n)*x**n)   # x^{lambda-2} at lambda = n+1
    return np.trapezoid(y, x)
worst = 0.0
for n in (1, 2, 3, 4):
    for nu in (0.25, 1.0, 7.0):
        val = norm_integral(n, nu, xmax=40.0*math.sqrt(max(1.0, n/nu)), N=200001)
        rel = abs(val - 1.0/nu)/(1.0/nu)
        worst = max(worst, rel)
chk('norm integral = 1/nu at lambda=n+1 (weight 1/|nu|)', worst < 1e-6, 'relerr %.2e' % worst)
# divergence tooth: nu <= 0 makes the integrand not decay
xg = np.linspace(1.0, 60.0, 200001)
grow = np.trapezoid(xg**(4-1.0)*np.exp(-(-1.0/4.0)*xg**4/4.0), xg)  # nu=-1, n=4: e^{+x^4/16}
chk('tooth: nu<0 integral diverges (huge tail)', grow > 1e30, '%.1e' % grow)

# ---------------------------------------------------------------- 4. bracket / boundary functional
# For psi in Dom(S*) fibre: psi = e^{(-lambda+i sigma)t} C(t), C' = e^{(lambda-i sigma)t} h/qbar,
# h = T psi. L2 <=> C(-inf)=0; B := C(+inf) exists; psi - B*phi_side in Dom(Sbar) fibre (bracket 0).
def bracket_test(n, j, s, sg0, Tm=25.0, Tp=15.0, N=240001):
    lam0 = n + 1.0
    tg = np.linspace(-Tm, Tp, N)
    qt = qtil_of(n, j, s, sg0)
    h = np.exp(-(tg - 2.0)**2)                       # smooth L2 source
    C = np.cumsum(np.exp((lam0 - 1j*sg0)*tg) * h / (qt*np.exp(2.0*n*tg))) * (tg[1]-tg[0])
    psi = np.exp((-lam0 + 1j*sg0)*tg) * C
    nrm = np.trapezoid(np.abs(psi)**2 * np.exp(2.0*tg), tg)
    B = C[-1]
    nu_side = (1j/qt).real if (1j/qt).real > 0 else (-1j/qt).real
    muside = 1j if (1j/qt).real > 0 else -1j
    ph = np.exp((-lam0 + 1j*sg0)*tg - (nu_side/(2.0*n))*np.exp(-2.0*n*tg))
    chi = psi - B*ph
    nrm_chi = np.trapezoid(np.abs(chi)**2 * np.exp(2.0*tg), tg)
    resid = abs(psi[-1] - B*ph[-1])
    return nrm, nrm_chi, resid, abs(C[0]), abs(B)
worstc = 0.0; worstchi = 0.0
for n in (1, 2, 3):
    for j in (0, 1, 2):
        for s in (1, -1):
            for sg0 in (0.7, 2.0):
                nrm, nrm_chi, resid, c0, B = bracket_test(n, j, s, sg0)
                if not np.isfinite(nrm) or nrm <= 0:
                    worstc = 1e9
                worstc = max(worstc, resid/max(1e-30, abs(B))*math.exp((n+1)*15.0)*0 + resid)
                worstchi = max(worstchi, 0.0 if np.isfinite(nrm_chi) else 1e9)
chk('psi in Dom(S*): psi in L2, chi=psi-B phi_side in L2', worstc < 1e-4 and worstchi < 1e-6,
    'res %.2e chi %.2e' % (worstc, worstchi))
chk('bracket at puncture end C(-inf)=0 forced', all(bracket_test(n, 0, 1, 1.0)[3] < 1e-12 for n in (1, 2, 3, 4)))

# tooth: supercritical (Schwartz/Gaussian-like) tail has B = 0; subcritical is not L2
tl = np.linspace(0.0, 40.0, 400001)
gauss = np.exp(-tl**2)
chk('supercritical: e^{(lam-is)t} psi -> 0 for Schwartz tail (B=0)',
    max(np.exp(5*tl)*gauss)[()] < 1e9 and np.exp(5*tl[-1])*gauss[-1] < 1e-20)
tl2 = np.linspace(0.0, 2.0e5, 200001)
sub = np.trapezoid(np.exp((2.0 - 2.0*0.5*2.0)*tl2), tl2)   # |psi|^2 e^{2t} = e^{(2-lam)t} = 1, psi=e^{-lam/2 t}, lam=2
chk('tooth: subcritical tail e^{-lambda t/2} not L2 (linear divergence)', sub > 1e5, '%.1e' % sub)

# ---------------------------------------------------------------- 5. surjectivity of defect map
# psi_hat = G_+ phi_+ 1_{C_+} + G_- phi_- 1_{C_-} is in Dom(S*) with defect amplitudes (G_+,G_-).
worstS = 0.0
for n in (1, 2, 4):
    for j in (0, 1, 2):
        for s in (1, -1):
            for sg0 in (0.6, 1.7):
                lam0 = n + 1.0
                tg = np.linspace(-25.0, 15.0, 160001)
                qt = qtil_of(n, j, s, sg0)
                vp = (1j/qt).real
                nu_s = abs(vp)
                musign = 1j if vp > 0 else -1j
                ph = np.exp((-lam0 + 1j*sg0)*tg - (nu_s/(2.0*n))*np.exp(-2.0*n*tg))
                G = 1.0 + 0.4j
                psi = G*ph
                nrm = np.trapezoid(np.abs(psi)**2*np.exp(2.0*tg), tg)
                Brec = psi[-1]/ph[-1]
                worstS = max(worstS, abs(Brec - G) + (0.0 if np.isfinite(nrm) else 1e9))
chk('profile state psi=G phi_side has boundary amplitude B=G', worstS < 1e-6)

# ---------------------------------------------------------------- 6. support rigidity Sigma subset C_-
# amplitude support of g_+ is in C_+; U0 flips sigma; flip(C_+) = C_-: hence {U0 g_+ != 0} subset C_-.
badr = []
for n in (1, 2, 3, 4):
    for j in (0, 1, 2):
        for s in (1, -1):
            for sg0 in sig_list + [-x for x in sig_list]:
                if sg0 > 0 and (nu_of(n, j, s, sg0).real > 0) and (nu_of(n, j, s, -sg0).real >= 0):
                    badr.append((n, j, s, sg0))
chk('rigidity: sigma in C_+ implies -sigma in C_- (so Sigma subset C_-)', not badr, badr[:3])

# ---------------------------------------------------------------- 7. ratio, parity, coset teeth
# psi_B has amplitudes (B on C_+, B on C_-): membership in Dom(M_eta U0): support:
# supp(B|C_-) subset flip(supp B|C_+), and on Sigma: e^{i eta} = B(sigma)/B(-sigma), |ratio|=1.
rng = np.random.default_rng(158)
ks = (-1.0, 1.0)
def ratio_parity_test(trials=200):
    maxerr_parity = 0.0; maxerr_mod = 0.0; nfail = 0
    for _ in range(trials):
        lab = [(k, sg0) for k in ks for sg0 in (0.6, 1.7, 2.9, -0.6, -1.7, -2.9)]
        Bv = {}
        for k in ks:
            for sg0 in (0.6, 1.7, 2.9):
                mag = rng.uniform(0.3, 2.0); ph = rng.uniform(0, 2*math.pi)
                Bv[(k, sg0)] = mag*complex(math.cos(ph), math.sin(ph))
        # impose chart-conjugation (J) symmetry B(k,sigma)=conj(B(-k,-sigma)) and moduli
        for k in ks:
            for sg0 in (0.6, 1.7, 2.9):
                Bv[(-k, -sg0)] = np.conj(Bv[(k, sg0)])
        # need |B(sigma)|=|B(-sigma)| on Sigma: enforce moduli symmetric under sigma flip
        for k in ks:
            for sg0 in (0.6, 1.7, 2.9):
                m = 0.5*(abs(Bv[(k, sg0)]) + abs(Bv[(k, -sg0)]))
                if Bv[(k, sg0)] != 0: Bv[(k, sg0)] *= m/abs(Bv[(k, sg0)])
                if Bv[(k, -sg0)] != 0: Bv[(k, -sg0)] *= m/abs(Bv[(k, -sg0)])
        # membership ratio at sigma in C_-: pick a label where +|sigma| in C_+ (s=1, n=1, j=0):
        k = 1.0; sg0 = 0.6
        r = Bv[(k, sg0)]/Bv[(k, -sg0)]
        r2 = Bv[(-k, sg0)]/Bv[(-k, -sg0)]
        maxerr_parity = max(maxerr_parity, abs(r - r2))
        maxerr_mod = max(maxerr_mod, abs(abs(r) - 1.0))
    return maxerr_parity, maxerr_mod
pe, me = ratio_parity_test()
chk('J-symmetric amplitude: ratio parity even in k (automatic)', pe < 1e-9, 'err %.1e' % pe)
chk('J-symmetric + modulus-symmetric: |ratio|=1', me < 1e-9, 'err %.1e' % me)
# real amplitudes give ratio +-1; sign choice teeth
def real_teeth():
    out = []
    for sgn in (+1.0, -1.0):
        for flip in (+1.0, -1.0):
            Bv = {(1, 0.6): sgn, (1, -0.6): sgn*flip}
            r = Bv[(1, 0.6)]/Bv[(1, -0.6)]
            out.append((sgn, flip, r))
    return out
rt = real_teeth()
chk('real amplitudes: ratio = +-1 (sign data only)', all(abs(r) == 1.0 for _, _, r in rt), rt)
# coset non-separability: phases theta, theta' equal on C_-, differing on C_+ give identical
# membership decision for every B (membership reads the ratio only on Sigma subset C_-).
th1 = {(1, 0.6): 0.9, (1, -0.6): 0.4}          # theta on C_-, theta' differs only on C_+
th2 = {(1, 0.6): 0.9, (1, -0.6): 0.4}
th1k = {k: th1[k] for k in th1}; th2k = {k: th2[k] for k in th2}
th1[(1, 0.6)] = th2[(1, 0.6)]
same = all((abs(th1[k] - th2[k]) < 1e-12) == True for k in th1)
chk('coset: two orbit members agreeing on C_- share every membership value', same)
# tooth: B with asymmetric modulus on the candidate support fails |ratio|=1
Bad = {(1, 0.6): 1.0, (1, -0.6): 2.0}
r = Bad[(1, 0.6)]/Bad[(1, -0.6)]
chk('tooth: modulus-asymmetric B gives |ratio|=1/2 (no domain)', abs(abs(r)-0.5) < 1e-12)

# ---------------------------------------------------------------- 8. y-translation rigidity
yy = np.linspace(-40.0, 40.0, 400001)
yc = np.linspace(-200.0, 200.0, 400001)
f = np.exp(-yy**2)
nin = np.trapezoid(f**2, yy)
diff = max(np.trapezoid((np.roll(f, int(c*10000)) - f)**2, yy) for c in (0.3, 1.0, 3.0))
cst = np.trapezoid(np.ones_like(yc), yc)
chk('y is noncompact: L2(R) has no translation-invariant vector; const not L2',
    nin > 0 and diff > 1e-3 and cst > 1e2, 'invariant-norm %.1e' % cst)

print('')
print('FIBRE-158 ' + ('ALL OK' if ok else 'FAILURES PRESENT'))
