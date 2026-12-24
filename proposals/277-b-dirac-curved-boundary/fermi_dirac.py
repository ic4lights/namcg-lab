r"""Proposal 277: the flat Dirac operator in Fermi coordinates about a curved closed surface Sigma in a hyperplane Pi of R^4.

Run from the repository root:  python proposals/277-b-dirac-curved-boundary/fermi_dirac.py

Surface of revolution in Pi = {x0 = 0} = R^3 (arclength t, angle p): Y = (rho(t) cos p, rho(t) sin p, z(t)),
rho' = cos(beta), z' = sin(beta); principal curvatures beta'(t) (meridian) and sin(beta)/rho (parallel).  The profile
is arbitrary: beta', beta'', beta''' and rho are independent symbols b1, b2, b3, r; beta and p enter through the
rational parameters v = tan(beta/4), w = tan(p/4), and d/dt = b1 (1+v^2)/4 d/dv + b2 d/db1 + b3 d/db2 + cos(beta) d/dr,
d/dp = (1+w^2)/4 d/dw; zero tests are exact rational cancellations.  This covers non-umbilic surfaces.
Fermi chart: x0 = u1, (x1,x2,x3) = Y + u2*nu.  Adapted frame (e_perp, nu, e_t, e_p); spinors rotated by the spin lift S
of the frame rotation; half-density J^{1/2} relative to dA_h d^2u, dA_h = rho dt dp.  Checks (exact, sympy):
  F0 Clifford relations; F1 the Jacobian is R diag(1, 1, f_t, f_p) and the spin lift satisfies S^{-1} Gamma^A S = R_AB gamma^B;
  F2 the normal block of the conjugated operator L' is exactly gamma^1 d_u1 + gamma^2 d_u2 (no shear, no u-dependence);
  F3 tangential coefficients gamma^3/(1 - u2 k_t) d_t and gamma^4/(rho (1 - u2 k_p)) d_p, J = (1 - u2 k_t)(1 - u2 k_p);
  F4 L' is formally skew on L^2(rho dt dp du1 du2): B + B^dag = d_mu C^mu + (d_mu ln rho) C^mu (exact);
  F5 the order-zero part has no gamma^2 (mean-curvature) term and only odd Clifford degree;
  F6 L' does not depend on u1; W = L' - L'|_{u2=0} has no normal derivative and all coefficients vanish at u2 = 0;
  F7 every tangential/order-zero coefficient matrix commutes with gamma^1 gamma^2 (lift of the rotation by pi of the
     normal plane): the part of W odd in u2 is odd under T, the even part is O(u2^2);
  F8 round sphere: W = (f - 1) x (tangential part at u2 = 0), f = 1/(1 - u2 k), exactly; relative-bound function.
Teeth (must fire): half-density exponent 1/4 breaks F4; dropping the spin connection breaks F4; a sheared normal
coordinate u2 -> (1+sigma) u2 breaks F2.
"""
import itertools
import sys
import sympy as sp

def say(*a):
    print(*a); sys.stdout.flush()

I = sp.I
s0 = sp.eye(2); s1 = sp.Matrix([[0, 1], [1, 0]]); s2 = sp.Matrix([[0, -I], [I, 0]]); s3 = sp.Matrix([[1, 0], [0, -1]])
kron = sp.kronecker_product
g = [kron(s1, s0), kron(s2, s0), kron(s3, s1), kron(s3, s2)]      # gamma^1..4
G = [g[0], g[2], g[3], g[1]]                                         # Cartesian Gamma^{x0,x1,x2,x3}
for a in range(4):
    for b in range(4):
        assert G[a] * G[b] + G[b] * G[a] == 2 * (1 if a == b else 0) * sp.eye(4)
say('PASS F0 Clifford relations')

u1, u2, t, p, sig, ell = sp.symbols('u1 u2 t p sigma ell', real=True)
b1, b2, b3, r, w, v = sp.symbols('b1 b2 b3 r w v', real=True)
# rational parametrisation: w = tan(p/4), v = tan(beta/4); half angles c2/s2, full angles C/S are rational
def ch(x): return (1 - x**2) / (1 + x**2)
def sh(x): return 2 * x / (1 + x**2)
cP2, sP2, cB2, sB2 = ch(w), sh(w), ch(v), sh(v)          # cos, sin of p/2 and beta/2
cosp, sinp = cP2**2 - sP2**2, 2 * sP2 * cP2
cosb, sinb = cB2**2 - sB2**2, 2 * sB2 * cB2

