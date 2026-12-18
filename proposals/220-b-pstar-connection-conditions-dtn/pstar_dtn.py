"""Item 220 r1 (B.nonblock-h2-pstar-recompute-connection-conditions-dtn): the first-order
Dirichlet-to-Neumann (DtN) comparison of the two half-spaces in the connection sector, recomputed
for the pairing P_* in place of P.  Run from the repo root:
    python proposals/220-b-pstar-connection-conditions-dtn/pstar_dtn.py   (sympy, exact; ~1-3 min)

Setting and machinery are exactly those of item 146 (proposals/146-b-h4-psi-dtn/dtn_r1.py, pinned
sha1 0dfd521dd044dc23f9da23917962dba0ecb8735d): Poisson limit, Gaussian order, alpha=1, constant block
Theta-bar (Theta^12=t1, Theta^34=t2), omega = omega-bar + eps d(varpi), varpi rotation invariant, first
order in eps; slice x2=0, halves H- = {x2<0} (tau=+1), H+ = {x2>0} (tau=-1); Lagrangian
    L_v = 1/2 G^{ab} d_a a^m d_b a^m + (c/2) a^n N^b_{nm} d_b a^m,  N^b_{nm} = Theta^{ab} d_a Theta^{nm},
with c kept as a parameter (c = -2, c = 1 run).  The half-space on-shell action at first order has the
exact normal form delta Q(f,g) = int dk fhat(k)_m sum_beta C_beta^{mn}(k) (d^beta ghat_n)(-k); two such
forms agree for all data iff all C_beta agree.

The only change is the reflection used in the comparison.  Item 146 compared
    OS:    Q_+(f,g) = Q_-(P f, P g)     (flip factor P4[m] P4[n], P4 = diag(1,-1,1,1))
    plain: Q_+(f,g) = Q_-(f,g)          (no flip)
Here we add the P_* comparison
    OS_*:  Q_+(f,g) = Q_*(f,g),  P_* acting on the data by L4 = diag(-1,1,1,1),
i.e. the same normal-form difference with flip factor L4[m] L4[n].  The chart reflection (the half-space
structure, tau = +/-1) is the same for P and P_*; only the fibre index map on the boundary data changes.

Directions recomputed (the item-146 recorded families):
  constant rescaling (the full-P direction, d(varpi) constant, drho = 0);
  simplest metric-only direction (A = a x3, C = (t1/t2) a x4, B4 = -(t1/t2) a x3^2, d(varpi) linear,
  drho = 0; item 146 D3: D_OS != 0 but D_plain = 0).

Checks:
 E0  zeroth order: Q_+ = Q_- o P = Q_- o P_* = Q_- (the zeroth-order kernel is invariant under both
     index maps, so all three comparisons hold trivially); normalisation K t1^2/2.
 E1  constant rescaling: connection D_OS = 0 (P) [item 146 D3 control] AND D_OS* = 0 (P_*): the full-P
     direction remains P_*- DtN invariant; D_plain = 0 (both c).
 E2  simplest metric-only direction: D_OS != 0 (P) and D_plain = 0 (item 146 D3 control); the P_*
     comparison D_OS* is computed and reported (zero or not) for c = -2 and c = 1.
"""
import sympy as sp, itertools
from math import comb

I = sp.I
x1, x2, x3, x4 = X = sp.symbols('x1 x2 x3 x4', real=True)
q1, q3, q4 = QV = sp.symbols('q1 q3 q4', real=True)
P4 = [1, -1, 1, 1]        # P  index map  diag(1,-1,1,1)
L4 = [-1, 1, 1, 1]        # P_* index map diag(-1,1,1,1)
ok = True


def report(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name, flush=True)
    ok = ok and bool(cond)


def blockTh(t1, t2):
    T = sp.zeros(4)
    T[0, 1] = t1; T[1, 0] = -t1; T[2, 3] = t2; T[3, 2] = -t2
    return T


def first_order(t1, t2, varpi):
    Thb = blockTh(t1, t2); omb = Thb.inv()
    dal = sp.Matrix(4, 4, lambda i, j: sp.expand(sp.diff(varpi[j], X[i]) - sp.diff(varpi[i], X[j])))
    Th1 = (-(Thb * dal * Thb)).applyfunc(sp.expand)
    drho = sp.expand(omb[0, 1] * dal[2, 3] + omb[2, 3] * dal[0, 1])
    dG = (Th1.T * Thb + Thb.T * Th1).applyfunc(sp.expand)
    N = [[[sp.expand(sum(Thb[a, cc] * sp.diff(Th1[n, m], X[a]) for a in range(4))) for m in range(4)]
          for n in range(4)] for cc in range(4)]
    return Thb, dal, Th1, drho, dG, N


