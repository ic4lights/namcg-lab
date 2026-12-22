#!/usr/bin/env python3
"""Item 255 round 2: derive payload_src_r2.tex from payload_src_r1.tex by the review-r1 wording edits F1-F5.
Each old string must occur exactly once (LF source); run from the repository root."""
DIR = 'proposals/255-b-w-relative-twist-response/'
src = open(DIR + 'payload_src_r1.tex', 'rb').read().decode('ascii')
EDITS = [
 # F3
 (r"""\(1-\tfrac a2\cdot\tfrac1a\neq0\), as in""",
  r"""\(1-\tfrac a2\cdot\tfrac1a=\tfrac12\), as in"""),
 # F4
 (r"""therefore has \(V\) annihilating it, and since \(V\) is symmetric, \(\rho_V(\lambda)=O(\lambda^2)\) wherever
the spectral density at the tip site is bounded, as for \(\alpha=0\) above.""",
  r"""therefore has \(V\) annihilating it, and since \(V\) is symmetric, \(\rho_V(\lambda)=O(\lambda^2)\) for \(V\) of
finite support wherever the spectral density at the tip site is bounded, as for \(\alpha=0\) above."""),
 # F5 (numerics paragraph)
 (r"""The chains of the cover were evaluated with up to \(2\times10^5\) sites, for \(n=2,3,4\), every block with \(r<s\) and
the sectors \(\ell=0,-1\). The profiles were \(g\) of finite support, \(g=(x+1)e^{-x/8}\), a bump at \(x=20\) and
\(g=(x+1)^{-3/2}\). In each case the response decays as \(t^{-\lvert L\rvert}\) between \(t=3\times10^3\) and
\(3\times10^4\), and the diagonal blocks decay as \(t^{-2}\). Summed over \(\lvert\ell\rvert\le40\) at \(t\le320\), the
response does not change when the number of sites kept is doubled from \(1500\). The block with \(r=s=0\), the
configuration at \(n=1\), has no first-order response at any \(t\), as the statement of the preceding paragraph on
displacements of finite support requires. For \(g=x+1\) the change of each chain is the chain itself, so the response
is \(t\,\partial_t\) of the heat trace and has no constant. A common shift \(g=1\) leaves \(L\) unchanged, and its
responses decay.""",
  r"""The chains of the cover were evaluated with up to \(2\times10^5\) sites, for every block with \(r<s\) and the sectors
\(\ell=0,-1\), for \(n=2,3,4\) with \(g=(x+1)e^{-x/8}\), and for \(n=3\) with \(g\) of finite support, a bump at
\(x=20\) and \(g=(x+1)^{-3/2}\). In each case the response decays as \(t^{-\lvert L\rvert}\) between \(t=3\times10^3\)
and \(3\times10^4\), and for \(g=(x+1)e^{-x/8}\) the diagonal blocks decay as \(t^{-2}\). Summed over
\(\lvert\ell\rvert\le40\) at \(t\le320\), the response to \(g=(x+1)e^{-x/8}\) does not change when the number of sites
kept is doubled from \(1500\). For \(g\) of finite support the block with \(r=s=0\), the configuration at \(n=1\), has
no first-order response at any \(t\), as the statement of the preceding paragraph on displacements of finite support
requires, and for \(g=(x+1)e^{-x/8}\) it vanishes within these checks. For \(g=x+1\) the change of each chain is the
chain itself, so the response is \(t\,\partial_t\) of the heat trace and has no constant. A common shift \(g=1\) leaves
\(L\) unchanged, and for \(n=2,3\) its responses decay."""),
 # F1
 (r"""\emph{Entropy.} Take \(g=\alpha(x+1)+\beta+h\), with \(\alpha\) and \(\beta\) constant and \(h\) as above. Within these
checks, no block of the cover then acquires a constant in its first-order response at any integer \(n\), and with
the continuation used for the commutative cone the twist factor is unchanged. That factor""",
  r"""\emph{Entropy.} Take \(g=\alpha(x+1)+\beta+h\), with \(\alpha\) and \(\beta\) constant and \(h\) as above. Then no
block of the cover acquires a constant in its first-order response for \(n=2,3,4\) within the checks above, and for
\(\beta=0\) none does at any \(n\) when \(h=0\), or, when \(h\) has finite support, for the blocks \((0,s)\) with
\(\ell=0\). If this holds at every integer \(n\), the twist factor is unchanged with the continuation used for the
commutative cone. That factor"""),
 (r"""which these deformations leave unchanged. Hence
\(\delta S_D\big|_{\LUV^2}=0\) along them""",
  r"""which these deformations leave unchanged. Under that
premise \(\delta S_D\big|_{\LUV^2}=0\) along them"""),
 # F2
 (r"""The vanishing uses neither \(\delta\rho=0\) nor the field equations, and \(\int\delta\rho\,\mathrm d^4x\) also vanishes
for \(\delta\omega\) of compact support. At first order about the constant block, the \(\LUV^2\) term of the entropy of
the whole plane \(\Sigma\) is therefore stationary by conservation of the symplectic flux, and it distinguishes no
fixed-volume class.""",
  r"""The vanishing of \(\delta A_G(\Sigma)\) uses neither \(\delta\rho=0\) nor the field equations, and
\(\int\delta\rho\,\mathrm d^4x\) also vanishes for \(\delta\omega\) of compact support. At first order about the
constant block, on the directions to which the area formula applies, the \(\LUV^2\) term of the entropy of the whole
plane \(\Sigma\) is therefore stationary whenever the flux vanishes, by conservation of the symplectic flux, and its
stationarity selects no fixed-volume class."""),
]
for old, new in EDITS:
    assert src.count(old) == 1, old[:60]
    src = src.replace(old, new)
# source rewrap only (no wording change): keep body lines <= 120 bytes
REWRAP = [
 (r"""its responses decay. The same shift applied to the classes \(s\) alone changes \(L\) and leaves a constant.""",
  r"""its responses decay. The same shift applied
to the classes \(s\) alone changes \(L\) and leaves a constant."""),
 (r"""which these deformations leave unchanged. Under that
premise \(\delta S_D\big|_{\LUV^2}=0\) along them for each of the scalar, ghost, \(a^3\) and \(a^4\) components separately, and
so for any""",
  r"""which these deformations leave unchanged.
Under that premise \(\delta S_D\big|_{\LUV^2}=0\) along them for each of the scalar, ghost, \(a^3\) and \(a^4\)
components separately, and so for any"""),
 (r"""the ghost weight included. Computed at finite twist, the response is finite
as""",
  r"""the ghost weight included.
Computed at finite twist, the response is finite
as"""),
]
for old, new in REWRAP:
    assert src.count(old) == 1, old[:60]
    assert ' '.join(old.split()) == ' '.join(new.split())
    src = src.replace(old, new)
open(DIR + 'payload_src_r2.tex', 'wb').write(src.encode('ascii'))
print('payload_src_r2.tex written: %d edits, %d B' % (len(EDITS), len(src)))
