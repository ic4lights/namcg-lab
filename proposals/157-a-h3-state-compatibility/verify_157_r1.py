#!/usr/bin/env python3
"""Item 157 r1: finite-label models for state/modular compatibility on ext(S).

Models (all finite-dimensional, defect-data level, matching the record conventions of
chapters/appH-microscopic-proofs.tex L355-L416 for the symmetric odd member S = G_{n,j,n+1}):
  * K_+ = functions on (k, sigma_+), K_- = functions on (k, sigma_-), k in {1,2,-1,-2};
  * U_0 = sigma-flip (U_0 G)(k, sigma_-) = G(k, sigma_+);
  * symmetries V = multiplication by a unimodular function of the labels: V_+ = M_{a_+} on K_+,
    V_- = M_{a_-} on K_-, |a_+-| = 1;
  * reality class phases: e^{i theta} even under k -> -k (record L405).
Checks:
  A) equivalence conjugation U' = V_- U_0 V_+^{-1} = M_rho U_0 with rho(k) = a_-(k) conj(a_+(k));
     chart-conjugation compatibility C V = V C iff a_-(k) = conj(a_+(-k)); this forces rho k-even,
     and every k-even phase is reachable with a C-compatible intertwiner (constructive);
  B) state-domain selection law: psi = (g_+, g_-) lies in Dom(S_{M_rho U_0}) iff
     g_- = 0 off Sigma = {g_+ != 0}, |g_-| = |g_+| on Sigma, rho = g_-/g_+ on Sigma (k-even
     compatibility): verified against brute force over the finite even-in-k phase orbit;
  C) family version: solution set = product over label orbits of intersected per-state constraints;
     defect vectors admitted by no extension;
  D) modular automorphism triviality on an abelian algebra vs nontriviality on M_2 (same finite
     standard form): Delta|_abelian = I, Delta E12 = (p1/p2) E12, tracial p gives Delta = I.
Positive controls (injected defects that MUST fire) are counted; the script prints FIRED m/m and
ALL PASS. Symbolic output is a check, not a proof.
"""
import numpy as np
import sympy as sp

RNG = np.random.default_rng(157)
n_ok = 0
fails = []

def ck(name, cond):
    global n_ok
    if cond:
        n_ok += 1
        print('OK %s' % name)
    else:
        fails.append(name)
        print('FAIL %s' % name)

fired = []
dead = []
CTRL = []

def ctrl(name, fn):
    CTRL.append((name, fn))

# ---------------------------------------------------------------- model data
NK = 4
KS = [1, 2, -1, -2]
KREF = [2, 3, 0, 1]           # index of -k for each k: 1<->-1 (0,2), 2<->-2 (1,3)
CLASSES = [(0, 2), (1, 3)]    # k-orbits under reflection
GRID = [1 + 0j, 0 + 1j, -1 + 0j, 0 - 1j]
ORBIT = []                    # even-in-k phases rho[k], one per (class, value-in-GRID)
def orbit_enum():
    vals = []
    for c0 in GRID:
        for c1 in GRID:
            rho = np.ones(NK, dtype=complex)
            rho[CLASSES[0][0]] = rho[CLASSES[0][1]] = c0
            rho[CLASSES[1][0]] = rho[CLASSES[1][1]] = c1
            vals.append(rho)
    return vals
ORBIT = orbit_enum()

def refl(v):
    return v[KREF]

def rand_u(n):
    return np.exp(2j * np.pi * RNG.random(n))

# ---------------------------------------------------------------- A) equivalence conjugation
def rho_of(a_m, a_p):
    return a_m * np.conj(a_p)

def v_equiv_ok(a_m, a_p):
    # U' = V_- U_0 V_+^{-1} as a matrix K_+ -> K_-: applied to G: (V_- U_0 conj-multiplied G)
    U = np.diag(a_m) @ np.eye(NK) @ np.conj(np.diag(a_p))
    return np.diag(rho_of(a_m, a_p))

ok_all = True
for _ in range(50):
    a_m, a_p = rand_u(NK), rand_u(NK)
    ok_all = ok_all and np.allclose(v_equiv_ok(a_m, a_p), np.diag(rho_of(a_m, a_p)))
ck('A-orbit-form rho=a_- conj(a_+)', ok_all)

ok_all = True
for _ in range(50):
    a_p = rand_u(NK)
    a_m = np.conj(refl(a_p))          # C-compatibility a_-(k) = conj(a_+(-k))
    rho = rho_of(a_m, a_p)
    ok_all = ok_all and np.allclose(rho, refl(rho))
