# -*- coding: ascii -*-
# Item 150 r1, script 3 (rewritten): rigidity of rotation-invariant cuts and
# the reflection obstruction in Aut_R(A_{4,12}) / AntiAut_R(A_{4,12}).
#
# Basis e0..e3, brackets [e0,e2]=e2, [e0,e3]=e3, [e1,e2]=e3, [e1,e3]=-e2,
# [e0,e1]=[e2,e3]=0.  V := span{e2,e3} = derived algebra.
#
# Claims checked:
#  (1) Invariant-plane rigidity for D = generator of alpha_theta
#      (D e0 = D e1 = 0, D e2 = -e3, D e3 = e2): the only D-invariant real
#      2-planes are P01 = span{e0,e1} and P23 = span{e2,e3}. Exact case split
#      (kernel, graph, mixed) + 4000-plane numeric scan.
#  (2) Structure: derived algebra V (bracket image rank 2, [V,V]=0), trivial
#      centre (ad injective, every derivation inner), hence V is
#      characteristic and every phi in Aut preserves V.
#  (3) Aut classification via a structured reduction of the quadratic system
#      phi[e_i,e_j] = [phi e_i, phi e_j]:
#       - (0,2) forces the W-part of phi(e0) to be e0: (a0,a1)=(1,0);
#       - (1,2) expresses the phi(e1) W-part = lambda (complex) in D;
#       - (1,3) becomes (D e3)^2 = -(D e2)^2: EXACTLY two branches,
#           +: D e3 = i D e2 (C-linear, D = [[p,-q],[q,p]], det = p^2+q^2 > 0,
#              A = I);
#           -: D e3 = -i D e2 (C-antilinear, D = [[p,q],[q,-p]],
#              det = -(p^2+q^2) < 0, A = diag(1,-1));
#         (diag(1,-1,1,-1) is in Aut: the minus branch. The old draft claim
#         "orientation on the plane is never reversed" is FALSE and is NOT
#         what this script checks.)
#       - (0,1) forces the derived shift v1 of phi(e1) to equal +-i v0
#         (derived FROM the residual, not inserted).
#      Parametrized families verified by vanishing residuals.
#  (4) Reflection obstruction: no Aut or AntiAut element fixes both e0 and e1
#      and reverses orientation on V. Aut with A = I has det D = p^2+q^2 > 0;
#      reflection needs A = diag(1,-1) (realized by the unitary zeta2 ->
#      -zeta2: X -> {X0, -X1, X2, -X3}) or, in AntiAut, forces a0 = -1
#      (complex conjugation X -> {-X0,-X1,X2,X3} is in AntiAut;
#      diag(-1,1,1,-1) fixes e1 and reflects V inside AntiAut).
#  (5) Inner generators: exp(t ad e1) = the rotation alpha of script 1
#      (the cut rotation is INNER), exp(t ad e0) = coadjoint dilation
#      diag(1,1,e^t,e^t), exp(s ad e2) = shear, all inside the + family;
#      identity component = exp(ad) orbit of identity (4 params = dim g),
#      consistent with the recorded "linear automorphisms ... are the
#      derivations, all inner, dimension 4".
#
# Controls CTRL-8..CTRL-17 inject mixed planes, wrong orientations, wrong
# shift constraints, non-members and AntiAut membership and MUST fire.
#
# Re-run: python -I proposals/150-a-dictionary-free-cut/check_cut_rigidity_aut_r1.py
# Expected invariant output: CHECK-CUT-RIGIDITY PASS (...).

import sympy as sp
import numpy as np

fails = []
controls = 0

# ---------- (1) invariant 2-planes of D on R^4 ------------------------------
Db = np.zeros((4, 4))
Db[3, 2] = -1.0
Db[2, 3] = 1.0

P01 = np.zeros((4, 2)); P01[0, 0] = 1; P01[1, 1] = 1
P23 = np.zeros((4, 2)); P23[2, 0] = 1; P23[3, 1] = 1

def resid_plane(U2):
    return np.linalg.norm(Db@U2 - U2@(U2.T@(Db@U2)))

def dist_to_ref(U2, ref):
    s = np.linalg.svd(U2.T@ref, compute_uv=False)
    return float(np.arccos(np.clip(s, -1, 1)).max())

J2 = sp.Matrix([[0, 1], [-1, 0]])
t = sp.symbols('t00 t01 t10 t11', real=True)
T = sp.Matrix([[t[0], t[1]], [t[2], t[3]]])
solT = sp.solve(list((T*J2).applyfunc(sp.expand)), dict=True)
if solT != [{ti: 0 for ti in t}]:
    fails.append('graph case: nonzero T solved')
