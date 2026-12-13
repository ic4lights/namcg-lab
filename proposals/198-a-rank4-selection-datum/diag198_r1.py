# -*- coding: utf-8 -*-
"""Diagnostic for proposal 198 r1: resolution behaviour of the witness defects.

Question: do the finite-grid witness defect values converge under refinement,
or do they drift?  The payload claims only "a finite-grid computation gives
nonzero values"; the diagnostic records the trend so the claim can be phrased
at the right strength.  Fixed continuum kernels (same seed, same component
draws) sampled on grids n = 12..40; both recorded witnesses; cubic (recorded
item-195 functional) and quartic (new) defects.

Run:  python -X utf8 proposals/198-a-rank4-selection-datum/diag198_r1.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
import numpy as np

L_SCALE = 1.0
W23 = 1.0
GG = 1.0

def make_grid(n, R, off=0.25):
    xs = np.linspace(-R, R, n, endpoint=False) + off
    Z = (xs[:, None] + 1j * xs[None, :]).ravel()
    return Z, (2 * R / n) ** 2

def make_kernel(Z, rng, R0=1.5, ncomp=3):
    f = np.zeros(len(Z), dtype=complex)
    for _ in range(ncomp):
        c = rng.normal() + 1j * rng.normal()
        m = (rng.normal() + 1j * rng.normal()) * 0.8
        s = 0.4 + 0.3 * rng.random()
        f = f + c * np.exp(-np.abs(Z - m) ** 2 / (2 * s * s))
    dz = Z[:, None] - Z[None, :]
    A = np.abs(dz) ** 2 * np.exp(-np.abs(dz) ** 2 / 2)
    A = A * f[:, None] * np.conj(f)[None, :]
    A = A * np.exp(-(np.abs(Z) ** 2)[:, None] / (2 * R0 * R0))
    A = A * np.exp(-(np.abs(Z) ** 2)[None, :] / (2 * R0 * R0))
    return A

def qmat(Z):
    dz = Z[:, None] - Z[None, :]
    m = ~np.isclose(dz, 0)
    denom = np.where(m, dz, 1.0)
    return np.where(m, Z[None, :] / denom, 0.0)

def phi_expImQ(Q, s):
    return np.exp(1j * s * Q.imag)

def phi_tanh(Q, s):
    return np.exp(1j * s * np.tanh(Q.imag))

def mm(X, Y, h2):
    return (X @ Y) * h2

def cm(X, Y, h2):
    return mm(X, Y, h2) - mm(Y, X, h2)

def tr(X, h2):
    return h2 * np.trace(X)

def cubic_defect(Z, h2, Phi, A2, A3):
    DZ1 = np.diag(Z.real)
    DZ2 = np.diag(Z.imag)
    K1 = L_SCALE * ((DZ2 @ A2 - A2 @ DZ2) - (DZ1 @ A3 - A3 @ DZ1))
    FA2 = Phi * A2
    FA3 = Phi * A3
    FK1 = L_SCALE * ((DZ2 @ FA2 - FA2 @ DZ2) - (DZ1 @ FA3 - FA3 @ DZ1))
    Delta = cm(FA2, FA3, h2) - Phi * cm(A2, A3, h2)
    S3_a = -(W23 / GG) * tr(mm(K1, cm(A2, A3, h2), h2), h2)
    S3_Fa = -(W23 / GG) * tr(mm(FK1, cm(FA2, FA3, h2), h2), h2)
    return S3_Fa - S3_a

def quartic_defect(Z, h2, Phi, A2, A3):
    K2 = cm(A2, A3, h2)
    FA2 = Phi * A2
    FA3 = Phi * A3
    FK2 = cm(FA2, FA3, h2)
    Delta = FK2 - Phi * K2
    S4_a = -(W23 / (2 * GG)) * tr(mm(K2, K2, h2), h2)
    S4_Fa = -(W23 / (2 * GG)) * tr(mm(FK2, FK2, h2), h2)
    return S4_Fa - S4_a

def quartic_formula(Z, h2, Phi, A2, A3):
    K2 = cm(A2, A3, h2)
    FA2 = Phi * A2
    FA3 = Phi * A3
    Delta = cm(FA2, FA3, h2) - Phi * K2
    return -(W23 / GG) * (tr(mm(Phi * K2, Delta, h2), h2)
                          + 0.5 * tr(mm(Delta, Delta, h2), h2))

print('n      R      cubic e^{isImq}   cubic tanh       quartic e^{isImq}   quartic tanh      q-formula rel')
for n in [12, 14, 16, 18, 20, 24, 28, 32, 40]:
    R = 3.0
    Z, h2 = make_grid(n, R)
    Q = qmat(Z)
    A2 = make_kernel(Z, np.random.default_rng(41))
    A3 = make_kernel(Z, np.random.default_rng(43))
    row = []
    for phi in [phi_expImQ(Q, 0.7), phi_tanh(Q, 0.9)]:
        row.append(cubic_defect(Z, h2, phi, A2, A3))
    for phi in [phi_expImQ(Q, 0.7), phi_tanh(Q, 0.9)]:
        row.append(quartic_defect(Z, h2, phi, A2, A3))
    d, f = quartic_defect(Z, h2, phi_expImQ(Q, 0.7), A2, A3), quartic_formula(Z, h2, phi_expImQ(Q, 0.7), A2, A3)
    rel = abs(d - f) / max(abs(d), 1e-300)
    print('%-6d %-6.2f %+.6e %+.6e %+.6e %+.6e  %.2e' %
          (n, R, row[0].real, row[1].real, row[2].real, row[3].real, rel))
print('')
print('--- domain scan at fixed n=20 (truncation check) ---')
for R in [3.0, 4.0, 5.0, 6.0]:
    Z, h2 = make_grid(20, R)
    Q = qmat(Z)
    A2 = make_kernel(Z, np.random.default_rng(41))
    A3 = make_kernel(Z, np.random.default_rng(43))
    d = quartic_defect(Z, h2, phi_expImQ(Q, 0.7), A2, A3)
    dt = quartic_defect(Z, h2, phi_tanh(Q, 0.9), A2, A3)
    c = cubic_defect(Z, h2, phi_expImQ(Q, 0.7), A2, A3)
    ct = cubic_defect(Z, h2, phi_tanh(Q, 0.9), A2, A3)
    print('R=%.1f  cubic Imq %+.6e  cubic tanh %+.6e  quartic Imq %+.6e  quartic tanh %+.6e'
          % (R, c.real, ct.real, d.real, dt.real))

print('')
print('--- fine resolution scan n=20..64 (quartic Imq witness) ---')
for n in [20, 24, 28, 32, 40, 48, 56, 64]:
    Z, h2 = make_grid(n, 3.0)
    Q = qmat(Z)
    A2 = make_kernel(Z, np.random.default_rng(41))
    A3 = make_kernel(Z, np.random.default_rng(43))
    d = quartic_defect(Z, h2, phi_expImQ(Q, 0.7), A2, A3)
    dt = quartic_defect(Z, h2, phi_tanh(Q, 0.9), A2, A3)
    print('n=%-3d quartic Imq %+.6e   quartic tanh %+.6e' % (n, d.real, dt.real))

print('')
print('--- domain-independence check: fine-resolution scans at R=4.5 and R=6 ---')
for R in [4.5, 6.0]:
    vals_i, vals_t = [], []
    for n in [20, 28, 36, 44, 52, 60]:
        Z, h2 = make_grid(n, R)
        Q = qmat(Z)
        A2 = make_kernel(Z, np.random.default_rng(41))
        A3 = make_kernel(Z, np.random.default_rng(43))
        d = quartic_defect(Z, h2, phi_expImQ(Q, 0.7), A2, A3)
        dt = quartic_defect(Z, h2, phi_tanh(Q, 0.9), A2, A3)
        vals_i.append((n, d.real))
        vals_t.append((n, dt.real))
    print('R=%.1f  Imq:  ' % R + '  '.join('n=%d:%+.5e' % t for t in vals_i))
    print('R=%.1f  tanh: ' % R + '  '.join('n=%d:%+.5e' % t for t in vals_t))