def varpi_from(A, C, B3, B4):
    return [-A * x2 + C * x1, A * x1 + C * x2, B3, B4]


def Kfun(v, r2):
    return sp.sqrt(v[0] ** 2 + r2 * (v[1] ** 2 + v[2] ** 2))


def dvec(kv, Kv, tau):
    return [I * kv[0], tau * Kv, I * kv[1], I * kv[2]]


def normal_form(Cmat, Dmat, nf, t1, t2, kpt, tau):
    """Item 146 normal_form, verbatim.  Returns {(beta, m, n): exact number} for the half-space tau."""
    r2 = (sp.nsimplify(t2) / sp.nsimplify(t1)) ** 2
    kv = [sp.nsimplify(c) for c in kpt]
    Kk = sp.nsimplify(sp.sqrt(kv[0] ** 2 + r2 * (kv[1] ** 2 + kv[2] ** 2)))
    Kq = Kfun(QV, r2)
    dk = dvec(kv, Kk, tau); dq = dvec(QV, Kq, tau)
    lam = Kk + Kq
    out = {}
    for m in range(nf):
        for n in range(nf):
            expr = 0
            for a in range(4):
                for b in range(4):
                    if Cmat[a][b][m][n] != 0:
                        expr += sp.Rational(1, 2) * Cmat[a][b][m][n] * dk[a] * dq[b]
                    if Cmat[a][b][n][m] != 0:
                        expr += sp.Rational(1, 2) * Cmat[a][b][n][m] * dq[a] * dk[b]
            for b in range(4):
                if Dmat is not None:
                    if Dmat[b][m][n] != 0:
                        expr += sp.Rational(1, 2) * Dmat[b][m][n] * dq[b]
                    if Dmat[b][n][m] != 0:
                        expr += sp.Rational(1, 2) * Dmat[b][n][m] * dk[b]
            expr = sp.expand(expr)
            if expr == 0:
                continue
            poly = sp.Poly(expr, *X)
            for mono, cf in poly.terms():
                al = (mono[0], mono[2], mono[3]); ms = mono[1]
                Jm = (sp.factorial(ms) / lam ** (ms + 1)) * ((-1) ** ms if tau == 1 else 1)
                base = cf * Jm
                for be in itertools.product(*[range(a_ + 1) for a_ in al]):
                    bin_ = comb(al[0], be[0]) * comb(al[1], be[1]) * comb(al[2], be[2])
                    der = base
                    for j in range(3):
                        if al[j] - be[j] > 0:
                            der = sp.diff(der, QV[j], al[j] - be[j])
                    val = bin_ * I ** sum(al) * der.subs({QV[0]: -kv[0], QV[1]: -kv[1], QV[2]: -kv[2]})
                    key = (be, m, n)
                    out[key] = sp.nsimplify(sp.expand(out.get(key, 0) + val))
    return {k_: v for k_, v in out.items() if sp.simplify(v) != 0}


def diff_forms_flip(Fp, Fm, nf, flipvec):
    """Item 146 diff_forms with the flip vector parametrised: s = flipvec[m] flipvec[n] when flipvec is
    given and nf == 4 (an index-map comparison), else s = 1 (the plain comparison)."""
    keys = set(Fp) | set(Fm)
    res = {}
    for key in keys:
        be, m, n = key
        s = (flipvec[m] * flipvec[n]) if (flipvec is not None and nf == 4) else 1
        d = sp.simplify(Fp.get(key, 0) - s * Fm.get(key, 0))
        if d != 0:
            res[key] = d
    return res


def conn_L(dG, N, c):
    C = [[[[sp.Rational(1, 2) * dG[a, b] * (1 if m == n else 0) for n in range(4)] for m in range(4)]
          for b in range(4)] for a in range(4)]
    D = [[[sp.Rational(c, 1) / 2 * N[b][m][n] for n in range(4)] for m in range(4)] for b in range(4)]
    return C, D


def zeroC(nf):
    return [[[[0] * nf for _ in range(nf)] for _ in range(4)] for _ in range(4)]


KPTS = {(1, 3): [(4, 1, 0), (7, 2, 2)], (1, 1): [(1, 2, 2), (2, 3, 6)]}


def constant_rescale(t1, t2):
    t1 = sp.nsimplify(t1); t2 = sp.nsimplify(t2)
    return varpi_from(-t2 / (2 * t1), 0, 0, x3)


