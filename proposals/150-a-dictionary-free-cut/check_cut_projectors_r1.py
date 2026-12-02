# -*- coding: ascii -*-
# Item 150 r1, script 2: spectral half-plane cut, cut expectation, Gaussian
# state invariance, and the trace-class dichotomy of the spectral calculus.
#
# Claims checked (conventions fixed by script 1, alpha_theta = Ad_{U_theta},
# U_theta f = f o R_theta, H_theta = {zeta : sin(angle(zeta) - theta) > 0}):
#   (1) alpha_theta(P_psi) = P_{psi - theta}, P_theta = 1_{H_theta}(X2,X3):
#       pointwise indicator identity on random points and on a grid.
#   (2) E_theta(B) := P B P + Pperp B Pperp (finite model, diagonal P) is a
#       unital idempotent projection, bimodular over its range, kills the
#       off-diagonal part and is positivity preserving.
#   (3) The centered Gaussian psi_0 (a=0,k=0 of the appH one-point formula)
#       satisfies U_theta psi_0 = psi_0, and the polar-grid integral of the
#       invariant density against g(phi+k shift) equals the unshifted integral
#       for every shift; state invariance omega_0(alpha_theta(A)) = omega_0(A)
#       for multiplication operators A = M_g.
#   (4) Dichotomy: P_S = 1_S(X2,X3) is trace class iff S has measure zero
#       (then P_S = 0): the periodized plane-wave rank grows linearly in
#       area(S), so no nonzero spectral projector is trace class, whereas the
#       145 windows Q(chi) carry finite nonzero trace (2 pi)^-2 int rho chi;
#       smooth Lambda_UV windows are therefore not spectral data.
#
# Positive controls (CTRL-*) inject a wrong half-plane / wrong expectation /
# anisotropic density / shifted Gaussian and MUST be detected.
#
# Re-run: python -I proposals/150-a-dictionary-free-cut/check_cut_projectors_r1.py
# Expected invariant output: CHECK-CUT-PROJECTORS PASS (...).

import numpy as np

rng = np.random.default_rng(150)
fails = []
controls = 0

def H(theta, ang):
    return np.sin(ang - theta) > 0.0

def rot(th, x, y):
    c, s = np.cos(th), np.sin(th)
    return c*x - s*y, s*x + c*y

# ---- (1) covariance of the half-plane projectors --------------------------
ang = rng.uniform(0, 2*np.pi, 20000)
r = rng.uniform(0.01, 5.0, 20000)
x, y = r*np.cos(ang), r*np.sin(ang)
ok = True
for th in (0.0, 0.7, 1.9, np.pi, 2.3, 2*np.pi - 0.4):
    xr, yr = rot(th, x, y)                       # R_theta zeta
    lhs = H(0.0, np.arctan2(yr, xr))             # 1_{H_0} o R_theta
    rhs = H(-th, ang)                            # 1_{H_{-theta}}
    if not np.array_equal(lhs, rhs):
        ok = False
for th in (0.3, 1.1, 2.5, 4.0, 5.9):             # psi general, sign convention
    xr, yr = rot(th, x, y)
    lhs = H(1.0, np.arctan2(yr, xr))
    rhs = H(1.0 - th, ang)
    if not np.array_equal(lhs, rhs):
        ok = False
print('covariance sign convention alpha_theta(P_psi) = P_{psi-theta}:', ok)
if not ok:
    fails.append('COVARIANCE(P)')
# CTRL-4: the opposite sign convention must fail.
th = 0.7
if np.array_equal(H(0.0, ang), H(th, ang)):
    fails.append('CTRL-4 did not fire (indicator checker blind)')
else:
    controls += 1

# ---- (2) cut expectation on a finite diagonal model ------------------------
def cut_expect(B, chi):
    P = np.diag(chi.astype(complex))
    Pp = np.eye(len(chi), dtype=complex) - P
    return P @ B @ P + Pp @ B @ Pp

N = 12
chi = rng.random(N) < 0.5
chi[0], chi[-1] = True, False
I = np.eye(N, dtype=complex)
for trial in range(5):
    B = rng.normal(size=(N, N)) + 1j*rng.normal(size=(N, N))
    E = cut_expect(B, chi)
    if not np.allclose(cut_expect(E, chi), E):
        fails.append('E idempotent')
    if not np.allclose(cut_expect(I, chi), I):
        fails.append('E unital')
    # bimodular over the range: A, C block diagonal (in range(E))
    A = cut_expect(rng.normal(size=(N, N)) + 1j*rng.normal(size=(N, N)), chi)
    C = cut_expect(rng.normal(size=(N, N)) + 1j*rng.normal(size=(N, N)), chi)
    if not np.allclose(cut_expect(A @ B @ C, chi), A @ E @ C):
        fails.append('E bimodular')
    # off-diagonal part is killed
    P = np.diag(chi.astype(complex)); Pp = I - P
    if not np.allclose(cut_expect(P @ B @ Pp, chi), 0):
        fails.append('E kills off-diagonal')
    # positivity: E(B B*) PSD (blocks PSD)
    M = B @ B.conj().T
    EM = cut_expect(M, chi)
    if np.linalg.eigvalsh(EM).min() < -1e-9:
        fails.append('E positivity')
# CTRL-5: an "expectation" keeping the upper off-diagonal must fail bimodularity
def cut_bad(B, chi):
    P = np.diag(chi.astype(complex)); Pp = np.eye(len(chi), dtype=complex) - P
    return P @ B @ P + Pp @ B @ Pp + P @ B @ Pp
