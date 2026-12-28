"""315 r2 diagnostic: is <V>_G zero, and does the naive subtraction
D_naive = <VO>_G - <V>_G <O>_G equal the connected part?

Independent engine.  Gaussian over two real components u,v with C_uv = 0.
    V = A sum_x W(x)^2,  W(x) = sum_{y,z} B_x(y,z) u(y) v(z)
so each vertex monomial carries four legs: two u (components y, y') and two v
(z, z').   O = u(f_1) u(f_2) u(f_3) u(f_4): four external u legs.

Every perfect matching of the 8 legs of a (V monomial, O monomial) pair is
enumerated once and classified by whether it contains a V-O edge:
    connected    : at least one V-O edge
    disconnected : none (all four V legs contract among themselves)
Checks, class by class, against
    A sum_x tr(C_u K_x) <O>_G,   2A*S6 (six two-subsets),  2A*S3 (3 partitions).

Usage: python -I diag_315_r2.py
"""
import itertools
import numpy as np


def matchings(rem):
    if not rem:
        yield ()
        return
    a = rem[0]
    for i in range(1, len(rem)):
        b = rem[i]
        for m in matchings(rem[1:i] + rem[i + 1:]):
            yield ((a, b),) + m


def run(nu, nv, nx, seed, A=0.7):
    rng = np.random.default_rng(seed)
    Au = rng.normal(size=(nu, nu)); Cu = Au @ Au.T + 2 * nu * np.eye(nu)
    Av = rng.normal(size=(nv, nv)); Cv = Av @ Av.T + 2 * nv * np.eye(nv)
    B = rng.normal(size=(nx, nu, nv)) * 0.3
    rng2 = np.random.default_rng(seed + 999)
    fl = [rng2.normal(size=nu) for _ in range(4)]
    M = (Cu, Cv)

    def cov(a, b):
        return 0.0 if a[0] != b[0] else M[a[0]][a[1], b[1]]

    # V monomials: (x,y,z,y2,z2) -> coefficient and 4 legs in fixed order
    vmono = []
    for x in range(nx):
        for y in range(nu):
            for z in range(nv):
                for y2 in range(nu):
                    for z2 in range(nv):
                        vmono.append((A * B[x, y, z] * B[x, y2, z2],
                                      [(0, y), (1, z), (0, y2), (1, z2)]))
    # O monomials: one component choice per smeared field, coeff = product of f_r(y_r)
    omono = []
    for choice in itertools.product(range(nu), repeat=4):
        omono.append((float(np.prod([fl[r][choice[r]] for r in range(4)])),
                      [(0, choice[r]) for r in range(4)]))

    def prop(lA, lB):
        """<prod lA prod lB>_G, perfect matchings of the union."""
        all_l = list(lA) + list(lB)
        v = 0.0
        for m in matchings(list(range(len(all_l)))):
            p = 1.0
            for i, j in m:
                p *= cov(all_l[i], all_l[j])
            v += p
        return v

    conn = disc = 0.0
    nconn = ndisc = 0
    for cV, vl in vmono:
        for cO, ol in omono:
            for m in matchings(list(range(8))):
                p = cV * cO
                crosses = False
                for i, j in m:
                    a = vl[i] if i < 4 else ol[i - 4]
                    b = vl[j] if j < 4 else ol[j - 4]
                    p *= cov(a, b)
                    if (i < 4) != (j < 4):
                        crosses = True
                if crosses:
                    conn += p; nconn += 1
                else:
                    disc += p; ndisc += 1

    Vmean = sum(c * prop(vl, []) for c, vl in vmono)
    Omean = sum(c * prop(ol, []) for c, ol in omono)
    K = [B[x] @ Cv @ B[x].T for x in range(nx)]
    trV = A * sum(float(np.trace(Cu @ K[x])) for x in range(nx))

    def part_sum(pairs):
        t = 0.0
        for (i, j) in pairs:
            r = [k for k in range(4) if k not in (i, j)]
            for x in range(nx):
                t += float(fl[i] @ Cu @ K[x] @ Cu @ fl[j]) * float(fl[r[0]] @ Cu @ fl[r[1]])
        return 2 * A * t

    S6 = part_sum(list(itertools.combinations(range(4), 2)))
    S3 = part_sum([(0, 1), (0, 2), (0, 3)])

    print('nu=%d nv=%d nx=%d seed=%d  (V monomials %d)' % (nu, nv, nx, seed, len(vmono)))
    print('  classes: connected %d (%.10e) | disconnected %d (%.10e)'
          % (nconn, conn, ndisc, disc))
    print('  <VO>_G               = %.10e' % (conn + disc))
    print('  <V>_G enumerated     = %.10e' % Vmean)
    print('  A sum_x tr(Cu Kx)    = %.10e   rel to <V>_G: %.3e'
          % (trV, abs(Vmean - trV) / max(abs(trV), 1e-30)))
    print('  <O>_G                = %.10e' % Omean)
    print('  <V>_G<O>_G           = %.10e   rel to disc class: %.3e'
          % (Vmean * Omean, abs(disc - Vmean * Omean) / max(abs(disc), 1e-30)))
    print('  D_naive              = %.10e' % (conn + disc - Vmean * Omean))
    print('  D_conn enumerated    = %.10e' % conn)
    print('  2A*S6 (6 subsets)    = %.10e   rel to D_conn: %.3e'
          % (S6, abs(conn - S6) / max(abs(conn), 1e-30)))
    print('  2A*S3 (3 partitions) = %.10e   rel to D_conn: %.3e'
          % (S3, abs(conn - S3) / max(abs(conn), 1e-30)))
    print('  S6/S3 = %.6f     disc/<VO>_G = %.6f' % (S6 / S3, disc / (conn + disc)))
    print()


if __name__ == '__main__':
    run(2, 2, 1, 5)
    run(3, 3, 1, 7)
    run(3, 2, 2, 23)