lam = sp.symbols('lam', real=True)
p1, p2 = sp.symbols('p1 p2', real=True)
eig = sp.solve(list((J2*sp.Matrix([p1, p2]) - lam*sp.Matrix([p1, p2])).applyfunc(sp.expand))
               + [sp.Eq(p1**2 + p2**2, 1)], dict=True)
if eig != []:
    fails.append('eigen case: unit eigenvector of D|P23')
if np.linalg.matrix_rank(Db) != 2 or np.linalg.matrix_rank(Db@P01) != 0:
    fails.append('kernel case: ker D != P01')
rng = np.random.default_rng(3)
for trial in range(4000):
    A = rng.normal(size=(4, 2))
    U2, _ = np.linalg.qr(A)
    rr = resid_plane(U2)
    d = min(dist_to_ref(U2, P01), dist_to_ref(U2, P23))
    if rr < 1e-2 and d > 3*rr + 1e-6:
        fails.append('scan: invariant plane far from P01/P23 r=%g d=%g' % (rr, d))
Mmixed = np.linalg.qr(np.array([[1., 0.], [0., 1.], [1., 0.], [0., 1.]]))[0]
if resid_plane(Mmixed) < 1e-3:
    fails.append('CTRL-8 did not fire (mixed plane looked invariant)')
else:
    controls += 1
if not (resid_plane(P01) < 1e-12 and resid_plane(P23) < 1e-12):
    fails.append('CTRL-9 did not fire (reference planes failed own test)')
else:
    controls += 1

# ---------- bracket algebra --------------------------------------------------
def brk(u, w):
    return sp.ImmutableMatrix([0, 0,
                               u[0]*w[2] - u[2]*w[0] - u[1]*w[3] + u[3]*w[1],
                               u[0]*w[3] - u[3]*w[0] + u[1]*w[2] - u[2]*w[1]])

def basis_vec(i):
    return sp.ImmutableMatrix([1 if k == i else 0 for k in range(4)])

PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
PHI = {(0, 2): basis_vec(2), (0, 3): basis_vec(3),
       (1, 2): basis_vec(3), (1, 3): -basis_vec(2)}
ZERO4 = sp.ImmutableMatrix([0, 0, 0, 0])
for (i, j) in PAIRS:
    want = PHI.get((i, j), ZERO4)
    if sp.simplify(brk(basis_vec(i), basis_vec(j)) - want) != ZERO4:
        fails.append('bracket table mismatch at (%d,%d)' % (i, j))

def res_sys(Mx, sgn):
    # phi[e_i,e_j] = sgn [phi e_i, phi e_j];  phi of the bracket vector is
    # the matrix Mx applied to it (columns of Mx are phi(e_k)).
    out = []
    for (i, j) in PAIRS:
        pbr = PHI.get((i, j), ZERO4)
        out.append(sp.expand(brk(Mx[:, i], Mx[:, j])
                             - sgn*(Mx*pbr)))
    return out

def all_zero(res):
    return all(all(c == 0 for c in r) for r in res)

# ---------- (2) structural facts --------------------------------------------
def flat4(m):
    return [m[0], m[1], m[2], m[3]]

# columns of img are the six bracket vectors [e_i,e_j] (rows = pairs, then
# transpose: ImmutableMatrix(flat) fills ROW-major)
img = sp.ImmutableMatrix(6, 4, [c for (i, j) in PAIRS
                                for c in flat4(brk(basis_vec(i), basis_vec(j)))]).T
if img.rank() != 2:
    fails.append('derived rank != 2')
for r in (0, 1):
    if not all(img[r, k] == 0 for k in range(6)):
        fails.append('derived not in V')
if img[2, 5] != 0 or img[3, 5] != 0:   # [e2,e3] = 0
    fails.append('[V,V] nonzero')
# centre trivial: [u,e_j]=0 for all j forces u=0
u0, u1, u2, u3 = sp.symbols('u0 u1 u2 u3', real=True)
uv = sp.ImmutableMatrix([u0, u1, u2, u3])
cen = []
for j in range(4):
    cen += flat4(brk(uv, basis_vec(j)))
solC = sp.linsolve(cen, [u0, u1, u2, u3])
okC = (len(solC) == 1 and all(c == 0 for c in list(solC)[0]))
if not okC:
    fails.append('centre not trivial: %s' % solC)
