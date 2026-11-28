# Item 134, script C: the kinetic tensor K = eta^{ab} z_a z_b along a holonomy sheet.
# Claim (H3): for a frame z (columns z_a) and h in the structure group acting by
# (z h)_a = z_b h^b_a, K(z h) = z (h eta^{-1} h^T) z^T; K is constant along the
# sheet iff every holonomy generator X (in the frame z) satisfies
#   X eta^{-1} + eta^{-1} X^T = 0  (X in so(eta)).
# Checks: (1) the identity K(z exp(sX)) = z exp(sX) eta^-1 exp(sX)^T z^T with
# random z and X; (2) dK/ds at s=0 vanishes for X in so(eta), not for a dilation
# or a symmetric X; (3) a torsion-free Weyl connection on flat space,
# Gamma^p_{mn} = d^p_m B_n + d^p_n B_m - g_{mn} B^p with B = x dt, has curvature
# endomorphisms outside so(g) (its trace part is 4 dB), so its holonomy sheet
# carries a fibre-dependent K, while the Levi-Civita connection (B = 0) does not.
# Usage: python verify_134C_metricity.py [seed]
import sys
import itertools
import random
import sympy as sp


def rand_mat(rng, n=4):
    return sp.Matrix(n, n, lambda i, j: sp.Rational(rng.randint(-9, 9), rng.randint(1, 5)))


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 134
    rng = random.Random(seed)
    eta = sp.diag(-1, 1, 1, 1)
    ei = eta.inv()
    s = sp.symbols('s')
    ok = True
    z = rand_mat(rng)
    while z.det() == 0:
        z = rand_mat(rng)
    # so(eta) element: X = eta^{-1} A with A antisymmetric  (X ei + ei X^T = ei A ei - ei A ei = 0)
    A = rand_mat(rng)
    A = A - A.T
    Xso = ei * A
    print("seed %d fingerprint: det z = %s ; sha1(z,A) = %s" % (seed, z.det(), __import__('hashlib').sha1((str(list(z)) + str(list(A))).encode()).hexdigest()[:16]))
    Xdil = sp.eye(4)
    S = rand_mat(rng)
    Xsym = eta * (S + S.T)  # generic, not in so(eta)
    for name, Xg, expect_zero in (("so(3,1)", Xso, True), ("dilation", Xdil, False), ("generic", Xsym, False)):
        cond = sp.simplify(Xg * ei + ei * Xg.T)
        h = sp.eye(4) + s * Xg  # first order suffices for dK/ds at 0
        K = z * h * ei * h.T * z.T
        dK = sp.simplify(sp.diff(K, s).subs(s, 0))
        zero = (dK == sp.zeros(4))
        agree = (zero == (cond == sp.zeros(4)))
        good = agree and (zero == expect_zero)
        ok &= good
        print("generator %-9s : X eta^-1 + eta^-1 X^T = 0 is %-5s ; dK/ds|0 = 0 is %-5s ; %s"
              % (name, cond == sp.zeros(4), zero, "PASS" if good else "FAIL"))
    # finite check: exact Lorentz boost and exact dilation
    ch, sh = sp.Rational(5, 4), sp.Rational(3, 4)
    Lb = sp.Matrix([[ch, sh, 0, 0], [sh, ch, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    K0 = z * ei * z.T
    Kb = z * Lb * ei * Lb.T * z.T
    Kd = z * (2 * sp.eye(4)) * ei * (2 * sp.eye(4)).T * z.T
    good = (sp.simplify(Kb - K0) == sp.zeros(4)) and (sp.simplify(Kd - 4 * K0) == sp.zeros(4))
    ok &= good
    print("finite: boost leaves K, dilation by 2 gives 4K : %s" % ("PASS" if good else "FAIL"))
    # Weyl connection curvature
    t, x, y, zc = sp.symbols('t x y z', real=True)
    co = [t, x, y, zc]
    g = eta
    gi = ei
    for label, Bv in (("Levi-Civita (B=0)", [0, 0, 0, 0]), ("Weyl B = x dt", [x, 0, 0, 0])):
        Bup = [sum(gi[p, q] * Bv[q] for q in range(4)) for p in range(4)]
        G = [[[sp.KroneckerDelta(p, m) * Bv[n] + sp.KroneckerDelta(p, n) * Bv[m] - g[m, n] * Bup[p]
               for n in range(4)] for m in range(4)] for p in range(4)]
        def Rm(p, q, m, n):
            return sp.simplify(sp.diff(G[p][n][q], co[m]) - sp.diff(G[p][m][q], co[n])
                               + sum(G[p][m][l] * G[l][n][q] - G[p][n][l] * G[l][m][q] for l in range(4)))
        pt = {t: 0, x: sp.Rational(1, 2), y: 0, zc: 0}
        outside = False
        trace01 = None
        for m, n in itertools.combinations(range(4), 2):
            Mx = sp.Matrix(4, 4, lambda p, q: Rm(p, q, m, n).subs(pt))
            if sp.simplify(g * Mx + (g * Mx).T) != sp.zeros(4):
                outside = True
            if (m, n) == (0, 1):
                trace01 = sp.simplify(Mx.trace())
        dB01 = sp.diff(Bv[1], t) - sp.diff(Bv[0], x)
        expect_out = (label != "Levi-Civita (B=0)")
        good = (outside == expect_out) and sp.simplify(trace01 - 4 * dB01) == 0
        ok &= good
        print("%-18s: curvature outside so(g) = %-5s ; tr R(d_t,d_x) = %s (4 dB_tx = %s) ; %s"
              % (label, outside, trace01, 4 * dB01, "PASS" if good else "FAIL"))
    print("ALL-PASS" if ok else "SOME-FAIL")


if __name__ == '__main__':
    main()
