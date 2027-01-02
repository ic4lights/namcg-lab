# patch_verify_r1b_bug5.py -- byte surgery fixing BUG 5 in the numeric part of
# CHECK 8, a latent defect present in BOTH verify_356_r1.py (lines 430-446) and the
# pre-patch verify_356_r1b.py. Never exercised by the r1 run, which crashed at its
# line 244 (BUG 2) before reaching CHECK 8.
#
# BUG 5, two coupled defects:
#  (i)  grid was left 5-dimensional with shape (9,9,9,9,4) while
#       f = exp(-0.5*sum(grid**2, axis=-1)) reduced to (9,9,9,9), so
#       `df = -grid * f` raised ValueError: operands could not be broadcast
#       together with shapes (9,9,9,9,4) (9,9,9,9).
#  (ii) the einsum subscripts indexed the point label as though df were a (4,4)
#       matrix ("ma,ak->mk", "mn,mx,nx->x"), which is not the identity being
#       checked.
# Fix: reshape the grid to (npoints, 4), broadcast f along the new axis, and write
# the subscripts with p = point, a,b = coordinate, m,n = matrix index. The identity
# checked is unchanged: contracting the matrix indices before or after applying Mn
# gives the same pointwise integrand. Teeth added: a non-symmetric contraction form
# must break the identity, and the integrand must not be identically zero (a vacuous
# allclose on zeros would pass).
#
# Guards: the anchor occurs exactly once; edited bytes DIFFER from the original
# before any battery; no CR; the patched text compiles; after the write the new
# subscripts are present and the old ones absent.
# Run: python -I proposals/356-problem-a-route-a-dictionary/patch_verify_r1b_bug5.py
import io
import sys

P = 'proposals/356-problem-a-route-a-dictionary/verify_356_r1b.py'

OLD = '''xs = np.linspace(-2, 2, 9)
grid = np.stack(np.meshgrid(xs, xs, xs, xs, indexing="ij"), axis=-1)
f = np.exp(-0.5 * np.sum(grid**2, axis=-1))
df = -grid * f  # d_a f = -x_a f for the Gaussian
Cm = np.diag([-1., 1, 1, 1])
Td = np.einsum("ma,ak->mk", Mn, df)
integrand_direct = np.einsum("mn,mx,nx->x", Cm, Td, Td)
g_tensor = np.einsum("ma,mn,nb->ab", Mn, Cm, Mn)
integrand_K = np.einsum("ab,ax,bx->x", g_tensor, df, df)
check("printed-eta chain: direct contraction == K-tensor contraction (pointwise)",
      np.allclose(integrand_direct, integrand_K, atol=1e-10))
Td_d = np.einsum("ma,ak->mk", np.eye(4), df)
integrand_direct_d = np.einsum("mn,mx,nx->x", np.eye(4), Td_d, Td_d)
g_tensor_d = np.einsum("ma,mn,nb->ab", Mn, np.eye(4), Mn)
integrand_K_d = np.einsum("ab,ax,bx->x", g_tensor_d, df, df)
check("R2-delta chain: direct contraction == K_E-tensor contraction (pointwise)",
      np.allclose(integrand_direct_d, integrand_K_d, atol=1e-10))'''

NEW = '''xs = np.linspace(-2, 2, 9)
# BUG 5 fix: the grid is reshaped to (npoints, 4) so that f[:, None] broadcasts, and
# the subscripts use p = grid point, a,b = coordinate, m,n = matrix index. The
# identity checked is unchanged.
grid = np.stack(np.meshgrid(xs, xs, xs, xs, indexing="ij"), axis=-1).reshape(-1, 4)
f = np.exp(-0.5 * np.sum(grid**2, axis=-1))
df = -grid * f[:, None]  # d_a f = -x_a f for the Gaussian
Cm = np.diag([-1., 1, 1, 1])
Id4 = np.eye(4)
# (1) direct chain: apply Mn to the gradient at each point, then contract with Cm
Td = np.einsum("pa,ma->pm", df, Mn)
integrand_direct = np.einsum("pm,pn,mn->p", Td, Td, Cm)
# (2) K-tensor chain: build K = Mn^T Cm Mn once, then contract with the gradient
g_tensor = np.einsum("ma,mn,nb->ab", Mn, Cm, Mn)
integrand_K = np.einsum("pa,pb,ab->p", df, df, g_tensor)
check("printed-eta chain: direct contraction == K-tensor contraction (pointwise)",
      np.allclose(integrand_direct, integrand_K, atol=1e-10),
      "%d grid points" % grid.shape[0])
check("BUG-5 teeth: the integrand is not identically zero (allclose on zeros is vacuous)",
      np.abs(integrand_direct).max() > 1e-6,
      "max |integrand| = %.3e" % np.abs(integrand_direct).max())
# teeth: a NON-symmetric contraction form must break the chain identity
Cbad = Cm + np.array([[0., 1., 0., 0.], [-1., 0., 0., 0.],
                      [0., 0., 0., 0.], [0., 0., 0., 0.]])
g_bad = np.einsum("ma,mn,nb->ab", Mn, Cbad, Mn)
integrand_bad = np.einsum("pa,pb,ab->p", df, df, g_bad)
must_fail("BUG-5 teeth: a non-symmetric contraction form must break the chain identity",
          lambda: np.allclose(integrand_direct, integrand_bad, atol=1e-10))
# R2 variant: Cm -> identity, K -> Mn^T Mn = K_E
Td_d = np.einsum("pa,ma->pm", df, Id4)
integrand_direct_d = np.einsum("pm,pn,mn->p", Td_d, Td_d, Id4)
g_tensor_d = np.einsum("ma,mn,nb->ab", Mn, Id4, Mn)
integrand_K_d = np.einsum("pa,pb,ab->p", df, df, g_tensor_d)
check("R2-delta chain: direct contraction == K_E-tensor contraction (pointwise)",
      np.allclose(integrand_direct_d, integrand_K_d, atol=1e-10))
check("BUG-5 teeth': the R2 integrand is also not identically zero",
      np.abs(integrand_direct_d).max() > 1e-6,
      "max |integrand_d| = %.3e" % np.abs(integrand_direct_d).max())'''


def main():
    raw = io.open(P, 'rb').read()
    orig = raw
    text = raw.decode('utf-8')
    n = text.count(OLD)
    if n != 1:
        print('ABORT: BUG-5 anchor occurred %d times (need exactly 1)' % n)
        sys.exit(1)
    text = text.replace(OLD, NEW, 1)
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
    back = io.open(P, 'rb').read().decode('utf-8')
    if '"ma,ak->mk"' in back or '"mn,mx,nx->x"' in back:
        print('ABORT: an old BUG-5 subscript remains')
        sys.exit(1)
    for marker in ('"pa,ma->pm"', '"pm,pn,mn->p"', '"pa,pb,ab->p"', 'reshape(-1, 4)'):
        if marker not in back:
            print('ABORT: new marker %s absent after write' % marker)
            sys.exit(1)
    print('POST: old subscripts absent; new reshape and subscripts present')


if __name__ == '__main__':
    main()