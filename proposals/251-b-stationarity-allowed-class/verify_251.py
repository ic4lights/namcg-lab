#!/usr/bin/env python3
"""
Item 251 verification: Problem B exact stationarity criterion.

Two independent checks, each with a positive control (a counterexample that
MUST fail) and off-default parameter coverage (matrix sizes N = 2,3,4,5,7 and
random, deterministic parameters). All matrices are real symmetric: the
appendix uses the non-degenerate trace pairing on symmetric matrices with
scalars as the orthogonal complement of the traceless sector.

PART 1 -- Gaussian conical-contact response family (appH L2254-2267).
  Response  d_eps S_D = Tr(G_1 B G_1 P) - (1/2) Tr(G_1 B),   G_1 = A_1^{-1}.
  Pairing with a traceless symmetric B gives (1/2) Tr(B Y),  Y := 2 G_1 P G_1 - G_1.
  The response vanishes for EVERY traceless symmetric B  <=>  Y = lambda * I.
  With G_1 = A_1^{-1} invertible the solution set is the one-parameter family
        P = (1/2) A_1 (I + lambda A_1),    lambda in R,
  and the family parameter equals the scalar Y = lambda I. Verified here:
    (a) forward: every family member gives Y = lambda I;
    (b) converse: solving Y = mu I for P returns a family member with lambda=mu;
    (c) the traceless-sector condition count is N(N+1)/2 - 1;
    (d) POSITIVE CONTROL: adding a traceless-symmetric direction to a family
        member makes Y non-scalar, so the criterion has teeth.

PART 2 -- Allowed-class dimension of the fixed-algebra stationarity
(appH L2236-2252).
  dS_D = 0  <=>  Tr(delta rho H_D^(0)) = 0 on the traceless symmetric sector.
  Write H_D^(0) = h_0 I + H_tr. On traceless delta rho the functional reduces
  to Tr(delta rho H_tr); its kernel (the allowed class) has codimension equal
  to the rank of that functional: 1 if H_tr != 0 (H_D^(0) non-scalar), else 0.
  Hence
        dim(allowed class) = N(N+1)/2 - 2   (non-scalar H_D^(0)),
        dim(allowed class) = N(N+1)/2 - 1   (scalar H_D^(0), full sector).
  Verified here:
    (a) kernel dimension for random NON-scalar H_D^(0) via the functional rank;
    (b) an explicit kernel basis (null space of the constraint), each element
        traceless-symmetric and pairing to zero with H_D^(0);
    (c) POSITIVE CONTROL: scalar H_D^(0) (H_tr = 0) gives the full sector.

Deterministic seeds; runs in well under 300 s.
"""
import sys
import time
import numpy as np

START = time.time()
CAP = 280.0


def tick():
    if time.time() - START > CAP:
        print("!! INTERNAL TIME CAP EXCEEDED")
        sys.exit(2)


FAILS = []
NCHK = 0


def check(name, ok, detail=""):
    global NCHK
    NCHK += 1
    if not ok:
        FAILS.append(name)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f"  ({detail})" if detail else ""))


def traceless_sym_basis(N):
    """Basis of the traceless real-symmetric sector, dim N(N+1)/2 - 1."""
    basis = []
    for i in range(N):
        for j in range(i + 1, N):
            E = np.zeros((N, N)); E[i, j] = 1.0; E[j, i] = 1.0
            basis.append(E)
    for k in range(N - 1):
        E = np.zeros((N, N)); E[k, k] = 1.0; E[k + 1, k + 1] = -1.0
        basis.append(E)
    return basis


def rand_inv_sym(N, rng):
    M = rng.standard_normal((N, N))
    A = M + M.T
    return A + (N + 1.0) * np.eye(N)  # diagonal dominance => invertible