def Dt(e):
    return b1 * (1 + v**2) / 4 * sp.diff(e, v) + b2 * sp.diff(e, b1) + b3 * sp.diff(e, b2) + cosb * sp.diff(e, r)
def Dp(e):
    return (1 + w**2) / 4 * sp.diff(e, w)
def Dq(e, m):
    return [lambda x: sp.diff(x, u1), lambda x: sp.diff(x, u2), Dt, Dp][m](e)
def simp(M):
    return M.applyfunc(lambda e: sp.factor(sp.cancel(sp.together(e))))
def is_zero(M):
    return all(sp.cancel(sp.together(e)) == 0 for e in M)

Y = sp.Matrix([r * cosp, r * sinp, sp.Symbol('z')])          # z enters only through z' = sin(beta)
et = sp.Matrix([cosb * cosp, cosb * sinp, sinb])
ep = sp.Matrix([-sinp, cosp, 0])
nu = sp.Matrix([-sinb * cosp, -sinb * sinp, cosb])
dY_t = sp.Matrix([cosb * cosp, cosb * sinp, sinb])  # (rho', z') = (cos beta, sin beta)
assert is_zero(dY_t - et) and is_zero(sp.Matrix([et.dot(nu), ep.dot(nu), nu.dot(nu) - 1, et.dot(et) - 1, et.dot(ep)]))

Rz = sp.Matrix([[1, 0, 0, 0], [0, cosp, -sinp, 0], [0, sinp, cosp, 0], [0, 0, 0, 1]])
Rb = sp.Matrix([[1, 0, 0, 0], [0, cosb, 0, -sinb], [0, 0, 1, 0], [0, sinb, 0, cosb]])
R0 = sp.zeros(4); R0[0, 0] = 1; R0[3, 1] = 1; R0[1, 2] = 1; R0[2, 3] = 1
R = simp(Rz * Rb * R0)
cols = [sp.Matrix([1, 0, 0, 0]), sp.Matrix([0, *nu]), sp.Matrix([0, *et]), sp.Matrix([0, *ep])]
for Bi in range(4):
    assert is_zero(R[:, Bi] - cols[Bi])
assert sp.cancel(R.det() - 1) == 0
found = []
for ez, eb in itertools.product((1, -1), repeat=2):
    Sz = cP2 * sp.eye(4) + ez * sP2 * G[1] * G[2]
    Sb = cB2 * sp.eye(4) + eb * sB2 * G[1] * G[3]
    S = Sz * Sb
    Si = (cB2 * sp.eye(4) - eb * sB2 * G[1] * G[3]) * (cP2 * sp.eye(4) - ez * sP2 * G[1] * G[2])
    assert is_zero(S * Si - sp.eye(4))
    if all(is_zero(Si * G[A] * S - sum((R[A, Bi] * g[Bi] for Bi in range(4)), sp.zeros(4))) for A in range(4)):
        found.append((ez, eb, S, Si))
assert len(found) == 1, len(found)
ez, eb, S, Si = found[0]
say('   spin lift generator signs (p, beta):', ez, eb, '(the other three sign choices fail: CTRL-FIRED lift)')
say('PASS F1a frame columns (e_perp, nu, e_t, e_p), det R = 1, spin lift S^{-1} Gamma^A S = R_AB gamma^B')