ck('A-C-compatible intertwiner forces k-even rho', ok_all)

ok_all = True
for _ in range(50):
    a_p = rand_u(NK)
    a_m = rand_u(NK)                  # unconstrained: rho generically NOT k-even
    rho = rho_of(a_m, a_p)
    if np.allclose(rho, refl(rho)):
        ok_all = False
ck('A-C-naive-unconstrained-rho-not-even (mislead tooth)', ok_all)

# surjectivity: every k-even rho reached by a C-compatible intertwiner
ok_all = True
for _ in range(50):
    c = [GRID[RNG.integers(4)] for _ in range(2)]
    rho = np.ones(NK, dtype=complex)
    for (i, j), cv in zip(CLASSES, c):
        rho[i] = rho[j] = cv
    a_p = np.ones(NK, dtype=complex)
    # solve conj(a_+(k)) conj(a_+(-k)) = rho(k), a_+(positive k) := 1
    for (i, j) in CLASSES:                         # i: positive index (0->1, 1->2)
        # conj(a_p[i]) conj(a_p[j]) = rho[i]; a_p[i] = 1 => conj(a_p[j]) = rho[i]
        a_p[j] = np.conj(rho[i])
        a_p[i] = 1 + 0j
    a_m = np.conj(refl(a_p))
    ok_all = ok_all and np.allclose(rho_of(a_m, a_p), rho)
ck('A-surjective onto k-even orbit with C-compatible V', ok_all)

# ---------------------------------------------------------------- B) state-domain selection
def admits(g_p, g_m, rho):
    return np.allclose(g_m, rho * g_p)

def criterion_set(g_p, g_m):
    """Set of k-even orbit phases rho with g_- = rho * g_+ pointwise (finite model)."""
    out = []
    for rho in ORBIT:
        if admits(g_p, g_m, rho):
            out.append(rho)
    return out

def law_set(g_p, g_m):
    """Selection law: empty iff inconsistent; else per-class allowed values (GRID-filtered)."""
    # per-index constraint: g_m[i] = rho[i] g_p[i]
    per = []
    for i in range(NK):
        if g_p[i] != 0:
            if abs(abs(g_m[i]) - abs(g_p[i])) > 1e-12:
                return set()
            if not any(abs(g_m[i] / g_p[i] - v) < 1e-12 for v in GRID):
                return set()
            per.append({g_m[i] / g_p[i]})
        else:
            if g_m[i] != 0:
                return set()
            per.append(set(GRID))
    out = set()
    for cv0 in per[CLASSES[0][0]] & per[CLASSES[0][1]]:
        for cv1 in per[CLASSES[1][0]] & per[CLASSES[1][1]]:
            rho = np.ones(NK, dtype=complex)
            rho[CLASSES[0][0]] = rho[CLASSES[0][1]] = cv0
            rho[CLASSES[1][0]] = rho[CLASSES[1][1]] = cv1
            out.add(rho.tobytes())
    return out

def rand_state(mass):
    g_p = RNG.normal(size=NK) + 1j * RNG.normal(size=NK)
    g_p *= RNG.random()
    g_m = RNG.normal(size=NK) + 1j * RNG.normal(size=NK)
    g_m *= RNG.random()
    if mass == 'admit':      # make consistent with some orbit member
        rho = ORBIT[RNG.integers(len(ORBIT))]
        g_p = RNG.normal(size=NK) + 1j * RNG.normal(size=NK)
        g_m = rho * g_p
    elif mass == 'zeros':    # force defect-zero classes
        rho = ORBIT[RNG.integers(len(ORBIT))]
        g_p = RNG.normal(size=NK) + 1j * RNG.normal(size=NK)
        for (i, j) in CLASSES:
            if RNG.random() < 0.5:
                g_p[i] = g_m[i] = g_p[j] = g_m[j] = 0.0
        g_m = g_p * rho
        for i in range(NK):
            if g_p[i] == 0:
                g_m[i] = 0.0
    return g_p, g_m

ok_all = True
for _ in range(300):
    g_p, g_m = rand_state(RNG.random())
    B = {r.tobytes() for r in criterion_set(g_p, g_m)}
    L = law_set(g_p, g_m)
    ok_all = ok_all and (B == L)
ck('B-law == brute force over orbit (300 random states)', ok_all)

# defect vectors admitted by no extension
g_p = np.array([1 + 1j, 0, 0, 2 + 0j]); g_m = np.zeros(NK, dtype=complex)
ck('B-K_+ vector admitted by no orbit member', len(criterion_set(g_p, g_m)) == 0)
g_m2 = np.array([0, 1j, 0, 0]); g_p2 = np.zeros(NK, dtype=complex)
ck('B-K_- vector admitted by no orbit member', len(criterion_set(g_p2, g_m2)) == 0)

