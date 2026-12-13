# -*- coding: utf-8 -*-
"""Verification for proposal 206 r2: the r1 mathematics plus the four reworded clauses.

 V0  re-runs verify206_r1.py unchanged (same arguments) and requires its PASS line.
 V6  T'_s (finite-dimensional analogue, g(0)=0): with g(x)=gamma*x the map
     t -> T'_s(X+tf) is affine with linear part f + s*gamma*<u,f_2u>*delta; for a
     nonlinear g (sdelta != 0) it is not affine; the scalar (trace) part of the
     linear part is V-dependent for s*gamma*delta != 0, for EVERY U, because
     Ad W fixes the identity; for s*gamma*delta = 0 the map is the identity and
     covariant (the degenerate cases the r2 qualifiers exclude).
 V7  Tr(C_p C_q) is real for C_p = [a_l, a_m], a_l Hermitian, and
     S_4[b] = S_4[a] for b_l = U a_l U^* with U unitary AND antiunitary.
     Teeth: non-Hermitian a_l give complex traces and the antiunitary
     equality fails.
 V8  the r2 F1/F2 sentences equal the review-r1 corrected snippet byte for byte;
     backslash count 434 -> 459 (= +3 F1, +15 F2, 0 F3a, +7 F3b).
Usage: python -B verify206_r2.py [n_list] [seed_list]
"""
import os
import re
import subprocess
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ARGS = sys.argv[1:]
NS = [int(x) for x in ARGS[0].split(',')] if ARGS else [3, 4, 5]
SEEDS = [int(x) for x in ARGS[1].split(',')] if len(ARGS) > 1 else [1, 2]
FAIL = []


def check(cond, tag):
    print(('PASS ' if cond else 'FAIL ') + tag)
    if not cond:
        FAIL.append(tag)


def rherm(rng, n):
    A = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    return (A + A.conj().T) / 2


def runitary(rng, n):
    Q, R = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
    return Q * (np.diag(R) / abs(np.diag(R)))


# ---- V0
r = subprocess.run([sys.executable, '-B', os.path.join(HERE, 'verify206_r1.py')] + ARGS,
                   capture_output=True, text=True, timeout=280)
nfail = r.stdout.count('\nFAIL ') + r.stdout.startswith('FAIL ')
check(r.returncode == 0 and 'VERIFY206-R1 PASS' in r.stdout and nfail == 0,
      'V0 verify206_r1 %s: PASS line present, %d FAIL lines' % (ARGS or 'default', nfail))

# ---- V6  T'_s affinity and covariance of the linear part
def tprime(Y, X, u, s, g, d):
    phi = g(np.real(u.conj() @ (Y[2] - X[2]) @ u))
    return [Y[k] + s * phi * d[k] * np.eye(len(u)) for k in range(4)]


for n in NS:
    for seed in SEEDS:
        rng = np.random.default_rng(seed)
        X = [rherm(rng, n) for _ in range(4)]
        f = [rherm(rng, n) for _ in range(4)]
        u = rng.normal(size=n) + 1j * rng.normal(size=n); u /= np.linalg.norm(u)
        d = [rng.normal(), rng.normal(), 0.0, 0.0]
        V = runitary(rng, n)
        for s, gam, dd, tag in [(0.8, 1.7, d, 'generic'), (0.8, 0.0, d, 'gamma=0'),
                                (0.0, 1.7, d, 's=0'), (0.8, 1.7, [0.0] * 4, 'delta=0')]:
            g = (lambda x, c=gam: c * x)
            h = lambda t: [a - b for a, b in zip(tprime([x + t * y for x, y in zip(X, f)], X, u, s, g, dd), X)]
            sd = max(np.abs(h(1.4)[k] - 2 * h(0.7)[k] + h(0.0)[k]).max() for k in range(4))
            Lf = [f[k] + s * gam * np.real(u.conj() @ f[2] @ u) * dd[k] * np.eye(n) for k in range(4)]
            lin = max(np.abs(h(0.7)[k] / 0.7 - Lf[k]).max() for k in range(4))
            check(sd < 1e-10 and lin < 1e-10, "V6 n=%d seed=%d %s: g=gamma x affine, linear part f+s*gamma<u,f2u>delta (err %.1e)" % (n, seed, tag, lin))
            Vf = [V @ x @ V.conj().T for x in f]
            LVf0 = Vf[0] + s * gam * np.real(u.conj() @ Vf[2] @ u) * dd[0] * np.eye(n)
            # for ANY U: Tr(W L(f)_0 W^*) = Tr L(f)_0, so the trace mismatch is U-independent
            mism = abs(np.trace(LVf0) - np.trace(Lf[0]) - (np.trace(Vf[0]) - np.trace(f[0])))
            if tag == 'generic':
                check(mism > 1e-3, 'V6 n=%d seed=%d generic: scalar part V-dependent for every U (|mismatch| %.2e)' % (n, seed, mism))
            else:
                cov = max(np.abs((Vf[k] + s * gam * np.real(u.conj() @ Vf[2] @ u) * dd[k] * np.eye(n)) - V @ Lf[k] @ V.conj().T).max() for k in range(4))
                check(mism < 1e-10 and cov < 1e-10, 'V6-DEGENERATE n=%d seed=%d %s: map is the identity and covariant with U=1' % (n, seed, tag))
        g2 = lambda x: 1.7 * x + x ** 2
        h2 = lambda t: [a - b for a, b in zip(tprime([x + t * y for x, y in zip(X, f)], X, u, 0.8, g2, d), X)]
        sd2 = max(np.abs(h2(1.4)[k] - 2 * h2(0.7)[k] + h2(0.0)[k]).max() for k in range(4))
        check(sd2 > 1e-3, 'V6-TEETH n=%d seed=%d nonlinear g, s*delta != 0: not affine (2nd diff %.2e)' % (n, seed, sd2))

