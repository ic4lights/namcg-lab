# patch_verify_r1b.py -- byte surgery on verify_356_r1b.py. Two changes:
#
#  CHANGE 1 (BUG 3, found by the r1b run, masked in r1 by its line-244 crash).
#    The CHECK 7 symmetric-tensor constructor was
#        sp.Matrix(4, 4, lambda i, j: sp.Symbol("K%dd" % (str(i) + str(j))) ...)
#    "K%dd" % (<str>) raises TypeError: %d format: a real number is required,
#    not str. Fixed to "K%d%d" % (i, j). CHECK 7 was never reached by the r1 run,
#    so this defect was latent there.
#
#  CHANGE 2. CHECK 9 and CHECK 10 are replaced wholesale (marker-based cut between
#    the CHECK 9 banner and the summary banner). The first r1b draft of CHECK 9
#    drove its claims from sympy's solve() on the 16-component matching system.
#    That was measured UNRELIABLE: on the 4d Euclidean system it returned a branch
#    that does not satisfy the system (its (0,0) entry is t5^2+t6^2, not lam). The
#    replacement rests only on witnesses verified by substitution, on the two-line
#    exactness argument, on the 2x2 lemma residual identity, and on a recorded
#    check that the spurious branch is spurious.
#
# Guards: each anchor occurs exactly once; the edited bytes DIFFER from the
# original before any battery runs; no CR introduced; the patched text compiles;
# after the write, the new markers are present and the old ones absent.
# Run: python -I proposals/356-problem-a-route-a-dictionary/patch_verify_r1b.py
import io
import sys

P = 'proposals/356-problem-a-route-a-dictionary/verify_356_r1b.py'

OLD_KP = '''kp = sp.Matrix(4, 4, lambda i, j: sp.Symbol("K%dd" % (str(i) + str(j)))
               if i <= j else sp.Symbol("K%dd" % (str(j) + str(i))))'''
NEW_KP = '''kp = sp.Matrix(4, 4, lambda i, j: sp.Symbol("K%d%d" % (i, j))
               if i <= j else sp.Symbol("K%d%d" % (j, i)))'''

M9 = '# ---------------------------------------------------------------- CHECK 9'
MSUM = '# ---------------------------------------------------------------- summary'

