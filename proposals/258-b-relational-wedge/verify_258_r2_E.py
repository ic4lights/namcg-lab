#!/usr/bin/env python3
"""Item 258 r2, F5 strengthening of E1 (pack only; no payload claim changes).
Planar cut: the per-mode shift by theta2|k4|/2 along x^3 is a NON-integer translation in general.  On an odd
periodic ring the band-limited (Fourier) translation U_a = F^-1 diag(e^{-i k a}) F is real orthogonal for any real a,
commutes with the circulant Gaussian operator, so the subsystem spanned by U_a(half-ring) has the same entropy as
the half-ring.  Controls: (i) inhomogeneous mass breaks the equality; (ii) an orthogonal (hence symplectic) map that
does NOT commute with the Gaussian operator (a rotation mixing sites across the cut) changes the entropy.  Run: python proposals/258-b-relational-wedge/verify_258_r2_E.py [--theta T] [--L L]
"""
import argparse, numpy as np
ap = argparse.ArgumentParser(); ap.add_argument('--theta', type=float, default=0.7); ap.add_argument('--L', type=int, default=121)
a = ap.parse_args(); L = a.L; assert L % 2 == 1
fails = []
def chk(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + ('  ' + info if info else ''));  ok or fails.append(n)
k = 2*np.pi*np.fft.fftfreq(L)
def U(sh):
    M = np.fft.ifft(np.exp(-1j*k*sh)[:, None]*np.fft.fft(np.eye(L), axis=0), axis=0)
    return M
def cov(m2):
    K = np.diag(2 + m2) - np.roll(np.eye(L), 1, 0) - np.roll(np.eye(L), -1, 0)
    w, V = np.linalg.eigh(K); return 0.5*(V*w**-0.5) @ V.T, 0.5*(V*w**0.5) @ V.T, K
def S(X, P, Vx, Vp):
    XA, PA = Vx.T @ X @ Vx, Vp.T @ P @ Vp
    nu = np.sqrt(np.clip(np.linalg.eigvals(XA @ PA).real, 0.25, None)); nu = nu[nu > 0.5 + 1e-12]
    return float(np.sum((nu + .5)*np.log(nu + .5) - (nu - .5)*np.log(nu - .5)))
E = np.eye(L)[:, :L//2]
import scipy.linalg as sl
A = np.zeros((L, L)); idx = list(range(L//2 - 3, L//2 + 3)); rs = np.random.default_rng(5).normal(size=(6, 6))
A[np.ix_(idx, idx)] = 0.6*(rs - rs.T); Q = sl.expm(A)
kmodes = np.linspace(0.05, 1.2, 9); thl = a.theta*10
s0 = s1 = c0 = c1 = n1 = 0.0; maximag = maxorth = maxcomm = 0.0; frac = []
for kk in kmodes:
    sh = thl*abs(kk)/2; frac.append(sh - round(sh))
    Um = U(sh); maximag = max(maximag, np.abs(Um.imag).max()); Ur = Um.real
    maxorth = max(maxorth, np.abs(Ur.T @ Ur - np.eye(L)).max())
    X, P, K = cov(np.full(L, kk**2)); maxcomm = max(maxcomm, np.abs(Ur @ K - K @ Ur).max())
    V = Ur @ E
    s0 += S(X, P, E, E); s1 += S(X, P, V, V)
    Vq = Q @ E; n1 += S(X, P, Vq, Vq)   # control: orthogonal but not commuting with K
    m2 = kk**2*(1 + 0.8*np.cos(2*np.pi*np.arange(L)/L)); Xt, Pt, _ = cov(m2)
    c0 += S(Xt, Pt, E, E); c1 += S(Xt, Pt, V, V)
print('theta=%.3f L=%d max |frac shift| = %.3f' % (a.theta, L, max(abs(f) for f in frac)))
chk('E1b fractional shifts present (non-integer translation tested)', max(abs(f) for f in frac) > 0.05)
chk('E1c U_a real (k -> -k conjugation, odd L)', maximag < 1e-12, 'max|Im|=%.1e' % maximag)
chk('E1d U_a orthogonal (acts identically on phi and pi -> symplectic)', maxorth < 1e-12, 'err=%.1e' % maxorth)
chk('E1e U_a commutes with the Gaussian operator (vacuum preserved)', maxcomm < 1e-12, 'err=%.1e' % maxcomm)
chk('E1f shifted half-ring entropy = half-ring entropy', abs(s1 - s0) < 1e-8, 'S0=%.10f Sshift=%.10f' % (s0, s1))
chk('E1-CTRL1 inhomogeneous state: fractional shift changes the entropy', abs(c1 - c0) > 1e-3, 'diff=%.4f' % (c1 - c0))
chk('E1-CTRL2 orthogonal map not commuting with K changes the entropy', abs(n1 - s0) > 1e-3, 'diff=%.4f' % (n1 - s0))
print('SUMMARY: %d failure(s)' % len(fails))
