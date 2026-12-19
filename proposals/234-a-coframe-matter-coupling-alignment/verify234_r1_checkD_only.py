"""Item 234 r1 - standalone runner for the FIXED check_D of verify234_r1.py.

Purpose: verify the check-D positivity fix (t26) without waiting for the
full main-script run (whose B1 stage dominates the runtime, ~100 min).

Command:  python proposals/234-a-coframe-matter-coupling-alignment/verify234_r1_checkD_only.py
Expected: 12 [PASS] lines under "=== Check D: energy comparison (Euclidean section) ===",
          then "FAILURES: []", exit code 0.

What the fixed check D establishes (proposal-r1.md, 4.3 and check-F/D
descriptions):
  - K_E = Theta^T Theta positive definite on a generic rational Theta,
    tested exactly by Sylvester's criterion (leading principal minors);
  - eigenvalue multiplicities of K_E are always even: Theta real
    antisymmetric has spectrum +-i lambda_1, +-i lambda_2, so
    K_E = -Theta^2 has lambda_1^2, lambda_1^2, lambda_2^2, lambda_2^2
    (the first-version check demanded distinct eigenvalues, which is
    unsatisfiable - that was a check-code bug, not mathematics);
  - K_E^{22} > 0, the entry entering Delta's gradient term;
  - teeth: degenerate Theta (Pf = 0) has rank-2 K_E with 2-dim kernel,
    so positive definiteness genuinely fails off the nondegenerate class;
  - the energy-density comparison itself: constant generic Delta > 0,
    C2-family samples Delta > 0, conjugated pointwise-subclass family
    Delta > 0 strictly, CONTROL constant subclass member Delta = 0
    exactly, dE != 0 / dE = 0 samples.
"""
import verify234_r1 as m

m.check_D()
print("FAILURES:", m.FAILURES)
raise SystemExit(1 if m.FAILURES else 0)