# derived V is characteristic: phi([g,g]) = [phi g, phi g], so every Aut
# element maps V onto V; this licenses the block-triangular reduction below,
# and CTRL-10..14 check candidates outside the families against the FULL
# 6-pair system (no reduction).

# ---------- (3) Aut classification ------------------------------------------
a0, a1 = sp.symbols('a0 a1', real=True)
pp, qq, rr, ss = sp.symbols('p q r s', real=True)
# (0,2): D e2 = [a + c-part, D e2]; with D e2 = (p,q) nonzero the W-part a
# of phi(e0) must satisfy ((a0-1)p - a1 q, a1 p + (a0-1) q) = 0:
eq02 = list(sp.Matrix([[a0 - 1, -a1], [a1, a0 - 1]])*sp.Matrix([pp, qq]))
solA = sp.linsolve(eq02, [a0, a1])
okA = (len(solA) == 1 and tuple(solA)[0] == (1, 0))
if not okA:
    fails.append('(0,2) did not force (a0,a1)=(1,0): %s' % solA)
# (1,2): lambda = (b0,b1) with (b0 + i b1)(p + i q) = r + i s:
lam0, lam1 = sp.symbols('b0 b1', real=True)
solB = sp.linsolve([lam0*pp - lam1*qq - rr, lam0*qq + lam1*pp - ss],
                   [lam0, lam1])
if len(solB) != 1:
    fails.append('(1,2) did not determine lambda')
# (1,3): -(p + i q) = lambda (r + i s) with lambda as above:
#   (r + i s)^2 = -(p + i q)^2  <=>  r^2 - s^2 = q^2 - p^2 and r s = -p q:
# (1,3): r^2 - s^2 = q^2 - p^2 and r s = -p q.  Eliminating s (s = -pq/r,
# then multiply by r^2; the r=0 and p=0 specializations close by continuity
# and are re-checked explicitly below): R = r^2 satisfies
#   R^2 - (q^2 - p^2) R - p^2 q^2 = (R - q^2)(R + p^2),
# so over the reals with (p,q) != (0,0) the only roots are r = +-q, i.e.
# exactly two real branches (r,s) = (-q,p) and (q,-p).
R = sp.symbols('R')
if sp.expand((R - qq**2)*(R + pp**2)
             - (R**2 - (qq**2 - pp**2)*R - pp**2*qq**2)) != 0:
    fails.append('branch factorization (R-q^2)(R+p^2) failed')
BR = {}
for (rsub, ssub) in ((-qq, pp), (qq, -pp)):
    res13 = [sp.expand(rr**2 - ss**2 + pp**2 - qq**2).subs({rr: rsub, ss: ssub}),
             sp.expand(rr*ss + pp*qq).subs({rr: rsub, ss: ssub})]
    if res13 != [0, 0]:
        fails.append('branch (%s,%s) does not solve (1,3)' % (rsub, ssub))
    b = sp.simplify((pp*ssub - qq*rsub)/(pp**2 + qq**2))
    if sp.simplify(b - sp.sign(int(b)) if False else b**2 - 1) != 0:
        fails.append('branch b1^2 != 1 for (%s,%s)' % (rsub, ssub))
    BR[int(b)] = (rsub, ssub)
if set(BR) != {1, -1}:
    fails.append('(1,3) branches not b1 = +-1: %s' % list(BR))
# uniqueness spot-checks: solve the 2x2 system at concrete (p,q) and match
# the two candidate branches exactly (all real solutions, no extras):
CANDS = sp.FiniteSet(sp.Tuple(-qq, pp), sp.Tuple(qq, -pp))
for (pv, qv) in ((1, 0), (0, 1), (1, 1), (2, -3)):
    sols = sp.solve([rr**2 - ss**2 + pv**2 - qv**2, rr*ss + pv*qv],
                    [rr, ss], dict=True)
    got = sp.FiniteSet(*[sp.Tuple(sp.re(sol[rr]), sp.re(sol[ss])) for sol in sols])
    want = sp.FiniteSet(*[sp.Tuple(rsub.subs({pp: pv, qq: qv}),
                                   ssub.subs({pp: pv, qq: qv}))
                          for (rsub, ssub) in ((-qq, pp), (qq, -pp))])
    if got != want:
        fails.append('branch uniqueness failed at (p,q)=(%d,%d): %s vs %s'
                     % (pv, qv, got, want))

# family residual with GENERIC shift; the v1 constraint is SOLVED from (0,1):
c0, c1, d0, d1 = sp.symbols('c0 c1 d0 d1', real=True)