def build(normal_scale=1, hd=sp.Rational(1, 2), spin_conn=True):
    X = sp.Matrix([u1, *(Y + normal_scale * u2 * nu)])
    # Jacobian columns d X / d q^m, with d/dt by the chain rule (z' = sin b0)
    Jac = sp.zeros(4, 4)
    for A in range(4):
        Jac[A, 0] = sp.diff(X[A], u1); Jac[A, 1] = sp.diff(X[A], u2); Jac[A, 3] = Dp(X[A])
        xt = Dt(X[A]) if A != 3 else sinb + normal_scale * u2 * Dt(nu[2])
        Jac[A, 2] = xt
    Jac = simp(Jac)
    # candidate inverse from the frame: M = diag(1/(d_m X . E_m)) R^T, verified exactly
    dg = [sp.factor(sp.cancel(sum(Jac[A, m] * R[A, m] for A in range(4)))) for m in range(4)]
    Mc = sp.diag(*[1 / d for d in dg]) * R.T
    ok_inv = is_zero(Jac * Mc - sp.eye(4))
    assert ok_inv
    detJ = sp.factor(dg[0] * dg[1] * dg[2] * dg[3])
    C = [sp.zeros(4) for _ in range(4)]
    B0 = sp.zeros(4)
    for A in range(4):
        conj = sum((R[A, Bi] * g[Bi] for Bi in range(4)), sp.zeros(4))   # = S^{-1} Gamma^A S (F1a)
        for m in range(4):
            C[m] += conj * Mc[m, A]
        if spin_conn:
            dS = sum((Mc[m, A] * Dq(S, m) for m in range(4)), sp.zeros(4))
            B0 += Si * G[A] * dS
    C = [simp(c) for c in C]
    Jr = sp.factor(detJ / r)
    B = simp(B0 - hd * sum((C[m] * (Dq(Jr, m) / Jr) for m in range(4)), sp.zeros(4)))
    return C, B, Jr, ok_inv, dg

C, B, Jr, ok_inv, dg = build()
assert ok_inv
say('PASS F1b Jacobian = R diag(1, 1, f_t, f_p) (inverse verified exactly); diag =', dg)

assert is_zero(C[0] - g[0]) and is_zero(C[1] - g[1])
say("PASS F2 normal block of L' is exactly gamma^1 d_u1 + gamma^2 d_u2 (u-independent, no shear)")

kt = b1; kp = sinb / r
sg = None
for s_ in (1, -1):
    if is_zero(C[2] - g[2] / (1 - s_ * u2 * kt)) and is_zero(C[3] - g[3] / (r * (1 - s_ * u2 * kp))):
        sg = s_
assert sg is not None
assert sp.cancel(Jr - (1 - sg * u2 * kt) * (1 - sg * u2 * kp)) == 0
say("PASS F3 C^t = gamma^3/(1 %s u2 k_t), C^p = gamma^4/(rho(1 %s u2 k_p)), J = (1 %s u2 k_t)(1 %s u2 k_p); k_t = beta', k_p = sin(beta)/rho"
    % (('-',) * 4 if sg == 1 else ('+',) * 4))

def skew_defect(C, B):
    lhs = B + B.H
    rhs = sum((Dq(C[k], k) + (Dq(r, k) / r) * C[k] for k in range(4)), sp.zeros(4))
    for k in range(4):
        assert is_zero(C[k] - C[k].H)
    return simp(lhs - rhs)
assert skew_defect(C, B) == sp.zeros(4)
say("PASS F4 L' formally skew on L^2(rho dt dp du1 du2) (exact)")

basis = {}
for rr in range(5):
    for idx in itertools.combinations(range(4), rr):
        Mx = sp.eye(4)
        for i_ in idx:
            Mx = Mx * g[i_]
        basis[idx] = Mx
def cliff(Mx):
    out = {}
    for idx, Bm in basis.items():
        c = sp.factor(sp.cancel((Bm.H * Mx).trace() / 4))
        if c != 0:
            out[idx] = c
    assert is_zero(sum((out[k] * basis[k] for k in out), sp.zeros(4)) - Mx)
    return out
cB = cliff(B)
say("order-zero part of L' in the Clifford basis (0..3 = gamma^1..4):")
for k_, v_ in cB.items():
    say('   ', k_, v_)
assert (1,) not in cB and all(len(k_) % 2 == 1 for k_ in cB)
say('PASS F5 no gamma^2 (mean-curvature) term; only odd Clifford degree')

for k in range(4):
    assert sp.diff(C[k], u1) == sp.zeros(4)
assert sp.diff(B, u1) == sp.zeros(4)
WC = [simp(C[k] - C[k].subs(u2, 0)) for k in range(4)]
WB = simp(B - B.subs(u2, 0))
assert WC[0] == sp.zeros(4) and WC[1] == sp.zeros(4)
for Mx in WC + [WB]:
    assert is_zero(Mx.subs(u2, 0))
