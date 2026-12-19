"""Item 234 r1 - standalone runner for the FIXED check_F of verify234_r1.py.

Purpose: verify the check-F convention fix (t25) without waiting for the
full main-script run (whose B1 stage dominates the runtime).

Command:  python proposals/234-a-coframe-matter-coupling-alignment/verify234_r1_checkF_only.py
Expected: 11 [PASS] lines under "=== Check F: convention pinning ===",
          then "FAILURES: []", exit code 0.

Identities pinned (see proposal-r1.md, Verification scripts, check F):
  G := E eta E^T = l^4 K^{-1},  K = Theta^T eta Theta
  E^T eta E = l^4 eta K^{-1} eta = eta G eta
  (E eta)^T = -E eta            (displayed coframe condition)
  subclass Theta = l^2 J, J^2 = -I:  G = l^4 K^{-1} = I - 2 n n^T,
  n = -omega_hat e_0 spatial unit, G n = -n   (item-008 reflection form)
"""
import verify234_r1 as m

m.check_F()
print("FAILURES:", m.FAILURES)
raise SystemExit(1 if m.FAILURES else 0)