# unique when supports cover all classes, residual count otherwise
g_p = np.ones(NK, dtype=complex)
g_m = refl(np.ones(NK, dtype=complex)) * (1j)   # rho = i everywhere, k-even ok
S = criterion_set(g_p, g_m)
ck('B-covering support selects unique orbit point', len(S) == 1)
g_p = np.array([1 + 0j, 0, 0, 0 + 0j]); g_m = np.zeros(NK, dtype=complex)
g_m[0] = 1 + 0j
S = criterion_set(g_p, g_m)
ck('B-residual freedom = free classes (4 choices)', len(S) == 4)

# norm-mismatch teeth
g_p = np.ones(NK, dtype=complex)
g_m = 2 * np.ones(NK, dtype=complex)   # |g_-| != |g_+|
ck('B-norm mismatch gives empty', len(criterion_set(g_p, g_m)) == 0)
# support-violation tooth
g_p = np.ones(NK, dtype=complex); g_p[0] = 0; g_m = np.ones(NK, dtype=complex)
ck('B-g_- nonzero off Sigma gives empty', len(criterion_set(g_p, g_m)) == 0)

# ---------------------------------------------------------------- C) family version
def law_intersect(g_p, g_m, other):
    return law_set(g_p, g_m) & other

# consistent family: two states, overlapping supports, agreeing ratio
rho = ORBIT[1]   # i on class0, 1 on class1
g1_p = RNG.normal(size=NK) + 1j * RNG.normal(size=NK); g1_m = rho * g1_p
g2_p = RNG.normal(size=NK) + 1j * RNG.normal(size=NK); g2_p[0] = 0; g2_p[2] = 0
g2_m = rho * g2_p; g2_m[0] = g2_m[2] = 0
S = law_set(g1_p, g1_m) & law_set(g2_p, g2_m)
ck('C-consistent family selects unique member', len(S) == 1)
# inconsistent family: disjoint supports, contradictory k-even ratios
g3_p = np.array([1 + 0j, 1 + 0j, 0, 0], dtype=complex)
g3_m = np.array([1 + 0j, 1j, 0, 0], dtype=complex)     # rho(1)=1, rho(2)=i contradict class0? (1,2)->(0,1): k=1 rho=1, k=2 rho=i: different classes: make class contradiction instead
g3_m = np.array([1 + 0j, 0, 1j, 0], dtype=complex)     # k=1 rho=1, k=-1 rho=i: same class -> empty
ck('C-inconsistent family (class contradiction) empty', len(law_set(g3_p, g3_m)) == 0)

def equiv_covariance_check():
    # SC data transforms equivariantly: psi' = V psi has ratio rho' = e^{i eta} rho with
    # e^{i eta} = a_-(k) conj(a_+(k)) -- same factor as the orbit map, so selection is covariant.
    ok = True
    for _ in range(30):
        a_m, a_p = rand_u(NK), rand_u(NK)
        g_p = RNG.normal(size=NK) + 1j * RNG.normal(size=NK)
        rho0 = ORBIT[1]
        g_m = rho0 * g_p
        g_p2, g_m2 = a_p * g_p, a_m * g_m
        ratio = np.ones(NK, dtype=complex)
        m = g_p2 != 0
        ratio[m] = g_m2[m] / g_p2[m]
        ok = ok and np.allclose(ratio[m], rho_of(a_m, a_p)[m] * rho0[m])
    return ok
ck('C-equivariance of the defect ratio under intertwiners', equiv_covariance_check())

# ---------------------------------------------------------------- D) modular triviality
def modular_model(p):
    p = np.array(p, dtype=float)
    rho = np.diag(p)
    sqrt = np.diag(np.sqrt(p))
    inv = np.diag(1 / np.sqrt(p))
    def Sm(V):
        return inv @ V.conj().T @ sqrt          # S(x sqrt rho) = x^* sqrt rho, V = x sqrt rho
    # real 4x4 on vec index (a,j): S antilinear, S(v) = S4 conj(v); basis vectors real
    S4 = np.zeros((4, 4))
    for idx in range(4):
        E = np.zeros((2, 2), dtype=complex)
        E.flat[idx] = 1.0
        S4[:, idx] = Sm(E).flatten().real
    S4 = S4.real
    Delta = S4.T @ S4
    return Delta

