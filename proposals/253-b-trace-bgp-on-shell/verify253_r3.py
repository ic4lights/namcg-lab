"""Item 253 verification, round 3 addition (review-r2 N2); verify253.py and verify253_r2.py unchanged.

R3  At a commuting (diagonal) tree solution, a global rotation of the index mu, u^a = omega_ab X^b with omega
    antisymmetric, acts within the class of common-diagonal deformations. Its traceless part u0 (the trace part is
    a translation, S_D = 0) is a tree zero mode and:
      - kappa = 0 (no cubic term; the action is SO(4)-invariant): S_D = 0 in the scalar, connection (background
        gauge fixing) and ghost sectors;
      - Lorentzian scalar operator sum_a eta_a ad(X^a)^2 + m2 with a boost (eta omega antisymmetric): S_D = 0;
      - teeth: (i) a generic traceless diagonal u at the same kappa = 0 solution gives S_D != 0 (the class is not
        all rotations); (ii) with a generic cubic term (kappa != 0) the rotation does not preserve the action and the
        connection-sector S_D of the same rotation mode is nonzero, while the scalar sector (which does not see C)
        still gives 0; (iii) a symmetric (non-rotation) omega gives S_D != 0.

Run:  python proposals/253-b-trace-bgp-on-shell/verify253_r3.py
Expected final line: ALL R3 CHECKS PASSED (n_checks, n_controls fired)
"""
import os
import sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verify253 as v  # noqa: E402
import verify253_r2 as v2  # noqa: E402  (A_scalar_eta only; its main() is not run)

FAILS = []
NCHK = [0]
NCTRL = [0]


def check(name, ok, info=""):
    NCHK[0] += 1
    print(("PASS " if ok else "FAIL ") + name + ("  " + info if info else ""))
    if not ok:
        FAILS.append(name)


def control(name, fired, info=""):
    NCTRL[0] += 1
    print(("CTRL-FIRED " if fired else "CTRL-SILENT ") + name + ("  " + info if info else ""))
    if not fired:
        FAILS.append("control:" + name)


def traceless(M):
    N = M.shape[0]
    return M - np.trace(M) / N * np.eye(N)


def mode(Xd, om):
    D = len(Xd)
    return [traceless(sum(om[a, b] * Xd[b] for b in range(D))) for a in range(D)]


def SD(Af, x, u):
    return -np.trace(np.linalg.solve(Af(x), v.DA(Af, x, u)))


def main():
    rng = np.random.default_rng(2533)
    for N in (2, 3, 4):
        for kappa_on in (False, True):
            mod = v.Model(N, 4, rng, m2=1.0, cubic=kappa_on)
            Xd = [np.diag(rng.normal(size=N)).astype(complex) for _ in range(4)]
            xs = mod.to_vec(Xd)
            v.ensure_pd(mod, xs)
            tag = f"N={N} kappa={'generic' if kappa_on else 0}"
            HS = mod.A_conn(xs, with_gf=False)
            w = rng.normal(size=(4, 4)); om = w - w.T          # rotation generator
            ur = mod.to_vec(mode(Xd, om))
            check(f"R3 rotation mode is diagonal, traceless and a tree zero mode {tag}",
                  all(np.abs(M - np.diag(np.diag(M))).max() < 1e-14 and abs(np.trace(M)) < 1e-12 for M in mode(Xd, om))
                  and np.linalg.norm(HS @ ur) < 1e-9 * (1 + np.linalg.norm(ur)) and np.linalg.norm(ur) > 1e-2,
                  f"|HS u|={np.linalg.norm(HS @ ur):.1e} |u|={np.linalg.norm(ur):.2e}")
            vals = {nm: SD(Af, xs, ur) for nm, Af in (("scalar", mod.A_scalar), ("conn", mod.A_conn), ("ghost", mod.A_ghost))}
            if not kappa_on:
                for nm, s in vals.items():
                    check(f"R3 rotation mode gives S_D = 0 {tag} {nm}", abs(s) < 1e-9, f"S_D={s:.1e}")
                d = []
                for _ in range(4):
                    z = rng.normal(size=N); z -= z.mean(); d.append(np.diag(z).astype(complex))
                ug = mod.to_vec(d)
                s = SD(mod.A_scalar, xs, ug)
                control(f"R3 tooth (i): generic traceless diagonal u gives S_D != 0 {tag} scalar", abs(s) > 1e-3, f"S_D={s:.4e}")
                sym = w + w.T
                us = mod.to_vec(mode(Xd, sym))
                s = SD(mod.A_scalar, xs, us)
                control(f"R3 tooth (iii): symmetric omega gives S_D != 0 {tag} scalar", abs(s) > 1e-3, f"S_D={s:.4e}")
            else:
                check(f"R3 scalar sector (blind to C): rotation mode gives S_D = 0 {tag}", abs(vals["scalar"]) < 1e-9,
                      f"S_D={vals['scalar']:.1e}")
                control(f"R3 tooth (ii): generic cubic term breaks the rotation, conn S_D != 0 {tag}", abs(vals["conn"]) > 1e-3,
                        f"S_D={vals['conn']:.4e}")
        # Lorentzian scalar operator with a boost in the (0,1) plane, kappa irrelevant for the scalar sector
        modL = v.Model(N, 4, rng, m2=0.0, cubic=False)
        eta = np.array([-1.0, 1.0, 1.0, 1.0])
        XL = [np.diag(rng.normal(size=N)).astype(complex) for _ in range(4)]
        xL = modL.to_vec(XL)
        modL.m2 = 0.5
        AL = v2.A_scalar_eta(modL, tuple(eta))
        ev = np.linalg.eigvalsh(AL(xL))
        while np.abs(ev).min() < 0.05:
            modL.m2 += 0.37; ev = np.linalg.eigvalsh(AL(xL))
        om = np.zeros((4, 4)); om[0, 1] = om[1, 0] = 1.0      # boost: eta @ om antisymmetric
        assert np.abs(np.diag(eta) @ om + (np.diag(eta) @ om).T).max() == 0
        ub = modL.to_vec(mode(XL, om))
        s = SD(AL, xL, ub)
        check(f"R3 Lorentzian scalar operator, boost mode gives S_D = 0 N={N}",
              abs(s) < 1e-9 and np.linalg.norm(ub) > 1e-2, f"S_D={s:.1e} spec in [{ev.min():.2f}, {ev.max():.2f}]")
        omr = np.zeros((4, 4)); omr[0, 1] = 1.0; omr[1, 0] = -1.0   # Euclidean rotation in (0,1): not a Lorentz map
        s = SD(AL, xL, modL.to_vec(mode(XL, omr)))
        control(f"R3 tooth: Euclidean (0,1) rotation is not a symmetry of the Lorentzian operator, S_D != 0 N={N}",
                abs(s) > 1e-3, f"S_D={s:.4e}")
    print()
    if FAILS:
        print("FAILURES:", FAILS)
        print(f"SOME R3 CHECKS FAILED ({NCHK[0]} checks, {NCTRL[0]} controls)")
        sys.exit(1)
    print(f"ALL R3 CHECKS PASSED ({NCHK[0]} checks, {NCTRL[0]} controls fired)")


if __name__ == "__main__":
    main()