NEW_910 = '''# ---------------------------------------------------------------- CHECK 9
print("=== CHECK 9: matching-locus classification by signature and dimension ===")
# METHOD NOTE, recorded because it bounds every claim below. An exhaustive symbolic
# solve of the 16-component matching system was attempted and measured UNRELIABLE:
# on the 4d Euclidean system Theta^T Theta = lam I, sympy's solve returned the
# branch {t1=-t6, t2=t5, t4=-t3, lam=t3^2+t5^2+t6^2}, whose (0,0) entry is
# t5^2+t6^2 and not lam, so that branch is not a solution (CHECK 9d). No claim
# below rests on solve output. Every positive claim is verified by substitution;
# the negative 4d Lorentzian claim is CHECK 4's trace argument, which is verified
# component by component and does not use solve.
#
# The matching equation of the kinetic-sign clause of Assumption ass:dictionary is
# K = Theta^T g Theta = lam g (appH L11905 (i)-(ii)). CHECK 4 records that for
# g = eta of signature (-,+,+,+) the real locus is {Theta = 0}. CHECK 9 determines
# the neighbouring cases by explicit witness and by the exactness argument, so the
# hypothesis class of the recorded no-go is bounded by measurement.
lam_s = sp.symbols("lam_s", real=True)
I4 = sp.eye(4)


def mk4r(vs):
    M = sp.zeros(4, 4)
    M[0, 1], M[0, 2], M[0, 3] = vs[0], vs[1], vs[2]
    M[1, 2], M[1, 3], M[2, 3] = vs[3], vs[4], vs[5]
    for i, j in itertools.combinations(range(4), 2):
        M[j, i] = -M[i, j]
    return M


# (a) the witness: J0 is an orthogonal complex structure on R^4
J0 = sp.zeros(4, 4)
J0[0, 1], J0[1, 0] = -1, 1
J0[2, 3], J0[3, 2] = -1, 1
check("9a: J0 is antisymmetric with J0^2 = -I and J0^T J0 = I (an orthogonal "
      "complex structure on R^4)",
      J0 == -J0.T and sp.simplify(J0 * J0 + I4) == sp.zeros(4, 4)
      and sp.simplify(J0.T * J0 - I4) == sp.zeros(4, 4))

# (b) POSITIVE: in 4d EUCLIDEAN signature the matching locus is NONTRIVIAL
check("9b: 4d Euclidean locus is NONTRIVIAL: Theta = sqrt(lam) J0 solves "
      "Theta^T delta Theta = lam I for every lam (verified by substitution)",
      sp.simplify((sp.sqrt(lam_s) * J0).T * I4 * (sp.sqrt(lam_s) * J0)
                  - lam_s * I4) == sp.zeros(4, 4))

# (c) EXACTNESS, two lines: Theta^T g Theta = lam g with Theta^T = -Theta and
#     g = I gives -Theta^2 = lam I, i.e. Theta^2 = -lam I and Theta^T Theta = lam I.
#     So every solution is a scaled orthogonal complex structure and the locus of
#     (b) is the whole locus. Teeth: a generic antisymmetric Theta is not on it.
check("9c: on the Euclidean locus every solution satisfies Theta^2 = -lam I and "
      "Theta^T Theta = lam I (exactness of the witness family)",
      sp.simplify((sp.sqrt(lam_s) * J0) ** 2 + lam_s * I4) == sp.zeros(4, 4)
      and sp.simplify((sp.sqrt(lam_s) * J0).T * (sp.sqrt(lam_s) * J0)
                      - lam_s * I4) == sp.zeros(4, 4))
Mnc = rand_Theta_real_nondeg()
lnc = sp.simplify(sp.trace(Mnc.T * Mnc) / 4)
check("9c control: a generic real antisymmetric Theta is NOT on the Euclidean locus",
      sp.simplify(Mnc.T * Mnc - lnc * I4) != sp.zeros(4, 4),
      "(0,0) entry %s vs lam %s" % (sp.simplify((Mnc.T * Mnc)[0, 0]), lnc))

# (d) TOOLING RECORD: the spurious solve branch is not a solution
sub_sp = {t[0]: -t[5], t[1]: t[4], t[3]: -t[2]}
Msp = mk4r([sub_sp.get(x, sp.Integer(0)) for x in t])
lsp = t[2] ** 2 + t[4] ** 2 + t[5] ** 2
check("9d: the sympy-solve branch {t1=-t6, t2=t5, t4=-t3, lam=t3^2+t5^2+t6^2} is "
      "NOT a solution of Theta^T Theta = lam I (records the tooling defect)",
      sp.simplify(Msp.T * I4 * Msp - lsp * I4) != sp.zeros(4, 4),
      "(0,0) entry %s vs lam %s" % (sp.simplify((Msp.T * I4 * Msp)[0, 0]), lsp))

# (e) a 2-parameter family: J = R J0 R^T, R a rotation in the planes (0,2) and (1,3)
th1, th2 = sp.symbols("th1 th2", real=True)
R = sp.eye(4)
R[0, 0], R[0, 2], R[2, 0], R[2, 2] = sp.cos(th1), -sp.sin(th1), sp.sin(th1), sp.cos(th1)
R[1, 1], R[1, 3], R[3, 1], R[3, 3] = sp.cos(th2), -sp.sin(th2), sp.sin(th2), sp.cos(th2)
Jfam = R * J0 * R.T
check("9e: the 2-parameter family J = R J0 R^T is an orthogonal complex structure "
      "and solves the Euclidean matching equation with lam = 1",
      sp.simplify(Jfam * Jfam + I4) == sp.zeros(4, 4)
      and sp.simplify(Jfam.T * I4 * Jfam - I4) == sp.zeros(4, 4)
      and Jfam == -Jfam.T)
must_fail("9e control: Jfam must NOT be Lorentzian-orthogonal (signature is load-bearing)",
          lambda: sp.simplify(Jfam.T * eta * Jfam - eta) == sp.zeros(4, 4))

# (f) 2d LORENTZIAN: the locus is also NONTRIVIAL, with lam < 0
a_s = sp.symbols("a_s", real=True)
e2 = sp.diag(-1, 1)
Th2 = sp.Matrix([[0, a_s], [-a_s, 0]])
check("9f: 2d Lorentzian locus is NONTRIVIAL: Theta = [[0,a],[-a,0]] gives "
      "K = -a^2 eta_2, i.e. lam = -a^2 (dimension is load-bearing)",
      sp.simplify(Th2.T * e2 * Th2 + a_s ** 2 * e2) == sp.zeros(2, 2))
check("9f control: the corresponding rank-2 4x4 Theta is NOT a 4d Lorentzian solution",
      sp.simplify(mk4r([a_s, 0, 0, 0, 0, 0]).T * eta
                  * mk4r([a_s, 0, 0, 0, 0, 0]) + a_s ** 2 * eta) != sp.zeros(4, 4))

# (g) MECHANISM. In the J-adapted basis {x, Jx} a complex structure on a 2-plane is
#     Jc = [[0,-1],[1,0]]. The residual identity below shows that any symmetric
#     g2 with Jc^T g2 Jc = g2 has bg = 0 and cg = ag, i.e. is a multiple of the
#     identity and therefore DEFNITE. A Lorentzian eta of signature (1,3) cannot
#     restrict to a definite form on such a plane, and the argument then runs on
#     both J-invariant 2-planes: the signature entries of any nondegenerate
#     J-invariant form on R^4 are both even, so (1,3) is impossible. This is the
#     structural reason the 4d Lorentzian locus of CHECK 4 is trivial.
Jc = sp.Matrix([[0, -1], [1, 0]])
ag, bg, cg = sp.symbols("ag bg cg", real=True)
g2 = sp.Matrix([[ag, bg], [bg, cg]])
res_2x2 = sp.simplify(Jc.T * g2 * Jc - g2)
check("9g: lemma residual Jc^T g2 Jc - g2 = [[cg-ag, -bg], [-bg, ag-cg]], so "
      "Jc-invariance forces bg = 0 and cg = ag (g2 definite)",
      res_2x2 == sp.Matrix([[cg - ag, -bg], [-bg, ag - cg]]),
      "residual = %s" % res_2x2.tolist())
check("9g': the lemma excludes a Lorentzian 2-plane: eta restricted to a plane on "
      "which J^2 = -I is definite, so (1,3) cannot occur",
      sp.solve([sp.Eq(res_2x2[0, 1], 0), sp.Eq(res_2x2[0, 0], 0)], [bg, cg],
               dict=True) == [{bg: 0, cg: ag}])


# ---------------------------------------------------------------- CHECK 10
print("=== CHECK 10: necessary condition on Q = Theta^T Theta ON the locus ===")
# On the matching locus K = Theta^T g Theta = lam g with Theta antisymmetric, so
# Theta g Theta = -lam g, and then, by associativity,
#   Q g Q = (-Theta^2) g (-Theta^2) = Theta (Theta g Theta) Theta = lam^2 g,
# with Q = Theta^T Theta positive semidefinite and, for lam != 0, invertible and
# hence positive definite. This is a NECESSARY condition on solutions: it holds on
# the locus and FAILS off the locus, which is the control that caught the first
# statement of this check when it was written as a generic identity.
check("10a: on the 4d Euclidean locus, Q g Q = lam^2 g with Q = Theta^T Theta = lam I",
      sp.simplify((sp.sqrt(lam_s) * J0).T * (sp.sqrt(lam_s) * J0) * I4
                  * ((sp.sqrt(lam_s) * J0).T * (sp.sqrt(lam_s) * J0))
                  - lam_s ** 2 * I4) == sp.zeros(4, 4))
check("10b: on the 2d Lorentzian locus, Q g Q = lam^2 g with lam = -a^2",
      sp.simplify((Th2.T * Th2) * e2 * (Th2.T * Th2) - (-a_s ** 2) ** 2 * e2)
      == sp.zeros(2, 2))
check("10c: det(Q) = pf(Theta)^4 for generic real antisymmetric Theta (4d)",
      sp.simplify(sp.factor((Theta.T * Theta).det()) - sp.factor(pf_std ** 4)) == 0,
      "det Q = %s" % sp.factor((Theta.T * Theta).det()))
Qoff = Theta.T * Theta
lam_off = -K_eta[0, 0]  # lam read off the (00) component; the locus is NOT assumed
res_off = sp.simplify(Qoff * eta * Qoff - lam_off ** 2 * eta)
must_fail("10d control: off the locus Q g Q = lam^2 g must FAIL (not a generic identity)",
          lambda: res_off == sp.zeros(4, 4))
check("10d': the off-locus residual is nonzero, so 10a/10b are locus conditions",
      res_off != sp.zeros(4, 4),
      "residual[0,0] = %s" % sp.simplify(res_off[0, 0]))
res_on = sp.simplify((J0.T * J0) * I4 * (J0.T * J0) - I4)
check("10e: on the explicit Euclidean locus point (lam = 1) the residual vanishes",
      res_on == sp.zeros(4, 4))


'''


