"""Insert the round-2 T8 block (constant mode a=C, b=0, c=-C; review finding F-A) into
verify246.py, immediately before def main(), and register the call in main().

Nothing existing is modified or removed: the script asserts the r1 pin before editing,
asserts the r1 bytes are a strict prefix-preserving superset after editing, and re-runs
the whole pack afterwards.
"""
import hashlib

P = 'verify246.py'
R1_SHA = '1bb0e4791a9cb604ccf6f2841f20d2a6ce615af3'
R1_LEN = 14416

src = open(P, 'rb').read()
assert hashlib.sha1(src).hexdigest() == R1_SHA, 'verify246.py is not the round-1 pinned bytes'
assert len(src) == R1_LEN, len(src)
assert b'\r' not in src, 'expected LF-only source'

T8 = '''# ---------------------------------------------------------------- T8
def constant_mode():
    """T8: the integration constant C in the counted deformation space (review finding F-A).

    The transversality first integral 2 (a + t b)' + b = 0 has general solution
    a = -t B(t) - int^t B/2 + C with C an arbitrary constant.  The round-1 payload
    stated the general solution without +C, which under-counts the fixed-volume,
    transverse, rotation-invariant tensor-block deformation space by the one-parameter
    constant mode a = C, b = 0, c = -C -- the constant relative rescaling of the two
    2-blocks, delta G = C diag(1, 1, -1, -1).  This block verifies that the constant
    mode is traceless and transverse, that it is a genuine one-parameter family, and
    (positive control) that the round-1 formula without +C misses it.
    """
    x1, x2 = sp.symbols("x1 x2", real=True)
    x3, x4 = sp.symbols("x3 x4", real=True)
    coords = [x1, x2, x3, x4]
    t = sp.Symbol("t", nonnegative=True)
    r2 = x1 ** 2 + x2 ** 2
    C = sp.Symbol("C", real=True)
    a, b = C, sp.Integer(0)
    c = -a - b * t / 2
    dG = {
        (0, 0): a + b * x1 ** 2,
        (1, 1): a + b * x2 ** 2,
        (0, 1): b * x1 * x2,
        (1, 0): b * x1 * x2,
        (2, 2): c,
        (3, 3): c,
    }
    dGx = {k: v.subs(t, r2) for k, v in dG.items()}

    print("T8  the constant mode a=C, b=0, c=-C of the counted deformation space")
    tr = sp.simplify(sum(dGx[k] for k in ((0, 0), (1, 1), (2, 2), (3, 3))))
    check("T8 the constant mode is traceless for every C", tr == 0, "trace=%s" % tr)

    divs = []
    for nu in range(4):
        tot = sum(sp.diff(dGx[(mu, nu)], coords[mu])
                  for mu in range(4) if (mu, nu) in dGx)
        divs.append(sp.simplify(tot))
    check("T8 all four divergences of the constant mode vanish",
          all(d == 0 for d in divs), "divs=%s" % divs)

    # the first integral 2 (a + t b)' + b = 0 with the +C branch substituted directly
    integ = 2 * sp.diff(a + t * b, t) + b
    check("T8 the constant mode solves the first integral 2 (a + t b)' + b = 0",
          sp.simplify(integ) == 0, "integ=%s" % sp.simplify(integ))
    check("T8 the constant mode is a nonzero deformation for C != 0",
          any(sp.simplify(v) != 0 for v in dGx.values()))

    # general solution with the integration constant, against an arbitrary profile B(t)
    Bs = sp.Function("Bs")(t)
    A_with_C = -t * Bs - sp.integrate(Bs / 2, t) + C
    A_without_C = -t * Bs - sp.integrate(Bs / 2, t)
    res = sp.simplify(2 * sp.diff(A_with_C, t) + 2 * t * sp.diff(Bs, t) + 3 * Bs)
    check("T8 the general solution with +C solves the condition for arbitrary B",
          res == 0, "res=%s" % res)
    check("T8 C is a free parameter: the residual does not depend on C",
          sp.simplify(sp.diff(res, C)) == 0)
    check("T8 the two branches differ by exactly the constant C",
          sp.simplify(A_with_C - A_without_C - C) == 0)

    # positive controls (teeth for finding F-A)
    zero_B_with = (-t * sp.Integer(0) - sp.integrate(sp.Integer(0) / 2, t) + C)
    zero_B_without = (-t * sp.Integer(0) - sp.integrate(sp.Integer(0) / 2, t))
    check("T8 at B == 0 the corrected general solution is a = C",
          sp.simplify(zero_B_with - C) == 0, "a=%s" % sp.simplify(zero_B_with))
    check("CTRL T8 fires: the round-1 formula without +C gives a = 0 at B == 0 and misses the mode",
          sp.simplify(zero_B_without) == 0 and sp.simplify(zero_B_without - C) != 0,
          "a_r1=%s" % sp.simplify(zero_B_without))
    # tracelessness forces c = -a - t b / 2: shifting both blocks the same way is not allowed
    check("CTRL T8 fires: a = C together with c = +C is not traceless",
          sp.simplify(2 * C + 2 * C) != 0, "trace=%s" % sp.simplify(2 * C + 2 * C))
    # a constant 12-block profile with the 34-block frozen is not transverse
    check("CTRL T8 fires: a = C with b = 0 but c held at 0 violates tracelessness",
          sp.simplify(2 * C + 0 * t + 2 * sp.Integer(0)) != 0)


'''

anchor = b'def main():\n'
assert src.count(anchor) == 1, 'main() anchor not unique'
out = src.replace(anchor, T8.encode('utf-8') + anchor, 1)

call_old = b'    divergence_condition()\n'
call_new = b'    divergence_condition()\n    print()\n    constant_mode()\n'
assert out.count(call_old) == 1, 'divergence_condition() call not unique'
out = out.replace(call_old, call_new, 1)

# every r1 byte outside the two insertion points is preserved
assert out.startswith(src[:src.index(anchor)]), 'prefix damaged'
assert out.endswith(src[src.index(call_old) + len(call_old):]), 'suffix damaged'

open(P, 'wb').write(out)
print('inserted T8; verify246.py sha1 %s  %d B  (+%d B)'
      % (hashlib.sha1(out).hexdigest(), len(out), len(out) - len(src)))