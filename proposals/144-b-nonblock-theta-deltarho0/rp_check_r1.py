"""Item 144 r1: reflection positivity of the flat massless covariance C(y,y')=1/|y-y'|^2 (R^4, up to a constant)
for the hyperplane reflection P: x2->-x2 versus the rotation by pi in the (x2,x4) plane, Q=P*P4.
Run: python proposals/144-b-nonblock-theta-deltarho0/rp_check_r1.py
For points y_k in x2<0, reflection positivity w.r.t. R needs M_jk = C(R y_j, y_k) positive semidefinite.
Expected: P gives min eigenvalue >= 0 on random point sets; Q gives a negative eigenvalue (two points)."""
import numpy as np
rng = np.random.default_rng(1)
C = lambda a, b: 1.0 / np.sum((a - b) ** 2)
P = np.diag([1, -1, 1, 1.0]); Q = np.diag([1, -1, 1, -1.0])
def M(R, pts): return np.array([[C(R @ a, b) for b in pts] for a in pts])
worstP = min(np.linalg.eigvalsh(0.5 * (M(P, p) + M(P, p).T)).min()
             for p in [np.column_stack([rng.normal(size=8), -rng.uniform(0.2, 2, 8), rng.normal(size=8), rng.normal(size=8)]) for _ in range(200)])
print('P: min eigenvalue over 200 random 8-point sets = %.3e (>= -1e-12 expected)' % worstP)
for a in (0.5, 1.0, 2.0):
    pts = [np.array([0, -1, 0, a]), np.array([0, -1, 0, -a])]
    ev = np.linalg.eigvalsh(M(Q, pts))
    print('Q: two points x4=+-%.1f: eigenvalues %s (negative => not reflection positive)' % (a, np.array2string(ev, precision=4)))
print('RESULT', 'PASS' if worstP > -1e-12 and np.linalg.eigvalsh(M(Q, [np.array([0, -1, 0, 1.0]), np.array([0, -1, 0, -1.0])])).min() < 0 else 'FAIL')
