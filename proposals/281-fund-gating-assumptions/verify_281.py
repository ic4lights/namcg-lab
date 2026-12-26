"""Package 281 (fundamentality, STRUCTURAL) - verification checks.

Checks mechanics and elementary algebra only; symbolic output is a check, not a proof.
Run:  python verify_281.py      (exit code 0 iff every check passes; prints PASS/FAIL lines)

T1  Fixed-volume area change of a geodesic ball (constant-curvature 3-slice):
    A = 4 pi l^2 - (2 pi/9) R l^4 + O(l^6); V = (4 pi/3) l^3 - (2 pi/45) R l^5 + O(l^7);
    delta A|_V = -(2 pi/15) delta R l^4 = -(4 pi/15) l^4 delta G_uu  (time-symmetric slice, G_uu = R/2).
    [Reproduces ch06 display after eq:ball-moment and Lemma W of ledger ## 270; isotropic sector only.]
T2  Holding fixed a modified volume W = V (1 + a l^2 Q) instead of V changes delta A by a multiple of
    l^4 delta Q (a scalar at p): an axis-independent term.  Teeth: the shift is nonzero for a, dQ != 0.
T3  Balance on the induced-equation shell (Prop E of ledger ## 271, re-derived):
    delta S = (2 pi/kappa) int xi dT + c_ent dA|_V = (4 pi/15) l^4 [2 pi dT_uu - c_ent dG_uu];
    with c_T dG_{mu nu} = 2 pi dT_{mu nu} (G = 8 pi G_T T, c_T = 1/(4 G_T)):
    delta S = (4 pi/15) l^4 (c_T - c_ent) dG_uu, which is axis-independent for all timelike u
    iff c_ent = c_T or dG is pure trace.  Teeth: c_ent != c_T with traceless dG fails.
T4  Chapter-7 class (Fierz-Pauli block about Minkowski; stress response lam (E - m^2 T) mod eta;
    area term k E with k = c/(16 pi G_eff) != 0):  eq:ward for every off-shell variation
    <=> (lam = -k and m^2 = 0);  eq:ward on on-shell variations (E = m^2 T mod eta) <=> m^2 = 0.
    Hence off-shell <=> on-shell AND eq:Top-norm.  Teeth: lam = 1 (metric stress) fails off-shell
    for every m^2 but passes on-shell at m^2 = 0.
"""
import random
import sys

import sympy as sp

results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name + ((" : " + detail) if detail else ""))


l, K, a, dQ, dK = sp.symbols("l K a dQ dK", real=True)

# ---------------- T1 -----------------------------------------------------------------------
sK = sp.sqrt(K)
A = 4 * sp.pi * sp.sin(sK * l) ** 2 / K
V = 4 * sp.pi / K * (l / 2 - sp.sin(2 * sK * l) / (4 * sK))
R3 = 6 * K  # scalar curvature of the constant-curvature 3-slice
A_ser = sp.series(A, K, 0, 2).removeO()
V_ser = sp.series(V, K, 0, 2).removeO()
R = sp.symbols("R", real=True)
A_R = sp.expand(A_ser.subs(K, R / 6))
V_R = sp.expand(V_ser.subs(K, R / 6))
check("T1a area expansion", sp.simplify(A_R - (4 * sp.pi * l**2 - sp.Rational(2, 9) * sp.pi * R * l**4)) == 0, str(A_R))
check("T1b volume expansion",
      sp.simplify(V_R - (sp.Rational(4, 3) * sp.pi * l**3 - sp.Rational(2, 45) * sp.pi * R * l**5)) == 0, str(V_R))
