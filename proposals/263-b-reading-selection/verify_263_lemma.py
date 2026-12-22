"""Item 263, Lemma 1 (finite-dimensional Hilbert space).

Psi_-(e) = Psi0 + e*eta_-, Psi_+(e) = Psi0 + e*eta_+ in H_D (x) H_Dbar, Psi0 normalised, rho0 = Tr_Dbar |Psi0><Psi0|
faithful.  tau(e) = Tr_Dbar |Psi_-><Psi_+| / <Psi_+|Psi_->,  rho_pm(e) = Tr_Dbar |Psi_pm><Psi_pm| / <Psi_pm|Psi_pm>.
Claim (exact, first order, every n):
  d/de ln Tr tau^n  = mean_pm d/de ln Tr rho_pm^n + i*(Im<Psi0|A_n|eta_-> - Im<Psi0|A_n|eta_+>)
  d/de S(tau)       = mean_pm d/de S(rho_pm)      + i*(Im<Psi0|Abar|eta_-> - Im<Psi0|Abar|eta_+>)
with A_n = n (rho0^{n-1}/Tr rho0^n - 1) (x) 1 and Abar = (-ln rho0 - S0) (x) 1.  The imaginary part vanishes for real
Psi0, eta_pm in a basis where rho0 is real.  The superposition Psi_s ~ Psi_- + Psi_+ and the mixture
(rho_- + rho_+)/2 have the mean as first-order data.  Teeth: complex eta -> Im part nonzero; second order -> the
pseudo quantity differs from the mean.
Run: python proposals/263-b-reading-selection/verify_263_lemma.py
"""
import numpy as np
from scipy.linalg import logm, expm

rng = np.random.default_rng(263)
dA, dB = 3, 4
FAILS = []


def check(name, ok, info=""):
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok:
        FAILS.append(name)


def ptrace_ket_bra(k, b):
    """Tr_B |k><b| for vectors on dA*dB (no conjugation on b applied here: pass b already as the bra row)."""
    K = k.reshape(dA, dB)
    Bm = b.reshape(dA, dB)
    return K @ Bm.conj().T


def tau_of(e, psi0, em, ep):
    pm, pp = psi0 + e * em, psi0 + e * ep
    t = ptrace_ket_bra(pm, pp)
    return t / np.trace(t)


def rho_of(e, psi0, eta):
    p = psi0 + e * eta
    r = ptrace_ket_bra(p, p)
    return r / np.trace(r)


def renyi_log(M, n):
    return np.log(np.trace(np.linalg.matrix_power(M, n)))


def pseudo_S(M):
    return -np.trace(M @ logm(M))


def deriv(f, h=1e-6):
    return (f(h) - f(-h)) / (2 * h)


