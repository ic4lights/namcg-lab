"""Item 264: finite-dimensional checks of the first-order operator identification of the transition matrix.

H = H_D (x) H_Dbar, Psi_mp(e) = Psi_0 + e Psidot_mp (unnormalised), tau(e) = Tr_Dbar|Psi_-><Psi_+| / <Psi_+|Psi_->.
rho_m(e) = reduced state of the normalised Psi_0 + e Psidot_m, Psidot_m = (Psidot_- + Psidot_+)/2.
Checks:
  F1 Herm(tau(e)) - rho_m(e) = O(e^2) (complex and real data);
  F2 the anti-Hermitian part: (tau - tau^dag)/(2e) -> a = 1/2 Tr_Dbar(|d><0| - |0><d|) - i Im<0|d> rho_0, d = Psidot_- - Psidot_+,
     and Tr(a f(rho_0)) = i Im(<0|f(rho_0)(x)1|d> - <0|d> Tr f(rho_0) rho_0) for f = rho_0^k, ln rho_0: nonzero for complex
     data, zero for real data;
  F3 superposition, mixture and rho_m coincide to O(e^2) and differ at O(e^2) (teeth: identity is first order only);
  F4 dS(tau)/de = dS(rho_m)/de for real data; for complex data they differ by i * real;
  F5 antiunitary form: U T^T U^T = Theta T^dag Theta^-1 with Theta = U K (K complex conjugation), and
     Tr (U T^T U^T)^n = Tr T^n.
Run: python proposals/264-b-vacuum-covariance/verify_264_lemma.py [--dD 3] [--dB 4] [--seed 264]
"""
import argparse
import numpy as np
from scipy.linalg import logm

ap = argparse.ArgumentParser()
ap.add_argument("--dD", type=int, default=3)
ap.add_argument("--dB", type=int, default=4)
ap.add_argument("--seed", type=int, default=264)
args = ap.parse_args()
dD, dB = args.dD, args.dB
rng = np.random.default_rng(args.seed)
FAILS = []


def check(name, ok, info=""):
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok:
        FAILS.append(name)


def vec(real):
    v = rng.normal(size=(dD, dB))
    if not real:
        v = v + 1j * rng.normal(size=(dD, dB))
    return v


def red(a, b):  # Tr_Dbar |a><b|
    return a @ b.conj().T


def ip(a, b):  # <a|b>
    return np.vdot(a, b)


def tau(e, P0, Pm, Pp):
    a, b = P0 + e * Pm, P0 + e * Pp
    return red(a, b) / ip(b, a)


def state(v):
    return red(v, v) / ip(v, v).real


def herm(X):
    return 0.5 * (X + X.conj().T)


def entropy_like(X):
    return -np.trace(X @ logm(X))