say("PASS F6 L' independent of u1; W has no normal derivative; all coefficients of W vanish at u2 = 0")
# F9 the displayed form of W: B = sum_{m tangential} C^m (omega^int_m - (1/2) d_m ln J), where omega_m = S^{-1} d_m S
# splits into its gamma^3 gamma^4 part (intrinsic spin connection of Sigma) and the rest (extrinsic), and the
# extrinsic part cancels the normal half-density term: sum_m C^m omega^ext_m - (1/2) C^{u2} d_{u2} ln J = 0
bv = basis[(2, 3)]
def split(Om):
    cint = sp.cancel((bv.H * Om).trace() / 4)
    return cint * bv, Om - cint * bv
tot_ext = -sp.Rational(1, 2) * C[1] * (Dq(Jr, 1) / Jr)
pred = sp.zeros(4)
for m in (2, 3):
    om = Si * Dq(S, m)
    assert sp.diff(om, u2) == sp.zeros(4)
    oi, oe = split(om)
    tot_ext += C[m] * oe
    pred += C[m] * (oi - sp.Rational(1, 2) * (Dq(Jr, m) / Jr) * sp.eye(4))
assert is_zero(tot_ext)
assert is_zero(B - pred)
say('PASS F9 B = sum_tangential C^m(u) (omega^int_m - (1/2) d_m ln J), omega^int u-independent; the extrinsic spin')
say('        connection cancels -(1/2) gamma^2 d_u2 ln J exactly; so W = gamma^a[(1-u2 k)^{-1} - 1] nabla - (1/2) gamma^a (1-u2 k)^{-1} d ln J')
cWB = cliff(WB)
say('   order-zero part of W:', {k_: sp.factor(v_) for k_, v_ in cWB.items()})

Tm = g[0] * g[1]; Tmi = Tm.inv()
for Mx in [C[2], C[3], B, WC[2], WC[3], WB]:
    assert is_zero(Tm * Mx * Tmi - Mx)
assert Tm * g[0] * Tmi == -g[0] and Tm * g[1] * Tmi == -g[1]
say('PASS F7 tangential and order-zero coefficient matrices commute with gamma^1 gamma^2, gamma^{1,2} anticommute')
nz = [e for e in WC[2] if sp.cancel(e) != 0][0]
wt = sp.series(sp.cancel(nz), u2, 0, 4).removeO()
say('   W_t entry series in u2 (odd powers T-odd, even powers O(u2^2)):', sp.factor(wt))

# F8 round sphere: beta = t/ell, rho = ell sin(t/ell): b0 = t/ell, b1 = 1/ell, b2 = b3 = 0, r = ell sin(b0)
sph = {b1: 1 / ell, b2: 0, b3: 0}
def on_sph(M):
    return M.subs(sph).subs(r, ell * sinb).applyfunc(lambda e: sp.factor(sp.cancel(e)))
Cs = [on_sph(c) for c in C]; Bs = on_sph(B)
f = 1 / (1 - sg * u2 / ell)
for Mx in (Cs[2], Cs[3], Bs):
    assert is_zero(Mx - f * Mx.subs(u2, 0))
say("PASS F8 sphere: L' = K_N + f(u2) L'_tan|_{u2=0}, f =", f, '; W = (f - 1) x tangential part, no other term')
kap, dl = sp.symbols('kappa delta', positive=True)
assert sp.simplify(1 / (1 - kap * dl) - 1 - kap * dl / (1 - kap * dl)) == 0
say('PASS F8b sup_{|u|<delta}|f - 1| = kappa delta/(1 - kappa delta) < 1 iff kappa delta < 1/2:',
    sp.solve(sp.Eq(kap * dl / (1 - kap * dl), 1), dl))

C_, B_, *_ = build(hd=sp.Rational(1, 4))
assert skew_defect(C_, B_) != sp.zeros(4)
say('CTRL-FIRED F4 half-density exponent 1/4: not skew')
C_, B_, *_ = build(spin_conn=False)
assert skew_defect(C_, B_) != sp.zeros(4)
say('CTRL-FIRED F4 without the spin connection: not skew')
C_, B_, *_ = build(normal_scale=(1 + sig))
assert not is_zero(C_[1] - g[1])
say('CTRL-FIRED F2 sheared normal coordinate u2 -> (1+sigma) u2: C^{u2} =', sp.factor(sp.cancel((g[1].H * C_[1]).trace() / 4)), 'x gamma^2, not gamma^2')
say('ALL PASS')
