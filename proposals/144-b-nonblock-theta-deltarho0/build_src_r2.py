"""Item 144 r2: derive payload_src_r2.tex from payload_src_r1.tex by exact byte replacements (raw strings only).
Run from the repo root: python proposals/144-b-nonblock-theta-deltarho0/build_src_r2.py"""
F = 'proposals/144-b-nonblock-theta-deltarho0/'
t = open(F + 'payload_src_r1.tex', 'rb').read()
def rep(old, new, count=1):
    global t
    n = t.count(old)
    assert n == count, (old, n)
    t = t.replace(old, new)
# Finding 1: restore \(\delta\rho=0\)
rep(b'\(\delta\r\nho=0\)', rb'\(\delta\rho=0\)')
# Finding 3: rename the 1-form alpha -> varpi (gauge parameter \alpha=1 kept)
rep(rb'\varepsilon\,\mathrm d\alpha\)', rb'\varepsilon\,\mathrm d\varpi\)')
rep(rb'take \(\alpha\) invariant', rb'take \(\varpi\) invariant')
rep(rb'  \alpha=A\,(x^1', rb'  \varpi=A\,(x^1')
rep(rb'Hence \(\mathrm d\alpha\) is constant', rb'Hence \(\mathrm d\varpi\) is constant')
rep(rb'rotation-invariant \(\alpha\) with', rb'rotation-invariant \(\varpi\) with')
# Finding 2: reflection sentence (review-r1 corrected snippet)
rep(rb'\emph{Reflection of the slice.} The half-plane integral is a density matrix on the wedge when the Euclidean action is invariant under the reflection \(P\colon x^2\mapsto-x^2\) of the chart and the matrix index; otherwise it is the transition matrix between the states prepared on the two half-spaces.',
    rb'\emph{Reflection of the slice.} The reduced density matrix of the state prepared by the half-space \(x^2<0\) is the Gaussian integral over that half-space glued to its image under the reflection \(P\colon x^2\mapsto-x^2\) of the chart and the matrix index. When the Euclidean action is invariant under \(P\) this is the half-plane integral on the background itself; otherwise the half-plane integral is the transition matrix between the states prepared on the two half-spaces, and invariance up to transformations of a half-space that fix the slice pointwise is not examined.')
rep(rb'For the connection sector the same directions make the half-plane integral a transition matrix, so in this class its area response along nonconstant directions with \(\delta\rho=0\) is not obtained from a density matrix.',
    rb'For the connection sector the same directions break the invariance under \(P\), so its reduced density matrix is the integral over the background doubled by \(P\), which is invariant under the rotation only if the action is invariant under \(P\); in this class the argument of the preceding paragraph therefore does not give its modular flow or its area response along nonconstant directions with \(\delta\rho=0\).')
# Finding 4: evidence parenthetical split
rep(rb'hence a nonconstant first-order change of the area density, for which \(\delta G\) has a nonzero linearised Weyl tensor (exact arithmetic on polynomial profiles of degrees three and four, five pairs \((\theta_1,\theta_2)\)).',
    rb'hence a nonconstant first-order change of the area density (exact arithmetic on polynomial profiles of degrees three and four, five pairs \((\theta_1,\theta_2)\)), for which \(\delta G\) has a nonzero linearised Weyl tensor (exact arithmetic, degree three, two pairs).')
# Finding 5
rep(rb'applies to nonconstant directions with \(\delta\rho=0\): their operator',
    rb'applies to nonconstant directions with \(\delta\rho=0\) that satisfy the two conditions above: their operator')
assert b'\alpha' not in t.replace(rb'\(\alpha=1\)', b'')
open(F + 'payload_src_r2.tex', 'wb').write(t)
print('payload_src_r2.tex written, %d B' % len(t))