for real in (False, True):
    tag = "real" if real else "complex"
    P0 = vec(real); P0 /= np.sqrt(ip(P0, P0).real)
    Pm, Pp = vec(real), vec(real)
    Pmean = 0.5 * (Pm + Pp)
    d = Pm - Pp
    rho0 = state(P0)
    # F1
    errs = [np.max(np.abs(herm(tau(e, P0, Pm, Pp)) - state(P0 + e * Pmean))) for e in (1e-3, 2e-3, 4e-3)]
    r = errs[2] / errs[1]
    check(f"F1 [{tag}] Herm(tau) - rho_m = O(e^2)", 3.5 < r < 4.5 and errs[0] < 1e-4, f"(ratio {r:.3f}, err {errs[0]:.1e})")
    # F2
    e = 1e-6
    T = tau(e, P0, Pm, Pp)
    a_num = (T - T.conj().T) / (2 * e)
    a_th = 0.5 * (red(d, P0) - red(P0, d)) - 1j * ip(P0, d).imag * rho0
    err2 = np.max(np.abs(a_num - a_th))
    vals = []
    for f in (rho0, rho0 @ rho0, logm(rho0)):
        lhs = np.trace(a_th @ f)
        rhs = 1j * ((np.vdot(P0, f @ d)).imag - ip(P0, d).imag * np.trace(f @ rho0).real)
        vals.append((lhs, rhs))
    err2b = max(abs(l - r_) for l, r_ in vals)
    size = max(abs(l) for l, _ in vals)
    anorm = np.max(np.abs(a_th))
    if real:
        check(f"F2 [{tag}] anti-Hermitian part a: formula, nonzero, Tr(a f(rho0)) = 0",
              err2 < 1e-5 and anorm > 1e-2 and size < 1e-12, f"(formula err {err2:.1e}, |a| {anorm:.3f}, max|Tr a f| {size:.1e})")
    else:
        check(f"F2 [{tag}] anti-Hermitian part a: formula and Tr(a f(rho0)) = i Im(...), nonzero",
              err2 < 1e-5 and err2b < 1e-10 and size > 1e-3, f"(formula err {err2:.1e}, max|Tr a f| {size:.3e})")
    # F3 (generic second-order terms in Psi_mp, so that the superposition is not exactly rho_m)
    Qm2, Qp2 = vec(real), vec(real)
    out = []
    for e in (2e-3, 4e-3):
        vm, vp = P0 + e * Pm + e * e * Qm2, P0 + e * Pp + e * e * Qp2
        sup = state(vm + vp)
        mix = 0.5 * (state(vm) + state(vp))
        rm = state(P0 + e * Pmean)
        out.append((np.max(np.abs(sup - rm)), np.max(np.abs(mix - rm)), np.max(np.abs(sup - mix))))
    rats = [out[1][k] / out[0][k] for k in range(3)]
    check(f"F3 [{tag}] superposition = mixture = rho_m to O(e^2), each difference nonzero at O(e^2)",
          all(3.5 < x < 4.5 for x in rats) and min(out[0]) > 1e-9,
          f"(ratios {rats[0]:.3f}, {rats[1]:.3f}, {rats[2]:.3f}; sup-mix at e=2e-3: {out[0][2]:.2e})")
    # F4
    h = 1e-5
    dSt = (entropy_like(tau(h, P0, Pm, Pp)) - entropy_like(tau(-h, P0, Pm, Pp))) / (2 * h)
    dSm = (entropy_like(state(P0 + h * Pmean)) - entropy_like(state(P0 - h * Pmean))) / (2 * h)
    if real:
        check(f"F4 [{tag}] dS(tau) = dS(rho_m)", abs(dSt - dSm) < 1e-6, f"(dS(tau) {dSt.real:+.8f}, dS(rho_m) {dSm.real:+.8f})")
    else:
        check(f"F4 [{tag}] Re dS(tau) = dS(rho_m), Im dS(tau) != 0",
              abs(dSt.real - dSm.real) < 1e-6 and abs(dSt.imag) > 1e-4, f"(Im dS(tau) {dSt.imag:+.6f})")

# F5
n = dD
Tm = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
U = np.eye(n)[rng.permutation(n)]
lhs = U @ Tm.T @ U.T
Theta_conj = U @ np.conj(Tm.conj().T) @ U.T  # Theta X Theta^-1 = U conj(X) U^T, X = T^dag
err5 = np.max(np.abs(lhs - Theta_conj))
tr = max(abs(np.trace(np.linalg.matrix_power(lhs, k)) - np.trace(np.linalg.matrix_power(Tm, k))) for k in (2, 3, 4))
noT = max(abs(np.trace(np.linalg.matrix_power(U @ Tm @ U.T, 2) @ Tm) - np.trace(np.linalg.matrix_power(lhs, 2) @ Tm)) for _ in [0])
check("F5 U T^T U^T = Theta T^dag Theta^-1 and Tr powers invariant", err5 < 1e-12 and tr < 1e-10,
      f"(err {err5:.1e}, trace err {tr:.1e})")
print("ALL PASS" if not FAILS else f"FAILURES: {FAILS}")