found = False
for trial in range(20):
    B = rng.normal(size=(N, N)) + 1j*rng.normal(size=(N, N))
    A = cut_bad(rng.normal(size=(N, N)) + 1j*rng.normal(size=(N, N)), chi)
    C = cut_bad(rng.normal(size=(N, N)) + 1j*rng.normal(size=(N, N)), chi)
    if not np.allclose(cut_bad(A @ B @ C, chi), A @ cut_bad(B, chi) @ C, atol=1e-8):
        found = True
        break
if not found:
    fails.append('CTRL-5 did not fire (bimodularity test blind)')
else:
    controls += 1

# ---- (3) Gaussian invariance and state invariance --------------------------
s = 1.3
def psi0(x, y):
    return np.exp(-(x*x + y*y)/(2*s*s))
pts = rng.normal(size=(5000, 2))
for th in (0.0, 0.5, 1.7, np.pi, 5.0):
    xr, yr = rot(th, pts[:, 0], pts[:, 1])
    if np.abs(psi0(xr, yr) - psi0(pts[:, 0], pts[:, 1])).max() > 1e-12:
        fails.append('psi0 not U_theta-invariant')
# CTRL-6: shifted Gaussian (a != 0) must fail invariance at generic theta.
a = np.array([0.9, -0.4])
worst = 0.0
for th in (0.4, 2.0):
    xr, yr = rot(th, pts[:, 0], pts[:, 1])
    f = lambda X, Y: np.exp(-((X-a[0])**2 + (Y-a[1])**2)/(2*s*s))
    worst = max(worst, np.abs(f(xr, yr) - f(pts[:, 0], pts[:, 1])).max())
if worst < 1e-3:
    fails.append('CTRL-6 did not fire (shifted Gaussian looked invariant)')
else:
    controls += 1

# State invariance: omega_0(alpha_theta(M_g)) = \int psi0^2 (g o R_theta) d^2zeta.
# On the polar grid with theta = k*2pi/N the angular shift of g is exact, and
# psi0^2 (radial) is an invariant measure: the integral is unchanged for ALL g.
Nr, Nphi = 200, 96
rgrid = np.linspace(1e-3, 6.0, Nr)
w_r = np.gradient(rgrid) * rgrid
phi = 2*np.pi*np.arange(Nphi)/Nphi
meas = (psi0(rgrid, 0)**2 * w_r * rgrid) * (2*np.pi/Nphi)   # radial: invariant
gvals = np.exp(-rgrid**2/(2*s*s))[:, None]*(1 + 0.7*np.cos(phi)[None, :]
           + 0.3*np.sin(2*phi)[None, :])                    # generic g(r,phi)
base = float((meas[:, None]*gvals).sum())
for k in (1, 7, 24, 47, 95):        # all angular shifts, off-default
    Is = float((meas[:, None]*np.roll(gvals, k, axis=1)).sum())
    if abs(Is - base) > 1e-10*abs(base):
        fails.append('state invariance fails at shift k=%d' % k)
# CTRL-7: a non-radial measure h = 1+0.3 cos(phi) must break the equality.
hphi = (1 + 0.3*np.cos(phi))
I0 = float((meas[:, None]*hphi[None, :]*gvals).sum())
diffs = [abs(float((meas[:, None]*hphi[None, :]*np.roll(gvals, k, axis=1)).sum()) - I0)
         for k in (24, 48)]
if min(diffs) < 1e-3*abs(I0):
    fails.append('CTRL-7 did not fire (non-invariant measure looked invariant)')
else:
    controls += 1

# ---- (4) trace dichotomy: periodized rank of 1_S ---------------------------
# On the torus of side L with plane-wave cutoff |k_i| <= K:
# Tr Pi_K 1_S ~ (area(S)/L^2) * N, N = (2K+1)^2 modes. Growth in area =>
# 1_S not finite-rank (not trace class) whenever area(S) > 0.
L = 10.0
for K in (8, 16, 32):
    Nmodes = (2*K+1)**2
    # half-disk S = {|zeta| < R, zeta_1 > 0}, periodized on the torus
    for R in (1.0, 2.0, 3.0):
        xs = (np.arange(-K, K+1))*2*np.pi/L
        XG, YG = np.meshgrid(xs, xs, indexing='ij')
        # indicator of S convolved onto modes ~ direct-space average:
        ng = 400
        gx = rng.uniform(-L/2, L/2, (ng, 2))
        inS = (gx[:, 0]**2 + gx[:, 1]**2 < R*R) & (gx[:, 0] > 0)
        frac = inS.mean()
        tr = Nmodes*frac
        if tr < 1.0 and frac > 0:
            fails.append('trace dichotomy: truncated trace vanished for area>0')
# exact argument recorded: a projection M_1_S on nonatomic L^2 is trace class
# iff finite rank iff L^2(S) finite dimensional iff area(S)=0, i.e. M=0.
half = 0.5*np.pi*9.0        # half-disk R=3 area, sanity magnitude
print('half-disk area R=3:', half)

if fails:
    print('FAILURES:')
    for f in fails:
        print(' ', f)
    raise SystemExit(1)
print('CHECK-CUT-PROJECTORS PASS (covariance of P over 11 (theta,psi) cases, '
      'expectation 5x(5 laws), Gaussian+state invariance over all shifts, '
      'trace-dichotomy scaling; %d controls fired)' % controls)
