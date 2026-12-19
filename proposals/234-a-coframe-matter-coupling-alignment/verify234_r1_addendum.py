"""item 234 addendum: reading-invariance identities for the scaling lemma
(proposal-r1.md Sec. 4.2). Verifies, on one random rational antisymmetric
Theta with l = 3/2:
  (1) G = E eta E^T = l^4 K^{-1} exactly (E = l^2 Theta^{-1} eta^{-1},
      K = Theta^T eta Theta);
  (2) det G = -l^16 / Pf^4 and sqrt(|det G|) G^{-1} = l^4 rho^2 K^{mu nu}
      (the eq:Smicro g-density vs the rho-multiplied K density);
  (3) scaling weights under Theta -> s Theta (s a positive symbol):
      e -> s^{-1} e, K -> s^2 K, rho*|Pf| invariant,
      rho K e has weight -1 (K-reading numerator form),
      l^4 rho^2 K has weight -2 (g-density form).
Run: python verify234_r1_addendum.py   (from this folder; python 3.11,
sympy 1.14). Expected output: nine True lines, then ADDENDUM PASS; exit 0."""
import sympy as sp
import random

random.seed(7)
l = sp.Rational(3, 2)
T = sp.zeros(4, 4)
for (a, b), val in zip([(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)],
                       [sp.Rational(random.randint(-5, 5), random.randint(1, 4))
                        for _ in range(6)]):
    T[a, b] = val
    T[b, a] = -val
eta = sp.diag(-1, 1, 1, 1)
K = T.T * eta * T
Pf = T[0, 1] * T[2, 3] - T[0, 2] * T[1, 3] + T[0, 3] * T[1, 2]
rho = 1 / sp.Abs(Pf)
E = l ** 2 * T.inv() * eta.inv()
G = E * eta * E.T
Z = sp.zeros(4, 4)
s = sp.Symbol("s", positive=True)
Ts = s * T
Ks = Ts.T * eta * Ts
Pfs = (Ts[0, 1] * Ts[2, 3] - Ts[0, 2] * Ts[1, 3] + Ts[0, 3] * Ts[1, 2])
rhos = 1 / sp.Abs(Pfs)
Es = l ** 2 * Ts.inv() * eta.inv()

results = [
    ("G == l^4 K^-1", sp.simplify(G - l ** 4 * K.inv()) == Z),
    ("det G == -l^16/Pf^4", sp.simplify(G.det() + l ** 16 / Pf ** 4) == 0),
    ("sqrt|g| g^mn == l^4 rho^2 K^mn",
     sp.simplify(sp.sqrt(-G.det()) * G.inv() - l ** 4 * rho ** 2 * K) == Z),
    ("e(sT) == s^-1 e(T)", sp.simplify(Es - s ** -1 * E) == Z),
    ("K(sT) == s^2 K", sp.simplify(Ks - s ** 2 * K) == Z),
    ("rho(sT)|Pf(sT)| == rho|Pf|",
     sp.simplify(rhos * sp.Abs(Pfs) - rho * sp.Abs(Pf)) == 0),
    ("rho K e weight -1",
     sp.simplify(rhos * Ks * Es - s ** -1 * (rho * K * E)) == Z),
    ("l^4 rho^2 K weight -2",
     sp.simplify(l ** 4 * rhos ** 2 * Ks - s ** -2 * (l ** 4 * rho ** 2 * K)) == Z),
]
ok = True
for name, val in results:
    print(f"{name}: {val}")
    ok = ok and val
print("ADDENDUM PASS" if ok else "ADDENDUM FAIL")
raise SystemExit(0 if ok else 1)