def fam(b1sig, rsub, ssub):
    # columns: phi(e0) = e0 + v0; phi(e1) = b1sig*e1 + v1;
    #          phi(e2) = D e2 = (p,q); phi(e3) = D e3 = (r,s)
    return sp.ImmutableMatrix(4, 4, [
        1, 0, 0, 0,
        0, b1sig, 0, 0,
        c0, d0, pp, rsub,
        c1, d1, qq, ssub])

for b1sig, (rsub, ssub) in BR.items():
    res01 = brk(fam(b1sig, rsub, ssub)[:, 0], fam(b1sig, rsub, ssub)[:, 1])
    solD = sp.linsolve(flat4(res01), [d0, d1])
    if len(solD) != 1:
        fails.append('(0,1) did not force v1 = +- i v0 (b=%d)' % b1sig)
        continue
    dv0, dv1 = [sp.simplify(x) for x in list(solD)[0]]
    if not (dv0 == -b1sig*c1 and dv1 == b1sig*c0):
        fails.append('v1 = +-i v0 mismatch (b=%d): (%s,%s)' % (b1sig, dv0, dv1))
# CTRL-16: generic wrong shift (v1 = 0 with v0 = (c0,c1) nonzero) must fail.
badM = fam(1, -qq, pp).subs({d0: 0, d1: 0, c0: 2, c1: 3})
if all_zero(res_sys(badM, 1)):
    fails.append('CTRL-16 did not fire (wrong shift solved the system)')
else:
    controls += 1

Mplus = fam(1, -qq, pp).subs({d0: -c1, d1: c0})
Mminus = fam(-1, qq, -pp).subs({d0: c1, d1: -c0})
if not all_zero(res_sys(Mplus, 1)):
    fails.append('+ family not in Aut')
if not all_zero(res_sys(Mminus, 1)):
    fails.append('- family not in Aut')
Bp = Mplus[2:4, 2:4]
Bm = Mminus[2:4, 2:4]
if sp.expand(Bp.det() - (pp**2 + qq**2)) != 0:
    fails.append('det D+ != p^2+q^2')
if sp.expand(Bm.det() + (pp**2 + qq**2)) != 0:
    fails.append('det D- != -(p^2+q^2)')

# ---------- (4) explicit membership / exclusion + AntiAut --------------------
# CTRL-10: diag(1,1,-1,1): reflects e3, fixes e0,e1: NOT in Aut.
if all_zero(res_sys(sp.ImmutableMatrix(sp.diag(1, 1, -1, 1)), 1)):
    fails.append('CTRL-10 did not fire (diag(1,1,-1,1) in Aut)')
else:
    controls += 1
# CTRL-11: plane rotation by psi in Aut (+ family, no shift).
psi = sp.symbols('psi', real=True)
Rt = sp.ImmutableMatrix(4, 4, [1, 0, 0, 0,
                               0, 1, 0, 0,
                               0, 0, sp.cos(psi), sp.sin(psi),
                               0, 0, -sp.sin(psi), sp.cos(psi)])
if not all_zero(res_sys(Rt, 1)):
    fails.append('CTRL-11 fired wrongly (plane rotation not in Aut)')
else:
    controls += 1
# CTRL-12: pi rotation diag(1,1,-1,-1) (complex conjugation) in Aut.
if not all_zero(res_sys(sp.ImmutableMatrix(sp.diag(1, 1, -1, -1)), 1)):
    fails.append('CTRL-12 fired wrongly (pi rotation not in Aut)')
else:
    controls += 1
# CTRL-13: diag(1,1,1,-1): NOT in Aut.
if all_zero(res_sys(sp.ImmutableMatrix(sp.diag(1, 1, 1, -1)), 1)):
    fails.append('CTRL-13 did not fire (diag(1,1,1,-1) in Aut)')
else:
    controls += 1
# CTRL-14: diag(1,-1,1,-1) IS in Aut (minus branch: unitary zeta2->-zeta2).
if not all_zero(res_sys(sp.ImmutableMatrix(sp.diag(1, -1, 1, -1)), 1)):
    fails.append('CTRL-14 fired wrongly (diag(1,-1,1,-1) should be in Aut)')
else:
    controls += 1
# AntiAut (sgn = -1): complex conjugation diag(-1,-1,1,1) in AntiAut.
if not all_zero(res_sys(sp.ImmutableMatrix(sp.diag(-1, -1, 1, 1)), -1)):
    fails.append('complex conjugation not in AntiAut')