def run(real, label):
    if real:
        psi0 = rng.normal(size=dA * dB)
        em, ep = rng.normal(size=dA * dB), rng.normal(size=dA * dB)
    else:
        psi0 = rng.normal(size=dA * dB) + 1j * rng.normal(size=dA * dB)
        em = rng.normal(size=dA * dB) + 1j * rng.normal(size=dA * dB)
        ep = rng.normal(size=dA * dB) + 1j * rng.normal(size=dA * dB)
    psi0 = psi0 / np.linalg.norm(psi0)
    rho0 = ptrace_ket_bra(psi0, psi0)
    S0 = float(np.real(pseudo_S(rho0)))
    worst_lemma, worst_mean, im_size = 0.0, 0.0, 0.0
    for n in (2, 3, 4):
        dt = deriv(lambda e: renyi_log(tau_of(e, psi0, em, ep), n))
        dm = deriv(lambda e: renyi_log(rho_of(e, psi0, em), n))
        dp = deriv(lambda e: renyi_log(rho_of(e, psi0, ep), n))
        An = np.kron(n * (np.linalg.matrix_power(rho0, n - 1) / np.trace(np.linalg.matrix_power(rho0, n))
                          - np.eye(dA)), np.eye(dB))
        im = (np.vdot(psi0, An @ em)).imag - (np.vdot(psi0, An @ ep)).imag
        pred = 0.5 * (dm + dp) + 1j * im
        worst_lemma = max(worst_lemma, abs(dt - pred))
        worst_mean = max(worst_mean, abs(dt - 0.5 * (dm + dp)))
        im_size = max(im_size, abs(im))
    dt = deriv(lambda e: pseudo_S(tau_of(e, psi0, em, ep)))
    dm = deriv(lambda e: pseudo_S(rho_of(e, psi0, em)))
    dp = deriv(lambda e: pseudo_S(rho_of(e, psi0, ep)))
    Abar = np.kron(-logm(rho0) - S0 * np.eye(dA), np.eye(dB))
    im = (np.vdot(psi0, Abar @ em)).imag - (np.vdot(psi0, Abar @ ep)).imag
    worst_lemma = max(worst_lemma, abs(dt - (0.5 * (dm + dp) + 1j * im)))
    worst_mean = max(worst_mean, abs(dt - 0.5 * (dm + dp)))
    im_size = max(im_size, abs(im))
    # superposition and mixture
    ds = deriv(lambda e: pseudo_S(rho_of(e, psi0, 0.5 * (em + ep))))
    dmix = deriv(lambda e: pseudo_S(0.5 * (rho_of(e, psi0, em) + rho_of(e, psi0, ep))))
    sup_err = max(abs(ds - 0.5 * (dm + dp)), abs(dmix - 0.5 * (dm + dp)))
    print(f"[{label}] S0={S0:.6f} dS_-={np.real(dm):+.6f} dS_+={np.real(dp):+.6f} dS(tau)={dt:.6f}")
    return worst_lemma, worst_mean, im_size, sup_err, (psi0, em, ep)


wl, wm, ims, se, _ = run(True, "real")
check("L1 real: first-order pseudo-Renyi(n=2,3,4)/pseudo-entropy = lemma formula", wl < 1e-6, f"(max err {wl:.2e})")
check("L1 real: imaginary part vanishes, value = mean of the two states", wm < 1e-6 and ims < 1e-12,
      f"(max |tau-mean| {wm:.2e}, |Im| {ims:.1e})")
check("L1 real: superposition and mixture carry the mean at first order", se < 1e-6, f"(err {se:.2e})")
wl, wm, ims, se, _ = run(False, "complex")
check("L1 complex: lemma formula incl. imaginary part", wl < 1e-6, f"(max err {wl:.2e})")
check("TEETH complex data: tau differs from the mean at first order (Im part)", wm > 1e-3 and ims > 1e-3,
      f"(|tau-mean| {wm:.3e}, |Im| {ims:.3e})")
check("L1 complex: superposition and mixture still carry the mean", se < 1e-6, f"(err {se:.2e})")

# second order teeth (real data): S(tau) - mean is O(e^2), nonzero
psi0 = rng.normal(size=dA * dB); psi0 /= np.linalg.norm(psi0)
em, ep = rng.normal(size=dA * dB), rng.normal(size=dA * dB)
vals = []
for e in (1e-3, 2e-3, 4e-3):
    d = pseudo_S(tau_of(e, psi0, em, ep)) - 0.5 * (pseudo_S(rho_of(e, psi0, em)) + pseudo_S(rho_of(e, psi0, ep)))
    vals.append(d)
r1, r2 = abs(vals[1] / vals[0]), abs(vals[2] / vals[1])
check("TEETH second order: S(tau)-mean scales as e^2 and is nonzero", abs(vals[0]) > 1e-8 and 3.5 < r1 < 4.5
      and 3.5 < r2 < 4.5, f"(ratios {r1:.3f}, {r2:.3f}; value at e=0.001: {vals[0]:.3e})")

print("ALL PASS" if not FAILS else f"FAILURES: {FAILS}")