# first-order variation dR at fixed V about flat space: dl from dV = 0
dR, dl = sp.symbols("dR dl", real=True)
dV = sp.diff(V_R, l) * dl + sp.diff(V_R, R) * dR
dA = sp.diff(A_R, l) * dl + sp.diff(A_R, R) * dR
sol_dl = sp.solve(sp.Eq(dV.subs(R, 0), 0), dl)[0]
dA_V = sp.simplify(dA.subs(R, 0).subs(dl, sol_dl))
check("T1c dA|_V = -(2pi/15) dR l^4", sp.simplify(dA_V + sp.Rational(2, 15) * sp.pi * dR * l**4) == 0, str(dA_V))
dGuu = sp.symbols("dGuu", real=True)
check("T1d dA|_V = -(4pi/15) l^4 dG_uu with dG_uu = dR/2",
      sp.simplify(dA_V.subs(dR, 2 * dGuu) + sp.Rational(4, 15) * sp.pi * l**4 * dGuu) == 0)

# ---------------- T2 -----------------------------------------------------------------------
# hold W = V (1 + a l^2 Q) fixed at Q = 0 background, first order in (dR, dQ)
W = V_R * (1 + a * l**2 * sp.Symbol("Q"))
Qs = sp.Symbol("Q")
dW = sp.diff(W, l) * dl + sp.diff(W, R) * dR + sp.diff(W, Qs) * dQ
sol_dlW = sp.solve(sp.Eq(dW.subs({R: 0, Qs: 0}), 0), dl)[0]
dA_W = sp.simplify(dA.subs(R, 0).subs(dl, sol_dlW))
shift = sp.simplify(dA_W - dA_V)
expected_shift = -sp.Rational(8, 3) * sp.pi * a * l**4 * dQ
check("T2a shift = -(8 pi/3) a l^4 dQ (scalar, axis-independent)", sp.simplify(shift - expected_shift) == 0, str(shift))
check("T2b teeth: shift nonzero for a, dQ != 0", shift.subs({a: 1, dQ: 1, l: 1}) != 0)

# ---------------- helpers for T3/T4 ---------------------------------------------------------
eta = sp.diag(-1, 1, 1, 1)


def rand_rat(rng):
    return sp.Rational(rng.randint(-9, 9), rng.randint(1, 5))


def rand_sym(rng, traceless=False):
    M = sp.zeros(4, 4)
    for i in range(4):
        for j in range(i, 4):
            M[i, j] = M[j, i] = rand_rat(rng)
    if traceless:  # eta-trace zero: tr(eta^{-1} M) = 0
        tr = sum(eta[i, i] * M[i, i] for i in range(4))
        M = M - tr / 4 * eta  # eta^{-1}eta = 1, trace 4
    return M


def unit_timelike(rng):
    # boost of rest frame by random rational rapidity-free parametrisation: u = (g, g v), |v| < 1
    while True:
        v = [sp.Rational(rng.randint(-4, 4), 7) for _ in range(3)]
        if sum(x * x for x in v) < 1:
            break
    g = 1 / sp.sqrt(1 - sum(x * x for x in v))
    return sp.Matrix([g, g * v[0], g * v[1], g * v[2]])


def uu(M, u):
    return (u.T * M * u)[0, 0]


def axis_independent(Xfun, us):
    vals = [sp.simplify(Xfun(u)) for u in us]
    return [sp.simplify(v - vals[0]) for v in vals[1:]]


SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 281  # r2: off-default seeds for the gatekeeper
rng = random.Random(SEED)
print("seed", SEED)
us = [sp.Matrix([1, 0, 0, 0])] + [unit_timelike(rng) for _ in range(9)]

# ---------------- T3 -----------------------------------------------------------------------
cT, cE = sp.symbols("c_T c_ent", real=True)
dG = rand_sym(rng)  # generic symmetric, nonzero traceless part
dT = dG * cT / (2 * sp.pi)  # induced-equation shell
dS = lambda u: sp.Rational(4, 15) * sp.pi * l**4 * (2 * sp.pi * uu(dT, u) - cE * uu(dG, u))
eqs = axis_independent(dS, us)
sol = sp.solve([e for e in eqs if e != 0], [cE], dict=True)
check("T3a on induced shell: stationarity mod axis-independent iff c_ent = c_T",
      sol == [{cE: cT}], str(sol))