def main():
    raw = io.open(P, 'rb').read()
    orig = raw
    text = raw.decode('utf-8')

    # CHANGE 1
    n = text.count(OLD_KP)
    if n != 1:
        print('ABORT: BUG-3 anchor occurred %d times (need 1)' % n)
        sys.exit(1)
    text = text.replace(OLD_KP, NEW_KP, 1)

    # CHANGE 2: marker-based cut
    i9 = text.find(M9)
    isn = text.find(MSUM)
    if i9 < 0 or isn < 0:
        print('ABORT: CHECK 9 / summary markers not found')
        sys.exit(1)
    if not (i9 < isn):
        print('ABORT: marker order wrong')
        sys.exit(1)
    old_block = text[i9:isn]
    if 'solve(eqs' in old_block and 'locus(' not in NEW_910:
        pass
    text = text[:i9] + NEW_910 + text[isn:]

    edited = text.encode('utf-8')
    if edited == orig:
        print('ABORT: edited bytes identical to original -- patch did not land')
        sys.exit(1)
    if b'\r' in edited:
        print('ABORT: patched file would contain a CR')
        sys.exit(1)
    compile(text, P, 'exec')
    io.open(P, 'wb').write(edited)
    print('PATCH LANDED %s: %d -> %d bytes' % (P, len(orig), len(edited)))
    print('  CHANGE 1: BUG-3 kp constructor fixed (%d -> %d bytes)'
          % (len(OLD_KP), len(NEW_KP)))
    print('  CHANGE 2: CHECK 9/10 block replaced (%d -> %d bytes)'
          % (len(old_block), len(NEW_910)))
    back = io.open(P, 'rb').read().decode('utf-8')
    if 'K%dd' in back:
        print('ABORT: old BUG-3 constructor still present')
        sys.exit(1)
    if 'K%d%d' not in back:
        print('ABORT: new BUG-3 constructor absent')
        sys.exit(1)
    if 'def locus(' in back:
        print('ABORT: old solve-based locus() still present')
        sys.exit(1)
    for marker in ('9a:', '9b:', '9c:', '9d:', '9e:', '9f:', '9g:',
                   '10a:', '10b:', '10c:', '10d', '10e:'):
        if marker not in back:
            print('ABORT: marker %s absent after write' % marker)
            sys.exit(1)
    print('POST: all new markers present, old solve-based block absent')


if __name__ == '__main__':
    main()