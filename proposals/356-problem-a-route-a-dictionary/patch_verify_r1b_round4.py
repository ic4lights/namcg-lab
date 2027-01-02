# patch_verify_r1b_round4.py -- corrects the FIX-1 replacement added by
# patch_verify_r1b_round3.py, which FAILED on the r1b run with
#   max diff = 1.334e+01  (equal to max |integrand|, i.e. integrand_an == 0).
#
# The defect: I asserted that an ANTISYMMETRIC perturbation of the contraction form
# leaves the chain identity unchanged, by comparing integrand_direct (built with Cm)
# against integrand_an (built from Nanti ALONE). Those are different objects. The
# correct statement has two parts, and both are now checked:
#   (i)  the quadratic form of an antisymmetric contraction form vanishes
#        identically, sum_{mn} N_{mn} Td_m Td_n = 0 because Td_m Td_n is symmetric
#        in (m,n); this is exactly the mechanism that made the original CHECK 1
#        control vacuous (BUG 1);
#   (ii) consequently the chain identity is INSENSITIVE to the antisymmetric part of
#        the contraction form: the chain built with Cm + Nanti equals the chain
#        built with Cm, on both routes. This comparison CAN fail and is the teeth.
#
# Recorded as the fourth self-inflicted defect of this package, and the second in
# the same antisymmetric-contracted-with-symmetric family (BUG 1 in the original
# script, FIX 1 in round 3). Both were caught only because a paired control was
# present; neither was caught by reasoning alone.
#
# Guards: anchor occurs exactly once; edited bytes DIFFER from the original before
# any battery; no CR; patched text compiles; after the write the new markers are
# present and the old assertion absent.
# Run: python -I proposals/356-problem-a-route-a-dictionary/patch_verify_r1b_round4.py
import io
import sys

P = 'proposals/356-problem-a-route-a-dictionary/verify_356_r1b.py'

OLD = '''Nanti = np.array([[0., 1., 0., 0.], [-1., 0., 0., 0.],
                  [0., 0., 0., 0.], [0., 0., 0., 0.]])
g_an = np.einsum("ma,mn,nb->ab", Mn, Nanti, Mn)
integrand_an = np.einsum("pa,pb,ab->p", df, df, g_an)
check("BUG-5 teeth (recorded): an ANTISYMMETRIC perturbation of the contraction "
      "form does NOT break the identity, Td_m Td_n being symmetric in (m,n)",
      np.allclose(integrand_direct, integrand_an, atol=1e-12),
      "max diff = %.3e" % np.abs(integrand_direct - integrand_an).max())'''

NEW = '''Nanti = np.array([[0., 1., 0., 0.], [-1., 0., 0., 0.],
                  [0., 0., 0., 0.], [0., 0., 0., 0.]])
# (i) the quadratic form of an ANTISYMMETRIC contraction form vanishes identically
g_an = np.einsum("ma,mn,nb->ab", Mn, Nanti, Mn)
integrand_an = np.einsum("pa,pb,ab->p", df, df, g_an)
check("BUG-5 teeth (recorded i): the quadratic form of an ANTISYMMETRIC contraction "
      "form vanishes identically, sum_mn N_mn Td_m Td_n = 0",
      np.abs(integrand_an).max() < 1e-12,
      "max |integrand_an| = %.3e" % np.abs(integrand_an).max())
# (ii) teeth that CAN fail: the chain built with Cm + Nanti must equal the chain
#      built with Cm, on both routes. This is the BUG-1 mechanism measured.
Cpert = Cm + Nanti
Td_p = np.einsum("pa,ma->pm", df, Mn)
integrand_direct_p = np.einsum("pm,pn,mn->p", Td_p, Td_p, Cpert)
g_p = np.einsum("ma,mn,nb->ab", Mn, Cpert, Mn)
integrand_K_p = np.einsum("pa,pb,ab->p", df, df, g_p)
check("BUG-5 teeth (recorded ii): the chain identity is INSENSITIVE to the "
      "antisymmetric part of the contraction form (the BUG-1 mechanism)",
      np.allclose(integrand_direct_p, integrand_direct, atol=1e-12)
      and np.allclose(integrand_K_p, integrand_direct, atol=1e-10),
      "max diff direct = %.3e, K-chain = %.3e"
      % (np.abs(integrand_direct_p - integrand_direct).max(),
         np.abs(integrand_K_p - integrand_direct).max()))'''


def main():
    raw = io.open(P, 'rb').read()
    orig = raw
    text = raw.decode('utf-8')
    n = text.count(OLD)
    if n != 1:
        print('ABORT: anchor occurred %d times (need exactly 1)' % n)
        sys.exit(1)
    text = text.replace(OLD, NEW, 1)
    edited = text.encode('utf-8')
    if edited == orig:
        print('ABORT: edited bytes identical to original -- patch did not land')
        sys.exit(1)
    if b'\r' in edited:
        print('ABORT: CR introduced')
        sys.exit(1)
    compile(text, P, 'exec')
    io.open(P, 'wb').write(edited)
    print('PATCH LANDED %s: %d -> %d bytes' % (P, len(orig), len(edited)))
    back = io.open(P, 'rb').read().decode('utf-8')
    if 'does NOT break the identity, Td_m Td_n being symmetric' in back:
        print('ABORT: the incorrect assertion is still present')
        sys.exit(1)
    for marker in ('recorded i)', 'recorded ii)', 'Cpert', 'integrand_direct_p'):
        if marker not in back:
            print('ABORT: marker %s absent after write' % marker)
            sys.exit(1)
    print('POST: corrected two-part assertion present, old assertion absent')


if __name__ == '__main__':
    main()