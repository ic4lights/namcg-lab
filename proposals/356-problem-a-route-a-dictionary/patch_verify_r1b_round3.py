# patch_verify_r1b_round3.py -- three fixes to defects in the r1b repairs themselves,
# each measured by the r1b run (rc=1, 3 FAILURES). All three are in code added by
# patch_verify_r1b.py / patch_verify_r1b_bug5.py, not in the corpus verification.
#
# FIX 1 (a vacuous control, the SAME class as BUG 1). The CHECK 8 teeth perturbed the
#   contraction form Cm by an ANTISYMMETRIC matrix N and expected the chain identity
#   to break. It cannot: sum_{mn} N_{mn} Td_m Td_n = 0 identically for N antisymmetric
#   because Td_m Td_n is symmetric in (m,n). Measured: max |direct - antisym-perturbed|
#   = 0.0, while a symmetric different form gives 1.795e+01. Replaced by a
#   different SYMMETRIC contraction form (which does break it) plus a recorded check
#   that the antisymmetric perturbation does NOT break it, so the mechanism that made
#   BUG 1 vacuous is now measured rather than hidden.
# FIX 2 (wrong object). The R2 direct chain used Td_d = df instead of Mn df, so it
#   computed |df|^2 against |Mn df|^2, which are not equal (measured max diff
#   1.369e+02). The direct chain always applies Mn; only the contraction form
#   changes from Cm to Id4.
# FIX 3 (arithmetic in a predicted residual). The 2x2 lemma residual was predicted
#   as [[cg-ag, -bg], [-bg, ag-cg]]; the measured residual is
#   [[cg-ag, -2bg], [-2bg, ag-cg]], because g2's own off-diagonal bg must also be
#   subtracted. The CONCLUSION is unchanged and 9g' (which solves the measured
#   residual) already passed: invariance forces bg = 0, cg = ag.
#
# Guards: each anchor occurs exactly once; edited bytes DIFFER from the original
# before any battery; no CR; the patched text compiles; after the write every new
# marker is present and every old one absent.
# Run: python -I proposals/356-problem-a-route-a-dictionary/patch_verify_r1b_round3.py
import io
import sys

P = 'proposals/356-problem-a-route-a-dictionary/verify_356_r1b.py'

REPL = [
    # FIX 1
    ('''# teeth: a NON-symmetric contraction form must break the chain identity
Cbad = Cm + np.array([[0., 1., 0., 0.], [-1., 0., 0., 0.],
                      [0., 0., 0., 0.], [0., 0., 0., 0.]])
g_bad = np.einsum("ma,mn,nb->ab", Mn, Cbad, Mn)
integrand_bad = np.einsum("pa,pb,ab->p", df, df, g_bad)
must_fail("BUG-5 teeth: a non-symmetric contraction form must break the chain identity",
          lambda: np.allclose(integrand_direct, integrand_bad, atol=1e-10))''',
     '''# teeth, part 1: a DIFFERENT contraction form must break the identity. The first
# draft of this control perturbed Cm by an ANTISYMMETRIC form and the control could
# not fail, because sum_{mn} N_{mn} Td_m Td_n vanishes identically for N
# antisymmetric while Td_m Td_n is symmetric in (m,n). That is the same mechanism
# that made the original CHECK 1 control vacuous (BUG 1), so it is recorded here as
# a measured check rather than left as a control that cannot fail.
Cbad = np.diag([-1., 1., 1., 2.])
g_bad = np.einsum("ma,mn,nb->ab", Mn, Cbad, Mn)
integrand_bad = np.einsum("pa,pb,ab->p", df, df, g_bad)
must_fail("BUG-5 teeth: a different contraction form must break the chain identity",
          lambda: np.allclose(integrand_direct, integrand_bad, atol=1e-10))
Nanti = np.array([[0., 1., 0., 0.], [-1., 0., 0., 0.],
                  [0., 0., 0., 0.], [0., 0., 0., 0.]])
g_an = np.einsum("ma,mn,nb->ab", Mn, Nanti, Mn)
integrand_an = np.einsum("pa,pb,ab->p", df, df, g_an)
check("BUG-5 teeth (recorded): an ANTISYMMETRIC perturbation of the contraction "
      "form does NOT break the identity, Td_m Td_n being symmetric in (m,n)",
      np.allclose(integrand_direct, integrand_an, atol=1e-12),
      "max diff = %.3e" % np.abs(integrand_direct - integrand_an).max())'''),
    # FIX 2
    ('''Td_d = np.einsum("pa,ma->pm", df, Id4)
integrand_direct_d = np.einsum("pm,pn,mn->p", Td_d, Td_d, Id4)''',
     '''# the direct chain always applies Mn; only the contraction form changes (Cm -> Id4)
Td_d = np.einsum("pa,ma->pm", df, Mn)
integrand_direct_d = np.einsum("pm,pn,mn->p", Td_d, Td_d, Id4)'''),
    # FIX 3
    ('''check("9g: lemma residual Jc^T g2 Jc - g2 = [[cg-ag, -bg], [-bg, ag-cg]], so "
      "Jc-invariance forces bg = 0 and cg = ag (g2 definite)",
      res_2x2 == sp.Matrix([[cg - ag, -bg], [-bg, ag - cg]]),''',
     '''check("9g: lemma residual Jc^T g2 Jc - g2 = [[cg-ag, -2bg], [-2bg, ag-cg]], so "
      "Jc-invariance forces bg = 0 and cg = ag (g2 definite)",
      res_2x2 == sp.Matrix([[cg - ag, -2 * bg], [-2 * bg, ag - cg]]),'''),
]


def main():
    raw = io.open(P, 'rb').read()
    orig = raw
    text = raw.decode('utf-8')
    for i, (old, new) in enumerate(REPL):
        n = text.count(old)
        if n != 1:
            print('ABORT: FIX %d anchor occurred %d times (need exactly 1)' % (i + 1, n))
            sys.exit(1)
        if old == new:
            print('ABORT: FIX %d is a no-op' % (i + 1))
            sys.exit(1)
        text = text.replace(old, new, 1)
    edited = text.encode('utf-8')
    if edited == orig:
        print('ABORT: edited bytes identical to original -- patch did not land')
        sys.exit(1)
    if b'\r' in edited:
        print('ABORT: patched file would contain a CR')
        sys.exit(1)
    compile(text, P, 'exec')
    io.open(P, 'wb').write(edited)
    print('PATCH LANDED %s: %d -> %d bytes, %d fixes' % (P, len(orig), len(edited), len(REPL)))
    back = io.open(P, 'rb').read().decode('utf-8')
    for i, (old, new) in enumerate(REPL):
        if new not in back:
            print('ABORT: FIX %d absent after write' % (i + 1))
            sys.exit(1)
        if old in back:
            print('ABORT: FIX %d old text still present after write' % (i + 1))
            sys.exit(1)
    if 'Nanti' not in back or 'cg - ag, -2 * bg' not in back:
        print('ABORT: a new marker is missing')
        sys.exit(1)
    print('POST: all three fixes present, all three old texts absent')


if __name__ == '__main__':
    main()