# ---- V7  reality of Tr(C_p C_q); S_4 invariance under unitary and antiunitary U
PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]


def Q(a, w):
    C = [a[l] @ a[m] - a[m] @ a[l] for l, m in PAIRS]
    return sum(w[l] * w[m] * np.trace(Cp @ Cp) for (l, m), Cp in zip(PAIRS, C)), C


for n in NS:
    for seed in SEEDS:
        rng = np.random.default_rng(100 + seed)
        a = [rherm(rng, n) for _ in range(4)]
        for w in [(-1, 1, 1, 1), (1, 1, 1, 1)]:
            q, C = Q(a, w)
            im = max(abs(np.trace(Cp @ Cq).imag) for Cp in C for Cq in C)
            U = runitary(rng, n)
            qu, _ = Q([U @ x @ U.conj().T for x in a], w)
            qa, _ = Q([U @ x.conj() @ U.conj().T for x in a], w)
            check(im < 1e-9 and abs(qu - q) < 1e-9 * (1 + abs(q)) and abs(qa - q) < 1e-9 * (1 + abs(q)),
                  'V7 n=%d seed=%d w=%s: Tr(CpCq) real (max Im %.1e); S4 unitary- and antiunitary-invariant' % (n, seed, w, im))
        z = [x + 0.5j * rng.normal(size=(n, n)) for x in a]   # non-Hermitian: teeth
        qz, Cz = Q(z, (-1, 1, 1, 1))
        imz = max(abs(np.trace(Cp @ Cq).imag) for Cp in Cz for Cq in Cz)
        U = runitary(rng, n)
        qza, _ = Q([U @ x.conj() @ U.conj().T for x in z], (-1, 1, 1, 1))
        check(imz > 1e-3 and abs(qza - qz) > 1e-3, 'V7-TEETH n=%d seed=%d non-Hermitian inputs: complex traces (Im %.2e), antiunitary equality fails' % (n, seed, imz))

# ---- V8  F1/F2 wording equals the review-r1 corrected snippet; backslash accounting
rev = open(os.path.join(HERE, 'review-r1.md'), encoding='utf-8').read()
snip = rev[rev.index('## Corrected snippet'):]
ticks = re.findall(r'^`(.+)`$', snip, flags=re.M)
check(len(ticks) == 4, 'V8 review snippet yields 4 backtick strings (old1,new1,old2,new2): %d' % len(ticks))
s1 = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
s2 = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()
for k, (old, new) in enumerate([(ticks[0], ticks[1]), (ticks[2], ticks[3])], 1):
    o, nw = old.encode(), new.encode()
    check(s1.count(o) == 1 and s2.count(o) == 0 and s2.count(nw) == 1 and s1.count(nw) == 0,
          'V8 finding %d: snippet old in r1 once and gone from r2; snippet new in r2 once, verbatim' % k)
check(s1.count(bytes([92])) == 434 and s2.count(bytes([92])) == 459, 'V8 backslashes 434 -> 459 (+3 F1, +15 F2, 0 F3a, +7 F3b)')
check(s2.replace(ticks[3].encode(), b'X', 1).count(ticks[3].encode()) == 0, 'V8-TEETH removing the F2 sentence makes its probe fire')

print('SUMMARY: %d failures' % len(FAIL))
print('VERIFY206-R2 PASS' if not FAIL else 'VERIFY206-R2 FAIL')
sys.exit(1 if FAIL else 0)