# teeth: c_ent = 2 c_T fails
bad = [sp.simplify(e.subs(cE, 2 * cT).subs(cT, 1)) for e in eqs]
check("T3b teeth: c_ent != c_T leaves an axis-dependent residual", any(b != 0 for b in bad))
# pure-trace dG is axis-independent for any c's
dGtr = sp.Rational(3, 2) * eta
dS_tr = lambda u: (cT - cE) * uu(dGtr, u)
check("T3c pure-trace dG: residual axis-independent for every c_ent", all(e == 0 for e in axis_independent(dS_tr, us)))

# ---------------- T4 -----------------------------------------------------------------------
lam, m2, k = sp.symbols("lam m2 k", real=True)


def ward_off(Tp, Ep):
    return lambda u: (lam + k) * uu(Ep, u) - lam * m2 * uu(Tp, u)


# off-shell: T(p), E(p) independent; require axis-independence for several independent draws
off_eqs = []
for _ in range(4):
    Tp = rand_sym(rng, traceless=True)
    Ep = rand_sym(rng)
    off_eqs += axis_independent(ward_off(Tp, Ep), us)
off_eqs = [sp.expand(e) for e in off_eqs if sp.expand(e) != 0]
sol_off = sp.solve(off_eqs, [lam, m2], dict=True)
# expected: lam = -k and m2 = 0 (k != 0)
ok_off = any(s.get(lam) == -k and s.get(m2) == 0 for s in sol_off) and all(
    (s.get(lam) == -k and s.get(m2) == 0) or (s.get(lam) is not None and sp.simplify(s.get(lam) + k) == 0 and s.get(m2) == 0)
    or (s.get(lam) == -k and m2 not in s and sp.simplify(k) == 0)
    for s in sol_off)
check("T4a off-shell eq:ward <=> lam = -k and m2 = 0", ok_off, str(sol_off))

# on-shell: E = m2 T + f eta (traceless projection of the FP equation), any lam
on_eqs = []
for _ in range(4):
    Tp = rand_sym(rng, traceless=True)
    f = rand_rat(rng)
    Ep = m2 * Tp + f * eta
    on_eqs += axis_independent(ward_off(Tp, Ep), us)
on_eqs = [sp.factor(sp.expand(e)) for e in on_eqs if sp.expand(e) != 0]
sol_on = sp.solve(on_eqs, [m2], dict=True)
check("T4b on-shell eq:ward <=> m2 = 0 for every lam (k != 0)", sol_on == [{m2: 0}], str(sol_on))
# each on-shell equation is k*m2*(...) : independent of lam
check("T4c on-shell residual independent of lam", all(sp.diff(e, lam) == 0 for e in on_eqs))
# teeth: lam = 1 (metric-stress reading), k = 1/10: off-shell fails even at m2 = 0, on-shell passes at m2 = 0
teeth_off = [sp.simplify(e.subs({lam: 1, k: sp.Rational(1, 10), m2: 0})) for e in off_eqs]
teeth_on = [sp.simplify(e.subs({lam: 1, k: sp.Rational(1, 10), m2: 0})) for e in on_eqs]
check("T4d teeth: lam = 1 fails off-shell at m2 = 0", any(t != 0 for t in teeth_off))
check("T4e teeth: lam = 1 passes on-shell at m2 = 0", all(t == 0 for t in teeth_on))
teeth_m = [sp.simplify(e.subs({lam: 1, k: sp.Rational(1, 10), m2: 2})) for e in on_eqs]
check("T4f teeth: on-shell fails at m2 != 0", any(t != 0 for t in teeth_m))

exec(open(__file__.replace("verify_281.py", "verify_281_r2_ext.py"), encoding="utf-8").read())
exec(open(__file__.replace("verify_281.py", "verify_281_r4_ext.py"), encoding="utf-8").read())

npass = sum(1 for _, ok in results if ok)
print(f"\n{npass}/{len(results)} checks passed")
sys.exit(0 if npass == len(results) else 1)