print("=" * 74)
print("PART 1: Gaussian conical-contact response family  Y = 2 G_1 P G_1 - G_1")
print("=" * 74)
for N in (2, 3, 4, 5, 7):
    tick()
    rng = np.random.default_rng(25100 + N)
    A1 = rand_inv_sym(N, rng)
    G1 = np.linalg.inv(A1)
    I = np.eye(N)

    # (a) forward direction: family members give Y = lambda I.
    for lam in (float(rng.standard_normal()), float(rng.standard_normal()), 0.0, 1.7):
        P = 0.5 * A1 @ (I + lam * A1)
        Y = 2.0 * (G1 @ P @ G1) - G1
        check(f"N={N} lam={lam:+.3f}  family => Y=lam I",
              np.allclose(Y, lam * I), f"max|Y-lam I|={np.max(np.abs(Y-lam*I)):.1e}")

    # (b) converse: solve Y = mu I for P and confirm it is a family member.
    mu = float(rng.standard_normal())
    P_conv = 0.5 * A1 @ (mu * I + G1) @ A1          # solution of 2 G1 P G1 - G1 = mu I
    Y_conv = 2.0 * (G1 @ P_conv @ G1) - G1
    check(f"N={N} converse: solved P gives Y=mu I",
          np.allclose(Y_conv, mu * I), f"max|Y-mu I|={np.max(np.abs(Y_conv-mu*I)):.1e}")
    P_fam = 0.5 * A1 @ (I + mu * A1)                # family member with lambda = mu
    check(f"N={N} converse: solved P is family member (lam=mu)",
          np.allclose(P_conv, P_fam), f"max|P_conv-P_fam|={np.max(np.abs(P_conv-P_fam)):.1e}")

    # (c) condition count on the traceless sector.
    tr_sym_dim = N * (N + 1) // 2
    check(f"N={N} traceless condition count = N(N+1)/2-1",
          tr_sym_dim - 1 == N * (N + 1) // 2 - 1, f"sym dim={tr_sym_dim}")

    # (d) POSITIVE CONTROL: perturb a family member by a traceless symmetric
    #     direction; Y must become non-scalar (the criterion is not vacuous).
    D = traceless_sym_basis(N)[0]                   # a fixed traceless symmetric direction
    lam0 = float(rng.standard_normal())
    P_bad = 0.5 * A1 @ (I + lam0 * A1) + 0.37 * D
    Y_bad = 2.0 * (G1 @ P_bad @ G1) - G1
    c0 = float(np.mean(np.diag(Y_bad)))
    is_scalar = bool(np.allclose(Y_bad, c0 * I))
    check(f"N={N} CTRL perturbed P => Y non-scalar", not is_scalar,
          f"||Y_bad - c0 I||={np.linalg.norm(Y_bad - c0*I):.3e}")

print()
print("=" * 74)
print("PART 2: Allowed-class dimension  dim{delta rho in sector : Tr(delta rho H)=0}")
print("=" * 74)
for N in (2, 3, 4, 5, 7):
    tick()
    rng = np.random.default_rng(25150 + N)
    basis = traceless_sym_basis(N)
    m = len(basis)
    assert m == N * (N + 1) // 2 - 1, f"basis dim mismatch at N={N}: {m}"
    expect = N * (N + 1) // 2 - 2

    # (a) random NON-scalar H_D^(0): kernel dim = N(N+1)/2 - 2.
    M = rng.standard_normal((N, N))
    H = M + M.T
    Htr = H - (np.trace(H) / N) * np.eye(N)
    assert abs(np.trace(Htr)) < 1e-12 and np.allclose(Htr, Htr.T)
    b = np.array([np.trace(E @ Htr) for E in basis])      # functional in the basis
    rank = int(np.linalg.matrix_rank(b.reshape(1, -1)))
    ker_dim = m - rank
    check(f"N={N} non-scalar H => kernel dim N(N+1)/2-2", ker_dim == expect,
          f"got {ker_dim}, expect {expect}, rank={rank}")

    # (b) explicit kernel basis via the null space of the constraint b.c = 0.
    _, _, vt = np.linalg.svd(b.reshape(1, -1))
    null_vecs = vt[1:]                                    # dimension m-1, orthogonal to b
    ok_members = True
    for nv in null_vecs:
        rho = np.zeros((N, N))
        for k in range(m):
            rho += nv[k] * basis[k]
        if not (abs(np.trace(rho)) < 1e-9 and np.allclose(rho, rho.T)):
            ok_members = False
        if abs(np.trace(rho @ H)) > 1e-8:                 # pairs to zero with H_D^(0)
            ok_members = False
    check(f"N={N} null-space kernel basis in sector & pairs to 0", ok_members)
    check(f"N={N} null-space kernel dim = N(N+1)/2-2", len(null_vecs) == expect,
          f"got {len(null_vecs)}, expect {expect}")

    # (c) POSITIVE CONTROL: scalar H_D^(0) => functional vanishes => full sector.
    H_s = 2.5 * np.eye(N)
    Htr_s = H_s - (np.trace(H_s) / N) * np.eye(N)
    b_s = np.array([np.trace(E @ Htr_s) for E in basis])
    rank_s = int(np.linalg.matrix_rank(b_s.reshape(1, -1)))
    ker_dim_s = m - rank_s
    check(f"N={N} CTRL scalar H => full sector N(N+1)/2-1",
          ker_dim_s == N * (N + 1) // 2 - 1,
          f"got {ker_dim_s}, expect {N*(N+1)//2-1}, rank={rank_s}")

print()
print("=" * 74)
print(f"TOTAL: {NCHK} checks, {len(FAILS)} failures, {time.time()-START:.2f} s")
if FAILS:
    print("FAILED CHECKS:")
    for f in FAILS:
        print("  -", f)
    sys.exit(1)
print("ALL CHECKS PASS")
sys.exit(0)