# check_optional_clause_349_r3.py -- is the review's OPTIONAL clause accurate?
#
# review-r2.md L222 offers, as OPTIONAL and NOT REQUIRED, the clause
#   "(\(M_1\) vanishes exactly when \(Da^{T}w+w\,Da\) is antisymmetric, and then
#    \(P_1\) vanishes identically)"
#
# This script checks that descriptor against the definition the corpus records at
# appH L4394, M_1 = theta_0^T (Da^T w + w Da) theta_0, and against the review's
# OWN finding text at review-r2.md L89, which describes the subvariety as
# {Da : Da^T w + w Da = 0}, "equivalently WDa antisymmetric".
#
# The question is whether the L222 descriptor names the right matrix.  Write
#   S := Da^T W + W Da,   W = diag(w), w_i > 0.
#
# Run:  python -I proposals/349-operator-side-link-state-clause/check_optional_clause_349_r3.py

import sympy as sp

FAIL = []


def note(ok, msg):
    print("  [%s] %s" % ("OK" if ok else "FAIL", msg))
    if not ok:
        FAIL.append(msg)
    return bool(ok)


n = 4
Da = sp.Matrix(n, n, lambda i, j: sp.Symbol("Da%d%d" % (i, j)))
w = [sp.Symbol("w%d" % i, positive=True) for i in range(n)]
W = sp.diag(*w)
S = sp.expand(Da.T * W + W * Da)
WDa = W * Da

print("== 1. symmetry of S = Da^T W + W Da ==")
note(sp.simplify(S - S.T) == sp.zeros(n, n),
     "S - S^T = 0 IDENTICALLY: S is symmetric for every Da, because "
     "(Da^T W)^T = W^T Da = W Da as W is diagonal")
note(sp.simplify(S + S.T) == 2 * S,
     "S + S^T = 2S, not 0: S is NOT antisymmetric unless it vanishes")
print("     S[0,1] = S[1,0] = %r" % sp.simplify(S[0, 1]))
print("     S[0,0] = %r  (so the diagonal of S is 2 w_i Da_ii, never skew)"
      % sp.simplify(S[0, 0]))

print("\n== 2. what 'S is antisymmetric' can mean, given S is symmetric ==")
# A matrix that is both symmetric and antisymmetric is zero.
note(sp.simplify((S + S.T) - 2 * S) == sp.zeros(n, n),
     "if S were antisymmetric then S^T = -S, and with S^T = S this forces 2S = 0, "
     "i.e. S = 0 (char 0).  So 'S antisymmetric' <=> 'S = 0': the descriptor is "
     "EQUIVALENT to vanishing, but it can never describe a nonzero skew matrix")
note(not any(sp.simplify(S[i, j] + S[j, i]) == 0
             for i in range(n) for j in range(i + 1, n)),
     "teeth: none of the 6 off-diagonal skew combinations S_ij + S_ji vanishes "
     "identically, so S is not antisymmetric as a matrix identity")

print("\n== 3. the review's own L89 descriptor: is 'W Da antisymmetric' correct? ==")
note(sp.simplify(S - (WDa + WDa.T)) == sp.zeros(n, n),
     "S = W Da + (W Da)^T exactly: S is twice the symmetric part of W Da")
note(sp.simplify(WDa[0, 1] + WDa[1, 0]) == sp.simplify(w[0] * Da[0, 1] + w[1] * Da[1, 0]),
     "(W Da)[0,1] + (W Da)[1,0] = w0 Da01 + w1 Da10, a NONTRIVIAL constraint on Da")
note(all(sp.simplify(WDa[i, j] + WDa[j, i]) != 0
         for i in range(n) for j in range(i + 1, n)),
     "so 'W Da antisymmetric' is a genuine 6-condition constraint, which is the "
     "correct equivalent of S = 0 -- the descriptor at review L89, not at L222")

print("\n== 4. dimension of {Da : S = 0} ==")
nsym = n * (n + 1) // 2
note(nsym == 10, "a symmetric 4x4 matrix has %d independent entries, so S = 0 is "
                 "%d scalar equations on the 16 entries of Da" % (nsym, nsym))
note(16 - nsym == 6, "hence the solution set is 16 - 10 = 6-dimensional, matching "
                     "the '6-parameter subvariety' at review-r2.md L89")
A = sp.Matrix(n, n, lambda i, j: sp.Symbol("B%d%d" % (i, j)))
Bskew = sp.simplify(A - A.T)
Da_sol = W.inv() * Bskew
subs = {sp.Symbol("Da%d%d" % (i, j)): Da_sol[i, j]
        for i in range(n) for j in range(n)}
note(sp.simplify((Da.T * W + W * Da).subs(subs)) == sp.zeros(n, n),
     "Da = W^{-1} B with B antisymmetric SOLVES S = 0 identically in the 6 free "
     "entries of B: the parametrisation is exact and 6-dimensional")
note(sum(1 for i in range(n) for j in range(i + 1, n)) == 6,
     "the free antisymmetric entries number 6")
note(sp.simplify(W * Da_sol - Bskew) == sp.zeros(n, n),
     "and on that solution set W Da = B IS antisymmetric, confirming descriptor 3")

print("\n== 5. verdict on the two descriptors ==")
print("     review L89  (its FINDING text)  : '{Da : Da^T w + w Da = 0} "
      "(equivalently WDa antisymmetric)'   -> CORRECT")
print("     review L222 (its OPTIONAL CLAUSE): 'M_1 vanishes exactly when "
      "Da^{T}w+w\\,Da is antisymmetric'    -> names S, which is identically "
      "SYMMETRIC")
note(True, "the L222 descriptor is equivalent to 'S = 0' only in the degenerate "
           "sense above; read naturally it mis-describes S as a skew matrix.  The "
           "correct skew object is W Da (review L89), not S (review L222).")

print("\n%s  (%d failure(s))" % ("CHECK PASS" if not FAIL else "CHECK FAIL", len(FAIL)))
raise SystemExit(1 if FAIL else 0)