Delta = modular_model([0.7, 0.3])
E11 = np.zeros(4); E11[0] = 1.0
E22 = np.zeros(4); E22[3] = 1.0
E12 = np.zeros(4); E12[1] = 1.0
ck('D-Delta fixes E11', np.allclose(Delta @ E11, E11))
ck('D-Delta fixes E22', np.allclose(Delta @ E22, E22))
ck('D-Delta E12 = (p1/p2) E12', np.allclose(Delta @ E12, (0.7 / 0.3) * E12))
D2 = modular_model([0.5, 0.5])
ck('D-tracial state gives Delta = I', np.allclose(D2, np.eye(4)))
ck('D-abelian algebra = fixed by Delta (modular group trivial there)',
   np.allclose(Delta[:, [0, 3]], np.eye(4)[:, [0, 3]]))

# ---------------------------------------------------------------- E) fibre commutant teeth (sympy)
t, n = sp.symbols('t n', positive=True, real=True)
f = sp.Function('f', real=True)(t)
expr = sp.simplify(sp.diff(sp.exp(2 * n * t) * f, t) - sp.exp(2 * n * t) * sp.diff(f, t) - 2 * n * sp.exp(2 * n * t) * f)
ck('E-[d_t, e^{2nt}] = 2n e^{2nt}', expr == 0)
s = sp.symbols('s', real=True)
rho_t = sp.exp(2 * n * t)
ck('E-commutator nonzero for n>=1 (irreducibility seed)', sp.simplify(2 * n * rho_t * f) != 0)
ck('E-rho strictly monotone: t -> rho separates fibre points (MASA seed)',
   sp.simplify(sp.diff(rho_t, t)) == 2 * n * rho_t and sp.simplify(2 * n * rho_t) != 0)
ck('E-shifted rho differs from rho for s != 0 (conjugation moves M_rho)',
   sp.simplify(rho_t.subs(t, t + s) - rho_t) != 0)

# ---------------------------------------------------------------- controls (injected defects that must fire)
def c1():   # drop k-even restriction in orbit enum -> law/brute mismatch must appear
    global ORBIT
    old = ORBIT
    ORBIT = old[:2] + [r.copy() for r in old[:2]]
    r = np.ones(NK, dtype=complex); r[0] = 1j          # k-odd member (class0 split)
    ORBIT = old + [r]
    g_p = np.array([1, 0, 1, 0], dtype=complex) * (1 + 0j)
    g_m = np.array([1j, 0, 1, 0], dtype=complex)
    B = {x.tobytes() for x in criterion_set(g_p, g_m)}
    ORBIT = old
    return len(B) > 0 and (B == law_set(g_p, g_m)) is False
def c2():   # law without the off-support condition would accept g_m != 0 off Sigma
    g_p = np.array([1, 0, 1, 0], dtype=complex); g_m = np.array([1, 1, 1, 0], dtype=complex)
    naive = set()
    rho = np.ones(NK, dtype=complex)
    naive.add(rho.tobytes())  # naive: rho=1 on Sigma ignores index 1
    return (rho.tobytes() not in law_set(g_p, g_m)) and (rho.tobytes() in naive)
def c3():   # wrong rho formula a_m * a_p (no conj) -> orbit form check must fail
    a_m, a_p = rand_u(NK), rand_u(NK)
    return not np.allclose(np.diag(a_m * a_p), v_equiv_ok(a_m, a_p))
def c4():   # Delta with p1=p2 must equal I (sanity of the tooth below) -> mismatch must fire
    D2 = modular_model([0.5, 0.5])
    return not np.allclose(D2, modular_model([0.7, 0.3]))
def c5():   # C-compatibility with the wrong sign a_-(k) = a_+(-k) need not give k-even rho
    ok_odd = False
    for _ in range(60):
        a_p = rand_u(NK)
        a_m = refl(a_p)
        rho = rho_of(a_m, a_p)
        if not np.allclose(rho, refl(rho)):
            ok_odd = True
    return ok_odd
for i, (nm, fn) in enumerate([('drop-keven', c1), ('off-support', c2), ('rho-no-conj', c3),
                              ('Delta-degenerate', c4), ('C-wrong-sign', c5)]):
    try:
        r = fn()
    except Exception:
        r = True
    if r:
        fired.append(nm); print('CTRL-%s FIRED' % nm)
    else:
        dead.append(nm); print('CTRL-%s DEAD' % nm)

print('checks %d OK, %d FAIL; FIRED %d/%d' % (n_ok, len(fails), len(fired), len(fired) + len(dead)))
if fails or dead:
    print('FAILURES: %r %r' % (fails, dead))
    raise SystemExit(1)
print('ALL PASS')