def simplest(t1, t2, a=1):
    t1 = sp.nsimplify(t1); t2 = sp.nsimplify(t2)
    return varpi_from(a * x3, t1 / t2 * a * x4, 0, -t1 / t2 * a * x3 ** 2)


# ---------------- E0: zeroth order invariant under both index maps ----------------
for (t1, t2), pts in KPTS.items():
    Gb = (blockTh(t1, t2).T * blockTh(t1, t2))
    C0 = [[[[sp.Rational(1, 2) * Gb[a, b] * (1 if m == n else 0) for n in range(4)] for m in range(4)]
           for b in range(4)] for a in range(4)]
    for kp in pts:
        Fm = normal_form(C0, None, 4, t1, t2, kp, 1); Fp = normal_form(C0, None, 4, t1, t2, kp, -1)
        r2 = (sp.nsimplify(t2) / sp.nsimplify(t1)) ** 2
        Kk = sp.sqrt(sp.nsimplify(kp[0]) ** 2 + r2 * (kp[1] ** 2 + kp[2] ** 2))
        norm = all(sp.simplify(Fm.get(((0, 0, 0), m, m), 0) - sp.nsimplify(t1) ** 2 * Kk / 2) == 0 for m in range(4))
        # zeroth-order kernel is diagonal in (m,n) with equal entries, so P and P_* flips agree with no flip
        report('E0 (t1,t2)=(%s,%s) k=%s zeroth order: Q_+ = Q_- o P = Q_- o P_* = Q_-, diag K t1^2/2'
               % (t1, t2, kp),
               not diff_forms_flip(Fp, Fm, 4, P4) and not diff_forms_flip(Fp, Fm, 4, L4)
               and not diff_forms_flip(Fp, Fm, 4, None) and norm and len(Fm) == 4)

# ---------------- E1 / E2: connection sector, P vs P_* vs plain ----------------
summary = {}
for (t1, t2), pts in KPTS.items():
    fams = [('constant rescaling (full P)', constant_rescale(t1, t2)),
            ('simplest metric-only', simplest(t1, t2))]
    for name, vp in fams:
        Thb, dal, Th1, drho, dG, N = first_order(t1, t2, vp)
        report('class (t1,t2)=(%s,%s) %s: drho = 0' % (t1, t2, name), sp.expand(drho) == 0)
        per_c = {}
        for c in (-2, 1):
            Cv, Dv = conn_L(dG, N, c)
            Dos, Dps, Dpl = [], [], []
            for kp in pts:
                Fm = normal_form(Cv, Dv, 4, t1, t2, kp, 1); Fp = normal_form(Cv, Dv, 4, t1, t2, kp, -1)
                Dos.append(diff_forms_flip(Fp, Fm, 4, P4))
                Dps.append(diff_forms_flip(Fp, Fm, 4, L4))
                Dpl.append(diff_forms_flip(Fp, Fm, 4, None))
            per_c[c] = (Dos, Dps, Dpl)
        os_zero = all(not d for c in (-2, 1) for d in per_c[c][0])
        ops_zero = all(not d for c in (-2, 1) for d in per_c[c][1])
        pl_zero = all(not d for c in (-2, 1) for d in per_c[c][2])
        summary[(t1, t2, name)] = (os_zero, ops_zero, pl_zero)
        tag = '(t1,t2)=(%s,%s) %s' % (t1, t2, name)
        if name.startswith('constant'):
            report('E1 %s: D_OS = 0 (P, control item-146 D3) and D_OS* = 0 (P_*) for c=-2,1' % tag,
                   os_zero and ops_zero)
            report('E1 %s: D_plain = 0 for c=-2,1' % tag, pl_zero)
        else:
            report('E2 %s: D_OS != 0 (P) and D_plain = 0 for c=-2,1 (control item-146 D3)' % tag,
                   all(bool(d) for c in (-2, 1) for d in per_c[c][0]) and pl_zero)
            report('E2 %s: D_OS* != 0 (P_*) for c=-2,1' % tag, not ops_zero)
            print('      E2 %s: P_* comparison D_OS* zero for c=-2,1? %s' % (tag, ops_zero))
            for c in (-2, 1):
                nz = per_c[c][1]
                if nz and any(nz):
                    ex = [d for d in nz if d][0]
                    k0 = sorted(ex, key=str)[0]
                    print('         sample D_OS*(c=%s) entry (beta,m,n)=%s : %s' % (c, str(k0), ex[k0]))

print('--- summary (OS-zero, OS*-zero, plain-zero) ---')
for k_, v in summary.items():
    print('   ', k_, v)
print('ALL PASS' if ok else 'SOME FAIL')