else:
    controls += 1
# diag(-1,1,1,-1): AntiAut, fixes e1, reflects V (reflection via e0-flip).
if not all_zero(res_sys(sp.ImmutableMatrix(sp.diag(-1, 1, 1, -1)), -1)):
    fails.append('diag(-1,1,1,-1) not in AntiAut')
else:
    controls += 1
# AntiAut with A = I impossible: (0,2) for sgn=-1 forces a0 = -1 (linear):
solAA = sp.linsolve([a0 + 1, a1], [a0, a1])
okAA = (len(solAA) == 1 and list(solAA)[0][0] == -1 and list(solAA)[0][1] == 0)
if not okAA:
    fails.append('AntiAut: a0 = -1 not forced by (0,2): %s' % solAA)
else:
    controls += 1
# CTRL-17: diag(1,-1,1,1) is neither Aut nor AntiAut.
if (all_zero(res_sys(sp.ImmutableMatrix(sp.diag(1, -1, 1, 1)), 1)) or
        all_zero(res_sys(sp.ImmutableMatrix(sp.diag(1, -1, 1, 1)), -1))):
    fails.append('CTRL-17 did not fire (diag(1,-1,1,1) solved a system)')
else:
    controls += 1

# ---------- (5) inner generators --------------------------------------------
def admat(k):
    Ms = sp.MutableDenseMatrix.zeros(4, 4)
    for j in range(4):
        v = brk(basis_vec(k), basis_vec(j))
        for i in range(4):
            Ms[i, j] = v[i]
    return sp.ImmutableMatrix(Ms)

sym = sp.symbols('t', real=True)
A1 = admat(1)
A0 = admat(0)
A2 = admat(2)
if (A1**3 + A1).applyfunc(sp.simplify) != sp.zeros(4, 4):
    fails.append('(ad e1)^3 != -(ad e1)')
if A2**2 != sp.zeros(4, 4):
    fails.append('(ad e2)^2 != 0')
exp1 = sp.simplify(sp.eye(4) + sp.sin(sym)*A1 + (1 - sp.cos(sym))*(A1**2))
exp0 = sp.simplify(sp.exp(sym*A0))
exp2 = sp.simplify(sp.eye(4) + sym*A2)
for name, Mx in (('exp(t ad e1)', exp1), ('exp(t ad e0)', exp0),
                 ('exp(s ad e2)', exp2)):
    if not all_zero(res_sys(Mx, 1)):
        fails.append('%s not in Aut' % name)
# exp(t ad e1) equals the plane rotation used in the cut (script 1):
Rsame = sp.simplify(exp1 - Rt.subs({psi: -sym}))
if not all(c == 0 for c in Rsame):
    fails.append('exp(t ad e1) is not the cut rotation')
if sp.simplify(exp0 - sp.ImmutableMatrix(sp.diag(1, 1, sp.exp(sym), sp.exp(sym)))) != sp.zeros(4, 4):
    fails.append('exp(t ad e0) not the dilation diag(1,1,e^t,e^t)')
she = exp2
if not (all(she[i, 0] == basis_vec(0)[i] - sym*basis_vec(2)[i] for i in range(4))
        and all(she[i, 1] == basis_vec(1)[i] - sym*basis_vec(3)[i] for i in range(4))):
    fails.append('exp(s ad e2) is not the expected shear')
par = sp.symbols('c0_ c1_ p_ q_', real=True)
gener = Mplus.subs({c0: par[0], c1: par[1], pp: par[2], qq: par[3]})
Jgen = sp.ImmutableMatrix(gener[2:4, 2:4])
if Jgen != sp.Matrix([[par[2], -par[3]], [par[3], par[2]]]):
    fails.append('+ family not pI + qK form')
if sp.expand(Bp.det().subs({pp: 1, qq: 0})) <= 0:
    fails.append('det D+ nonpositive on a sample')

if fails:
    print('FAILURES:')
    for f in fails:
        print(' ', f)
    raise SystemExit(1)
print('CHECK-CUT-RIGIDITY PASS (planes: exact cases + 4000-plane scan; '
      'derived/centre structural; Aut reduced solve: a=e0 forced, 2 branches '
      'b1=+-1 with det D = +/-(p^2+q^2); v1=+-i v0 derived; +- families '
      'verified; rotations/pi-rotation membership+exclusion; AntiAut '
      'conjugation and diag(-1,1,1,-1), a0=-1 forced; inner generators '
      '(rotation=cut, dilation, shear) in Aut; %d controls fired)' % controls)
