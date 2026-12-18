# Proposal 232-b-locality-L-polyhomogeneous, round 1

## Result

The target edge is `B.nonblock-h2-prove-locality-L-polyhomogeneous`
(chain-3 head, rank 9, state `untried`), named from review-216-r2 Open avenues
item 2. Its demand is a *proof* of the locality assumption **L** for
`\ell_n - n\ell_1` with coefficients that jump across the slice.

**This package does not prove L.** It establishes, at model level and to
machine precision, that the *reduction* of L to an insertion trace and the
*I-parity grading law* that L consumes are correct, and it localises the one
missing input. Concretely, 21 independent checks pass (Check A structural
identities, Check B cone-kernel structure, Check C insertion traces):

- the Gaussian variational formula, the proper-time power dictionary and the
  parity selection `\Lambda_0=\Lambda_2=0` are verified (Check A);
- the cone heat kernel on the `n`-sheeted cover is normalised correctly, obeys
  the mode-wise radial semigroup law via Weber's second exponential integral
  (worst relative residual `8.68e-16`), is `\psi`-independent on the diagonal,
  has the correct `n\to\infty` and `z\to0` limits and the predicted fractional
  small-`z` structure (Check B);
- insertion traces of `I`-odd alternating data vanish identically
  (worst `2.41e-17`), `I`-even and almost-odd data give exactly the predicted
  nonzero values (worst `1.06e-15`), the graded expansion
  `T(s)=A_\delta/s+B_\delta s^{\delta/2}+O(s^{\delta/2+1})` holds with closed
  forms `A_\delta=n\,\Gamma((\delta+2)/2)/4` and
  `B_\delta=2^{\delta/2}J_\delta`, and the trace-level covariance identity
  `T[a\circ I]=T[a]` forcing `T[a]=0` for `I`-odd alternating data holds
  (worst `3.02e-16`) (Check C).

**The obstruction is not a computation.** It is that L is an *existence*
statement about an unbounded operator on a space with a slice whose coefficients
jump across it: the expansion's validity requires naming the self-adjoint
extension at `\Sigma`, and no source in the verified literature set treats an
interface hypersurface passing through the edge or conical stratum. The
assumption's analytic existence is therefore recorded here as **unresolved**,
not as fixed. Problem B stays `OPEN` / `CRITICAL PATH` /
`PROGRAMME CONDITIONAL`, and nothing in this package closes it.

## Target and status

### The edge, verbatim

Frontier edge `B.nonblock-h2-prove-locality-L-polyhomogeneous`, chain-3 head,
`state: untried`, `rank: 9`, `prior_attempts: []`, `closable_now: conditional`.
Its `named_as` field quotes review-216-r2 Open avenues item 2:

> "Prove L for `\ell_n - n\ell_1` with coefficients that jump across the
> slice, via a polyhomogeneous expansion on the blow-up of `\Sigma`. This
> would make the general-direction area/log statement unconditional in the
> bosonic sectors."

The same avenue appears as review-217-r2 Open avenues item 3 ("Prove L, now
including the Dirac part.") and review-218-r2 Open avenues item 6 ("Locality
assumption L."). The required symbol is "the small-`s` expansion of
`\ell_n[\epsilon c_{--}] - n\,\ell_1[\epsilon c_{--}]` for coefficients
jumping across the slice through `\Sigma`, bosonic sectors".

### Current status of Problem B (re-derived from the sources, not from the edge)

Problem-ledger appendix, `chapters/appH-microscopic-proofs.tex` L2202-2205:
"Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL."
Its Missing step (L2225-2234) has two clauses: (1) derive `\delta S_D=0` for
the allowed fixed-volume variations from the microscopic dynamics; (2)
establish the area contribution and its relation to the *emergent* metric
without presupposing that metric or the Chapter 5 fluctuation split, where
"relating it to the emergent metric still requires a specified map between
them". Every item-215/216/217/218 paragraph in the current tree ends with
"Problem~B remains open and PROGRAMME CONDITIONAL" (L2961, L2983, L2998,
L3015). This is **PROGRAMME-CONDITIONAL**, not DERIVED.

Chapter 17 (`chapters/ch17-agenda.tex`, criterion passages L121-137,
L671-676, L693-735) states the critical-path set as
A, B, C, D1, E, F, G-derived and N. H, I, J are optional within their stated
scopes. Chapter 17 L674-676 records that a B or F derivation invoking
`ass:dictionary` is DERIVED only after A.

### Gating re-derivation

- **Chain 4 (Problem A) is parked.** Scout report 20261215-1733, Task 4:
  "no route reaches the Missing step ... Chain 4 remains parked; do not
  manufacture an A edge". The A gate is therefore not attackable from here.
- **Every B result is PROGRAMME-CONDITIONAL.** The four paragraphs that
  contain assumption L (items 215, 216, 217, 218) each close with the same
  scoped sentence; none is DERIVED.
- **This edge does not consume the `ass:emergent-op` discharge.** The item-227
  standing record says the second clause of the Problem B Missing step
  CONSUMES the `ass:emergent-op` discharge (proposal-r2 L328-333; appH
  L5092-5095; ch08 L313-314). Assumption L is a *locality* statement inside
  the Poisson chart, on the cover operator; it is not the emergent-metric map.
  So the two are independent, and there is no redirect from this edge to
  chain 5.
- **Rule-1 flag (unchanged, confirmed by the edge record post-225/post-226):**
  the `c_{--}=0` directions already attain every `(\mathsf A,\mathsf Y,\mathsf Z)`
  value, so success here makes only the *general-direction* statement
  unconditional. It does not close Problem B.

### What this package is against that target

The target is a proof of an existence statement. This package supplies the
model-level verification of the mechanism the proof would have to run through,
and it names the single missing analytic input. It is a scoped package on the
chain-3 head edge, ranked 9, and it is not closure.

## Source reading

**Digest + targeted reads.** No full scan is claimed, and none is required:
this package proposes **no** change to a definition, an assumption, a scope
statement or a status passage, so protocol 3(c) is not triggered.

Digest status. `scratch/digest.md` exists (6,428 B, generated at head
`1e145c7`) but carries `dirty-chapters: yes`, and its recorded hash for
`chapters/appH-microscopic-proofs.tex` (`240743d601d0`) does **not** match the
working-tree pin (`969868f38088...`, 1,353,883 B). The digest is therefore
stale for the one file this proposal lives in, and per the standing note that
`make_digest --check` is vacuous on a dirty tree it was not relied on for
navigation. Every passage below was read directly in the working tree.

Passages read in full this run (all line numbers are the current working tree):

| Source | Range | What it supplies |
|---|---|---|
| `chapters/appH-microscopic-proofs.tex` | L2197-2236 | Problem B ledger label and Missing step |
| `chapters/appH-microscopic-proofs.tex` | L2850-2929 | item-211/215 material; `\mathsf A,\mathsf Y,\mathsf Z` definitions (L2916-2918), the two hypotheses (L2914) |
| `chapters/appH-microscopic-proofs.tex` | L2950-3029 | item-215 (6,2) result (L2955-2959); **item 216** paragraph L2963-2983 with the exact statement of L at **L2979**; **item 217** L2985-2998 with the Dirac inversion parity at L2994; **item 218** L3000-3015 |
| `proposals/216-b-connection-rdm-pbreaking/review-r2.md` | L109-116 | Open avenues item 2, verbatim |
| `proposals/217-b-dirac-sectors-6-2/review-r2.md` | L116-123 | Open avenues item 3 |
| `proposals/218-b-halfspace-conjugation/review-r2.md` | L114-121 | Open avenues item 6 |
| `proposals/216-b-connection-rdm-pbreaking/proposal-r2.md` | L68-82 | the I-oddness and parity-count statements L consumes |
| `reports/sme-scout-20261214-0446.md` | L20-75 | Route 1 in full |
| `reports/graph/frontier.yaml` | edge block (`_edge_block.txt`, chars 2052784-2056518) | the edge record, all four post-notes |
| `proposals/232-.../verify232_r1.py` | L1-27, L105-160, L262-321 | docstring, kernel definitions, trace helper |
| `proposals/232-.../verify232_r1_output.txt` | full | the 21/21 record |

Unreadable files: none.

**Line-number discrepancy flagged.** The frontier edge block and the dispatch
brief carry stale `appH` line references for items 215/216 ("L2906-2927",
"L2856-2905", "~L2856-2927"). The current paragraph boundaries, from a grep of
`^\paragraph{`, are: L2825 sector mixtures; L2873 mixed-component directions;
**L2913 the first-order logarithmic `\Sigma`-functional (item 215**, `\mathsf
A,\mathsf Y,\mathsf Z` at L2916-2918, two hypotheses at L2914, the `(6,2)`
result at L2955-2959, closer at L2961**)**; **L2963 the reduced density matrix
along directions that break the reflection of the slice (item 216**, L2963-2983,
statement of L at **L2979)**; L2985 Dirac fields (item 217, L2985-2998); L3000
conjugate of the half-space state (item 218, L3000-3015); L3017 nearest
published statements. This proposal uses the current numbers throughout. The
drift is a reporting artefact of the edge record, not a content change: the
quoted *text* of L2979 and of the three review avenues matches the edge record
verbatim.

## Research and reasoning

### Setup and notation (manuscript side)

Everything below is in the setting of appH item 216, `chapters/appH-
microscopic-proofs.tex` L2963-2983: the Poisson limit, the Gaussian order, one
loop, `\alpha=1`, the radial block background `\Theta^{12}=1/F(r^2)`,
`\Theta^{34}=1/b(x^3,x^4)` with `\Sigma=\{x^1=x^2=0\}`, first order in `t`
along `\omega_t=\bar\omega+t\,\mathrm d\varpi`, and the bosonic sectors.

- `\rho_D` is the reduced density matrix on the wedge `x^1>0` of the slice
  `x^2=0` of the state prepared by `H_-=\{x^2<0\}`, with the reflection `P` of
  the chart and the matrix index and the fibre identified across the slice, so
  that `\operatorname{Tr}\rho_D^n` is the integral on the `n`-sheeted cover
  with the doubled data on every sheet (L2964).
- `c` is the first-order change of the Gaussian coefficient fields (the
  measure `\rho`, `\rho K^{\mu\nu}` and the coupling
  `\rho\,\Theta^{\lambda\sigma}\partial_\lambda\Theta_{\mu\nu}`), and
  `\ell_n[c]` its first-order insertion on the cover, one proper-time limit per
  operator, so that the first-order change of `\ln Z_n` is `-\ell_n[c]` (L2964).
- `P` acts on the chart and the matrix index; `R_\pi` is the rotation by `\pi`
  about `\Sigma`; `I=R_\pi` composed with the rotation by `\pi` of the
  `(x^3,x^4)` plane. The parity decomposition is
  `c=c_{++}+c_{+-}+c_{-+}+c_{--}`, `\epsilon=+1` on `H_-`, `\epsilon=-1` on
  `H_+`, and `\epsilon\circ I=-\epsilon` (L2966, L2979). The first-order
  identity (L2968) is
  `\ell_n[\text{doubled}]=\ell_n[c_{++}]+\ell_n[\epsilon c_{--}]` and
  `\ell_n[c]=\ell_n[c_{++}]`.

**The assumption L, verbatim (appH L2979).**

> "Assume that the part of `\ell_n[\epsilon\,c_{--}]-n\,\ell_1[\epsilon\,
> c_{--}]` that does not stay bounded as the proper-time limit `s\to0` is a sum
> of terms `s^{(d-2)/2}` for `d<2` and a term in `\ln s` for `d=2`, each times
> an integral over `\Sigma` of monomials of total dimension `d` in the jets at
> `\Sigma` of `c` and of the background, a derivative and a connection counting
> one and an endomorphism two; this is a locality assumption analogous to the
> second hypothesis of the preceding paragraph, here for coefficients that jump
> across the slice."

**The grading law L consumes (appH L2979), verbatim:**

> "In the bosonic sectors the fibre is a tensor representation of the matrix
> index, so `I` multiplies a jet of dimension `\delta` by `(-1)^\delta` and a
> monomial of dimension `d` by `(-1)^d`, and only odd `d` survive."

Hence the combination `\ell_n[\epsilon c_{--}]-n\ell_1[\epsilon c_{--}]` "has
no term of order `\LUV^2` and no logarithmic term". Terms of odd dimension,
among them one of order `\LUV`, are "allowed by this argument and not
computed", and the finite term "is not constrained".

The same count is extended to the Dirac sectors at appH L2994: "The lift of
`I` is `\gamma_5`, and conjugation by it multiplies an element of Clifford rank
`r` by `(-1)^r` ... The parity count of the preceding paragraph therefore holds
for the Dirac part." A mass term or a `\gamma_5\phi` term "would break this
count". The Dirac half of L is therefore inside the *same* assumption, not
excluded; this package verifies the bosonic (tensor-fibre) case, which is the
case the edge's `requires_symbols` names.

The parity machinery itself was established in proposal-216-r2 (L73, L77) and
accepted in review-r1: I-oddness
"`\ell_n[\epsilon(Ic)_{--};I\,\mathrm{bg}]=-\ell_n[\epsilon c_{--};\mathrm{bg}]`,
and `C_n` inherits the oddness", and the count "a jet of dimension `\delta` has
I-parity `(-1)^\delta` componentwise, so a monomial of dimension `d` has parity
`(-1)^d` ... Therefore `\Lambda_0=\Lambda_2=0` and `\Lambda_1` is free". This
package verifies the *consequence* of that machinery at the level of an
explicit insertion trace, which is the object L is an assumption about.

### The model (M), and why it is the right test bed

L is a statement about an operator on the `n`-sheeted cover of a four-dimensional
radial block background, branched over `\Sigma`. The cover's normal-plane
geometry is a flat cone of total angle `2\pi n`: appH L2303 records the
convention this model uses, "Then `G` and `g_\rho` are conical with the same
angle `2\pi n`", and appH L2330 records the matching branch choice, "With the
branch regular at `m=0`". Model M takes:

- cross-section the flat cone `C_n`, metric `\mathrm dr^2+n^2r^2\mathrm d\psi^2`,
  `\psi\in[0,2\pi)`, uniformising coordinate `w=re^{i\psi}` on the `n`-sheeted
  branched cover;
- angular momenta `m\in\mathbb Z` (integer, so that `e^{im\psi}` is
  single-valued on the cover) and radial Bessel order `|m|/n`, i.e. the branch
  regular at `m=0` of appH L2330;
- the interface (the slice preimage) as the `2n` rays `\psi=k\pi/n`,
  `k=0,\dots,2n-1`, with `\epsilon` alternating on the `n` intervals of length
  `\pi/n`;
- `I` on the cover as `\psi\mapsto\psi+\pi/n` (the lift of the chart inversion,
  equal to `R_\pi` on the cross-section), `P` as `\psi\mapsto-\psi`, so that `I`
  shifts the sector index `k\mapsto k+1`;
- the four-dimensional model as the product `C_n\times\mathbb R^2_\parallel`
  with a constant endomorphism carrying the dimension-2 background data;
- data `u=\epsilon\text{-profile}\times\text{jet}`.

M is a *choice of the researcher*, not a manuscript object, and it is
maximally symmetric: it freezes the radial block functions `F` and `b`, the
parallel factor and the endomorphism. That is exactly what makes the
insertion trace computable in closed form, and it is also the source of the
scope limit recorded below.

### Check A: the structural identities behind the reduction of L to a trace

Three identities, each independent of the model:

**A1 (resolvent to proper time).** For five random `6\times6` positive-definite
`O` and symmetric `dO`,
`\operatorname{Tr}(O^{-1}dO)=\int_0^\infty \mathrm dt\,\operatorname{Tr}(dO\,e^{-tO})`,
the right-hand side evaluated mode by mode by adaptive quadrature in the
eigenbasis of `O`, so the check does not reuse the matrix identity. Relative
residual below `10^{-9}` (in practice `10^{-15}`). This is the identity that
turns a first-order variation of a Gaussian determinant into the proper-time
insertion `\ell_n` is built from.

**A2 (power dictionary, exact in sympy).** With `s_{\min}=\Lambda_{\mathrm{UV}}^{-2}`,
the `s`-integral of the proper-time weight against the L exponent
`s^{(d-2)/2}` gives exactly

```
d=0:  int_{smin}^{1} s^{-2} ds   = 1/smin - 1     -> unbounded part smin^{-1} = Lambda_UV^2
d=1:  int_{smin}^{1} s^{-3/2} ds = 2/sqrt(smin)-2 -> unbounded part ~ Lambda_UV
d=2:  int_{smin}^{1} s^{-1} ds   = -ln(smin)      -> the logarithmic term
```

This fixes which `d` can produce the `\LUV^2` and `\ln s` terms that the
grading law must kill: `d=0` and `d=2`, respectively. Both are even.

**A3 (parity selection, symbolic).** Write `C_n=\sum_d s^{(d-2)/2}\Lambda_d`
(with the `\ln s` term at `d=2`). Two constraints hold simultaneously:
*covariance*, `\Lambda_d[I\cdot\text{data}]=-\Lambda_d[\text{data}]`, from the
I-oddness of `\ell_n[\epsilon c_{--}]-n\ell_1[\epsilon c_{--}]`; and
*homogeneity*, `\Lambda_d[I\cdot\text{data}]=(-1)^d\Lambda_d[\text{data}]`,
from the grading law. Solving the resulting linear system gives
`\Lambda_0=\Lambda_0'=\Lambda_2=\Lambda_2'=0` with `\Lambda_1` free, exactly.
This is the derivation of the appH L2979 conclusion, reproduced symbolically
rather than asserted.

### Check B: the cone-kernel structure

The cone heat kernel on `C_n` is the Gaussian Hankel transform of the
Bessel--Fourier modes,

```
K(s;(r,psi),(r',psi')) = (1/(2 pi n)) (1/(2s)) e^{-(r^2+r'^2)/(4s)}
                         sum_m e^{i m (psi-psi')} I_{|m|/n}(r r'/(2s)),   m in Z,
```

with the normalisation fixed by the `n=1` check rather than assumed. Five
structural consequences are tested.

**B1a (flat limit, `n=1`).** `K` reproduces the exact flat two-dimensional
Gaussian kernel `e^{-(r^2+r'^2-2rr'\cos\Delta\psi)/(4s)}/(4\pi s)` at six
random points and two `s`, to `10^{-10}` relative. This is the only check that
pins the `1/(2\pi n)` prefactor; without it the `A_\delta` and `B_\delta`
coefficients of Check C would be unconstrained.

**B1b-i (mode-wise radial semigroup, exact).** Writing `\rho=nr` for the
radial variable in which the cone Laplacian
`-(1/(nr))\partial_\rho(\rho\partial_\rho)+(m^2/n^2)/\rho^2` becomes the
standard cone radial operator of Bessel order `\nu=|m|/n`, the mode kernel is
`g_\nu(s;x,y)=(1/(2s))e^{-(x^2+y^2)/(4s)}I_\nu(xy/(2s))`, and it composes:

```
int_0^inf dz z g_nu(s;x,z) g_nu(t;z,y) = g_nu(s+t;x,y).        (*)
```

*Derivation.* Pull the `z`-independent Gaussians out of the two factors, leaving
`e^{-x^2/(4s)}` and `e^{-y^2/(4t)}` separately, so

```
LHS = (1/(4st)) e^{-x^2/(4s)} e^{-y^2/(4t)}
      int_0^inf dz z e^{-p^2 z^2} I_nu(a z) I_nu(b z),
p^2 = 1/(4s)+1/(4t) = (s+t)/(4st),  a = x/(2s),  b = y/(2t).
```

Weber's second exponential integral gives

```
int_0^inf dz z e^{-p^2 z^2} I_nu(az) I_nu(bz)
  = (1/(2p^2)) exp((a^2+b^2)/(4p^2)) I_nu(ab/(2p^2)).
```

The prefactors combine as `(1/(4st))(1/(2p^2)) = 1/(2(s+t))`. The Bessel
argument is `ab/(2p^2)=(xy/(4st))(4st/(2(s+t)))=xy/(2(s+t))`. The exponent is,
term by term,

```
x^2: -1/(4s) + t/(4s(s+t)) = (1/(4s))(-1 + t/(s+t)) = -1/(4(s+t)),
y^2: -1/(4t) + s/(4t(s+t)) = (1/(4t))(-1 + s/(s+t)) = -1/(4(s+t)),
```

so the total exponent is `-(x^2+y^2)/(4(s+t))`, which is exactly the RHS. (*)
is therefore an identity, not an approximation, for every `\nu`.

The check evaluates (*) by adaptive quadrature
(`epsabs=0`, `epsrel=10^{-12}`, `limit=300`, upper limit `12/\sqrt{p^2}`) at
`\nu\in\{0,1/2,1,3/2,2\}` and random `s,t,x,y`; worst relative residual
`8.68\times10^{-16}`. *Provenance note:* the first implementation used a fixed
4001-point trapezoid and reached only `8.5\times10^{-7}`, which is grid
discretisation of a Gaussian of width `\sim2/\sqrt{p^2}`, not a mathematical
failure; the derivation above is what identifies the identity as exact.

**B1c (diagonal, `\psi`-independent).** The diagonal kernel equals
`f_n(r^2/(2s))/(4\pi n s)` with
`f_n(z)=e^{-z}\sum_m I_{|m|/n}(z)`, and is independent of `\psi` at four
angles. This is the structural fact that makes the insertion trace of Check C
reduce to an angular mean, and it is the reason an `I`-odd alternating profile
cancels.

**B1d (limits).** `f_1\equiv1` (addition theorem); `f_2(300)=2`, `f_3(300)=3`
to `5\times10^{-3}`; `f_2(0)=1` sampled at `z=10^{-16}`. The sample point is
`10^{-16}` rather than `10^{-8}` because the model's own small-`z` structure,
verified independently by B1e, has leading fractional term
`2(z/2)^{1/n}/\Gamma(1+1/n)\approx1.6\times10^{-8}` at `z=10^{-16}` for `n=2`;
at `z=10^{-8}` that term is `1.6\times10^{-4}` and a `10^{-6}` test would
contradict B1e instead of testing the limit.

**B1e (fractional small-`z` structure).** At `z=10^{-4}`, `f_n(z)` matches
`1+2(z/2)^{1/n}/\Gamma(1+1/n)` for `n=2,3`, with the next term `z^{2/n}` of
size `10^{-4}` and `3\times10^{-3}`. These are the indicial exponents that a
polyhomogeneous expansion on the blow-up would have to reproduce, and they are
the only place in this package where a non-integer power of the proper time
actually appears.

### Check C: insertion traces on the model cover

The object L is an assumption about is the first-order insertion. On model M it
is the trace

```
T[s](a) = int a(x) K(s;x,x) dmu(x),   dmu = n r dr dpsi,
K(s;x,x) = f_n(r^2/2s)/(4 pi n s)     (psi-independent, by B1c).
```

For a `\psi`-independent monomial jet `a=r^\delta e^{-r^2}` the angular integral
gives `2\pi`, cancelling the kernel's `1/(4\pi n)`, so

```
T[s] = (1/(2s)) int_0^inf r^{delta+1} e^{-r^2} f_n(r^2/2s) dr.        (**)
```

The sector-aligned midpoint grid (`Ns` points per sector, no node on a ray) is
invariant under the `I`-shift `\psi\mapsto\psi+\pi/n` (**C0**), which is what
lets the discrete angular sum reproduce the continuum cancellation exactly.

**C1 (I-odd alternating data vanish).** Take `a=\epsilon_n b` with `b`
I-invariant, realised by Fourier modes `m=2kn` only, so that
`b(r,\psi+\pi/n)=b(r,\psi)` while `\epsilon_n(\psi+\pi/n)=-\epsilon_n(\psi)`.
Reindexing the grid by the `I`-shift and using the `\psi`-independence of the
radial factor gives `T[s](a)=-T[s](a)`, hence `T[s](a)=0` for *every* `s`.
Verified for `n=2,3`, three random `b` each, at `s=0.05,0.3,1`; worst
`|T|/T_{|a|}=2.41\times10^{-17}`.

**C2 (teeth).** The vanishing in C1 is a property of the data, not of the
quadrature. I-even data give a nonzero trace equal to their angular-mean trace
(**C2a**, worst `2.91\times10^{-16}`), and "almost-odd" data - an odd leading
mode `\cos(n\psi)` plus a `0.2` even offset - give exactly `0.2\,T_{\mathrm{const}}`,
while the odd leading mode alone gives zero (**C2b**, worst `1.06\times10^{-15}`).

**C3 (graded expansion, closed form).** Splitting `f_n=n+(f_n-n)` in (**) and
substituting `z=r^2/(2s)`, then `z=x^2`, gives, independently of the script,

```
T[s] = A_delta/s + B_delta s^{delta/2} + O(s^{delta/2+1}),
A_delta = n Gamma((delta+2)/2)/4,
B_delta = 2^{delta/2} J_delta,   J_delta = int_0^inf x^{delta+1}(f_n(x^2)-n)dx,
residual  R = -2^{delta/2+1} s^{delta/2+1} K_delta + O(s^{delta/2+2}),
K_delta = int_0^inf x^{delta+3}(f_n(x^2)-n)dx.
```

The first term uses `\int_0^\infty r^{\delta+1}e^{-r^2}\mathrm dr=\Gamma((\delta+2)/2)/2`;
the second uses `e^{-2sz}=1-2sz+O(s^2)` against the compactly supported cone
defect. `f_n(z)-n` is machine-zero for `z\ge30`, probed in **C3a0** at
`z=30,45,64`. The convergence is `O(s)`-consistent: worst `|sT-A|/A` over the
`s`-grid is `2.94\times10^{-3}` (**C3a**), worst relative deviation of
`(T-A/s)/s^{\delta/2}` from `B_\delta` at `s=3\times10^{-4}` is `5.00\times10^{-4}`
(**C3b**), and the residual quotient `q_R=R/s^{\delta/2+1}` approaches
`-2^{\delta/2+1}K_\delta` to `9.08\times10^{-3}` worst (**C3c**). Verbatim
values for `n=2,3` and `\delta=0,1,2` are in the verification output and under
`-v` (for instance `A`: `0.5,\,0.44311346,\,0.5` at `n=2`; `J`: `-0.125=-1/8`,
`-0.06649038`, `-0.046875=-3/64`).

**C4 (covariance, the trace-level counterpart of A3).** `I` is an isometry of
the cover, so `T[a\circ I]=T[a]` for generic data (**C4a**, worst
`3.02\times10^{-16}`). For `a=\epsilon_n b`, the three statements
`a\circ I=-a` pointwise, `T[a\circ I]=-T[a]` by linearity, and
`T[a\circ I]=T[a]` by the isometry force `T[a]=0` (**C4b**, worst
`2.97\times10^{-17}`). This is the insertion-trace image of the four-dimensional
identity `\ell_n[\epsilon(Ic)_{--};I\,\mathrm{bg}]=-\ell_n[\epsilon c_{--};\mathrm{bg}]`
of proposal-216-r2, specialised to the I-invariant model background.

## Claim classification

| # | Statement | Class |
|---|---|---|
| 1 | The item-216 setting (Poisson limit, Gaussian order, one loop, `\alpha=1`, radial block background, first order in `t`, `\rho_D` on the wedge, the first-order identity `\ell_n[\text{doubled}]=\ell_n[c_{++}]+\ell_n[\epsilon c_{--}]`) | established in the manuscript text (appH L2963-2968); this package does not re-derive it |
| 2 | Assumption **L** itself (the stated form of the unbounded part of `\ell_n[\epsilon c_{--}]-n\ell_1[\epsilon c_{--}]`) | **locality assumption / supplied input** (appH L2979) |
| 3 | The analytic existence of the expansion in L (a self-adjoint extension at `\Sigma` with the stated asymptotics) | **UNRESOLVED** - the missing input; not established here, not recorded as fixed |
| 4 | The grading law "`I` multiplies a jet of dimension `\delta` by `(-1)^\delta` and a monomial of dimension `d` by `(-1)^d`" in tensor-fibre (bosonic) sectors | established derivation (proposal-216-r2 L77, accepted review-r1); re-verified at model level by C1/C4 |
| 5 | `\Lambda_0=\Lambda_2=0`, `\Lambda_1` free, given L + the grading law | established derivation (symbolic, A3); the linear algebra is exact |
| 6 | The same count for the Dirac sectors via the `\gamma_5` lift | established in the manuscript (appH L2994); **not** exercised by this package |
| 7 | A1 `\operatorname{Tr}(O^{-1}dO)=\int_0^\infty\mathrm dt\operatorname{Tr}(dO e^{-tO})` | established identity; verified numerically (5 random SPD, rel `10^{-15}`) |
| 8 | A2 power dictionary `d=0\to s_{\min}^{-1}`, `d=1\to s_{\min}^{-1/2}`, `d=2\to\ln s_{\min}` | established identity, exact in sympy |
| 9 | Model M (flat cone cross-section, integer `m`, Bessel order `|m|/n`, `2n` interface rays, `I:\psi\mapsto\psi+\pi/n`, product with `\mathbb R^2_\parallel`) | **researcher choice**; a maximally symmetric model, not a manuscript object |
| 10 | B1a-B1e: cone-kernel normalisation, semigroup, diagonal `\psi`-independence, limits, fractional small-`z` | established identities verified numerically; B1b-i is an **exact** identity (Weber), residual `8.68\times10^{-16}` |
| 11 | C1/C4b: `T[s](\epsilon_n b)=0` for I-odd alternating data | established **at model level** (exact consequence of B1c + grid invariance), verified `2.4\times10^{-17}` / `3.0\times10^{-17}` |
| 12 | C2a/C2b: I-even and almost-odd teeth | established at model level, verified `2.9\times10^{-16}` / `1.1\times10^{-15}` |
| 13 | C3 closed forms `A_\delta`, `B_\delta=2^{\delta/2}J_\delta`, residual `-2^{\delta/2+1}K_\delta` | established derivations, independently re-derived for this proposal and confirmed numerically at `O(s)` (worst `5.0\times10^{-4}` / `9.1\times10^{-3}`) |
| 14 | The four literature records (Mazzeo-Vertman, Vertman, Bahuaud-Dryden-Vertman, Gilkey-Kirsten-Vassilevich) exist and concern the stated subjects | established (verified live this run); see the caveat below |
| 15 | "Nobody treats an interface hypersurface that passes through the edge or conical stratum" | **not independently verified** - an absence claim from scout 20261214-0446 ("verified at abstract level"); this run verified the four records, not the absence |
| 16 | Mapping the edge-calculus machine onto the NAMCG cover (blow-up of `\Sigma`, cross-section circle, transmission datum, indicial roots from the cross-section spectrum) | **conjecture / mechanism** - the scout's own reading, explicitly "mine and not a theorem" |
| 17 | The general-direction area/log statement is unconditional in the bosonic sectors | **conditional on L**; this package does not discharge L |

Two invalid-inference guards observed. The cone of model M is the cone of the
*chart* in the Poisson limit (appH L2303), not the emergent metric, so nothing
here is a result about the emergent geometry. And the C3 expansion is computed
from the model kernel (**) without assuming L; L is not inserted into any
calculation, so no check is an assumed target returned as an output.

## Proposed changes

**No manuscript change is proposed in this round.** The package is a
verification record for a target whose missing input is analytic, not textual.
Integrating a model-level numerical check next to appH L2979 would add a
consistency check, which by rule 3 is not closure, and the smallest text that
accurately records the result is not yet determined: the check constrains the
*mechanism* of L on a maximally symmetric model and says nothing about the
expansion's existence on the actual cover. Proposing text anyway would risk
reading as scope closure.

What is recorded instead, and what a later round could carry if the author or
gatekeeper wants it integrated:

1. *The extension is not free.* Model M's cone kernel is the heat kernel of the
   cone Laplacian on the branch regular at `m=0` (appH L2330), i.e. the
   Friedrichs-type extension. Vertman's non-Friedrichs "exotic" trace terms
   (arXiv:1301.7290, verified) show that a different extension at the stratum
   changes the expansion. The frontier edge's missing input (ii) - "the choice
   of extension at `\Sigma` is a prescription not recorded as fixed" - is
   therefore sharper than recorded: the model package *identifies* which
   extension the current cone-kernel record implicitly uses, and the general
   case must say so explicitly.
2. *The obstruction is located.* It is not the parity count (A3, C1-C4 verify
   it), not the kernel normalisation (B1a-B1e), not the expansion shape (C3
   gives it in closed form). It is the existence of an operator on the cover
   with slice-jumping coefficients whose small-`s` expansion has the stated
   form, which requires naming that extension and controlling the interface.

A candidate minimal insertion, **DRAFT, not anchored, not for integration**
until it goes through a normal round with a gatekeeper `ACCEPT`: insert-before
the unique heading `\paragraph{Dirac fields and the reflection of the slice
(conditional; not closure).}` at appH L2985 (verified to occur exactly once),
one scoped paragraph stating (1) and the classification of L's analytic
existence as unresolved, closing with the standard scoped status sentence.
Nothing else in `chapters/` is touched.

### Scope limits

- **Rule-1 flag (unchanged).** The `c_{--}=0` directions already attain every
  `(\mathsf A,\mathsf Y,\mathsf Z)` value (appH L2972-2977). Success on this
  edge would make only the *general-direction* area/log statement unconditional
  in the bosonic sectors. It does not close Problem B.
- **Problem B stays `OPEN` / `CRITICAL PATH` / `PROGRAMME CONDITIONAL`.** No
  status, priority or completion label is changed or proposed.
- **No closure by scope (rule 3).** A model-level numerical verification is a
  consistency check. It is not a derivation of L, not a derivation of the
  Missing step, and not a discharge of any assumption.
- **The analytic existence of L is not recorded as fixed.** review-216-r2
  records "Not independently verified: the analytic existence of the expansion
  in L (stated as an assumption)". Scout 20261214-0446 Route 1 records that
  the self-adjoint extension at `\Sigma` must be named. Both statements stand.
- **Bosonic sectors only.** The Dirac half of L (appH L2994) is inside the same
  assumption but is not exercised by Checks A-C; the tensor-fibre grading law is
  what is verified.
- **Spacetime remains emergent.** Model M is a chart-level cone in the Poisson
  limit. Nothing here promotes it to a fundamental metric.

## Verification scripts

| Path (under `proposals/232-b-locality-L-polyhomogeneous/`) | Bytes | sha1 | What it checks |
|---|---|---|---|
| `verify232_r1.py` | 29,356 | `749792e670101d4fcec6c99619290a7fafb037f7` | Checks A (5), B (6), C (10) |
| `verify232_r1_output.txt` | 3,899 | `906ded1642cad2df8bf38477fd14522d5b333a3c` | full stdout, 21 PASS / 0 FAIL |

Both files are LF (0 CRLF). `verify232_r1.py` compiles (`py_compile`). No file
outside this proposal folder was created or modified.

### Reproduction pack

Re-run from the repository root:

```
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python proposals/232-b-locality-L-polyhomogeneous/verify232_r1.py
```

Expected invariant output, in order:

- exit code `0`;
- exactly 21 lines beginning `PASS`, zero lines beginning `FAIL`;
- final line `VERIFY232-R1 A+B+C: 21/21`;
- the numeric invariants, which must reproduce to the digits shown:
  `B1b-i worst rel 8.68e-16`; `C1 worst |T|/T_|a| = 2.41e-17`;
  `C2a worst 2.91e-16`; `C2b worst 1.06e-15`;
  `C3a worst |sT-A|/A over grid = 2.94e-03`;
  `C3b worst rel at s=3e-4 = 5.00e-04`;
  `C3c worst |dqR|/|qR| = 9.08e-03`;
  `C4a worst 3.02e-16`; `C4b worst rel = 2.97e-17`;
- the closed-form values, verifiable by hand: `A_0(n=2)=0.5`,
  `A_1(n=2)=\sqrt\pi/4=0.44311346`, `A_2(n=2)=0.5`;
  `J_0(n=2)=-1/8`, `J_2(n=2)=-3/64`; `B_0(n=2)=-1/8`, `B_2(n=2)=-3/32`.

The thread-capped invocation is required: an uncapped run once died with an
OpenBLAS memory-allocation error under parallel thread pressure (a transient
environment failure, not a mathematical one). Some `IntegrationWarning` lines
on stderr (roundoff, subdivision limit) are expected and do not affect the
verdict; stdout is the record.

`-v` prints the full C3/C4 tables: `A`, `J`, `B`, `q_B(3\times10^{-4})`, `q_R`
and `-2^{\delta/2+1}K_\delta` for each `(n,\delta)`.

**Re-run confirmed this round** at the pins above: 21/21, exit 0, every numeric
invariant identical to the recorded output file.

**Known cosmetic defect (not fixed, pin preserved).** The Check-C header
comment at `verify232_r1.py` L250-255 still carries the pre-correction
normalisations `A_\delta=n\Gamma((\delta+2)/2)/(8\pi)` and
`B_\delta=(2^{\delta/2}/(4\pi))J_\delta`. The executable code (L433, L470-471),
the module docstring (L18-19) and the C3 derivation comment (L393-400) carry
the corrected forms used in this proposal, and the recorded output matches them
(`A_0(n=2)=0.5`, not `0.5/(4\pi)`). The comment fix is a one-line change with
no recomputation; it is left undone here so that the two pins above stay
auditable.

## Decisions Taken

These are routine choices that change no status, priority, completion label,
Chapter 17 scope, critical-path set or core assumption.

1. **Check D deferred.** The dispatch limits this run to `proposal-r1.md`. The
   `n=1` plane-interface counterpart is recorded as an optional consistency
   follow-up in "Remaining open step", not performed. Rejected alternative:
   adding it now, which would have delayed the record past the point where the
   verification pack is already complete and pinned.
2. **No manuscript text proposed.** Reason and consequence are in "Proposed
   changes". Rejected alternative: integrating a "verified at model level"
   sentence next to appH L2979, which would read as scope closure on a
   consistency check (rule 3) and would need its own anchored round.
3. **Model M is the maximally symmetric cone cover.** Chosen because it is the
   only setting in which the insertion trace (**) is computable in closed form
   while still carrying the two features L actually turns on: the cone angle
   `2\pi n` of appH L2303 and the `2n` alternating interface sectors. Rejected:
   a radially varying `F`, `b` background, which would remove the `\psi`
   independence of the diagonal kernel (B1c) and with it the cancellation
   mechanism the checks are meant to isolate.
4. **Bosonic sectors only.** The edge's `requires_symbols` names the bosonic
   sectors, and the tensor-fibre grading law is what appH L2979 states. The
   Dirac half (appH L2994) is recorded as inside the same assumption but not
   exercised. Rejected: extending Checks A-C to Clifford-graded data, which
   would need the `\gamma_5` lift machinery and would mix two assumption
   classes in one verdict.
5. **The stale comment in `verify232_r1.py` L250-255 is left in place.**
   Fixing it would break the `749792e6` script pin and the `906ded16` output
   pin that the reproduction pack cites. Rejected: editing and re-pinning,
   which would destroy the auditable record of what the previous five agents
   produced. The defect is comment-only and is disclosed in the proposal.
6. **C3 coefficients re-derived, not copied.** `A_\delta`, `B_\delta` and the
   residual were re-derived from (**) independently of the script (see "Check
   C"), so the proposal does not inherit the four normalisation bugs that were
   found and fixed in the script's own history.
7. **Literature cited at record level only.** The four arXiv records were
   fetched live and are cited as existing works on the stated subjects. The
   Bahuaud-Dryden-Vertman "blown-up heat space" sub-claim and the
   Gilkey-Kirsten-Vassilevich "only the leading symbol is continuous" sub-claim
   are **not** confirmed by the abstracts and are marked unverified. The
   absence claim ("nobody treats an interface through the edge stratum") is
   the scout's, not independently verified. No BibTeX entry is proposed, since
   no manuscript change is proposed.
8. **Section layout.** The CLAUDE.md mandated headings are used in order; the
   dispatch's items (i)-(vi) are mapped as follows: (i) Result + Target and
   status; (ii) Research and reasoning / "Setup and notation"; (iii) the same
   section plus Claim classification; (iv) Verification scripts; (v) "Scope
   limits" under Proposed changes; (vi) Remaining open step.

## Milestone assessment

**Routine - no milestone trigger applies.**

- Trigger 1 (derives an important remaining step) does **not** apply: the
  remaining step is the analytic existence of L, and this package does not
  derive it. What is derived is the *consequence* of L on a model.
- Trigger 2 (new no-go ruling out a class of routes) does not apply: no route
  is ruled out. The literature check narrows what is available, it does not
  exclude a mechanism.
- Trigger 3 (a merged claim is wrong) does not apply: the manuscript text at
  appH L2979 and L2994 is correct as it stands. The only defect found is a
  stale comment inside a verification script in this proposal folder.
- Triggers 4 and 5 do not apply: no status, priority, completion classification,
  critical-path set or core assumption is changed or proposed.

MILESTONE.md lists "consistency checks, toy-model calculations, restatements
with sharper scope" as routine. Model M is a toy model of the cover and Checks
A-C are consistency checks on its mechanism, so this package is correctly
classified as routine. It is offered as progress on the chain-3 head edge, not
as a milestone.

## Status-label recommendation

**None. No label is changed, and none is proposed.**

The critical-path set was re-derived from the two controlling sources on this
run. Chapter 17 marks CRITICAL PATH at L123, L140, L330, L378, L395, L404,
L475 and L498, and keeps D OPEN and CRITICAL PATH at L344 and L740; the
problem-ledger appendix carries eight `Status: OPEN. Priority: CRITICAL PATH`
labels (appH L16, L2203, L3023, L3259, L4303, L4556, L5793, L6439) and three
OPTIONAL labels (L6004, L6130, L6275), matching the set A, B, C, D1, E,
F, G-derived and N, with H, I, J optional. This agrees with CLAUDE.md rule 1
and with the Chapter 17 passages read at L121-137, L671-676 and L693-735.

Problem B is unchanged: `OPEN` / `CRITICAL PATH` / `PROGRAMME CONDITIONAL`
(appH L2202-2205). This package produces no evidence bearing on any label.

## Author decision needed

**None.** Every choice made here is routine and is recorded under "Decisions
Taken". In particular, no structural change to the NAMCG core is proposed, no
critical-path dependency is made optional, and no route to a non-emergent
spacetime is entertained: model M is a chart-level cone in the Poisson limit.

One item is flagged for the author's awareness without being a decision: the
optional DRAFT insertion described under "Proposed changes" would need the
author's go-ahead to become an anchored proposal, because it is a new
manuscript paragraph. It is not recommended as a priority, since the package's
value is the localisation of the obstruction rather than the text.

## Remaining open step

The original target - a proof of L - stays open. What remains, in order:

1. **The analytic existence of L (the missing input).** A theorem that the
   operator on the `n`-sheeted cover with coefficients jumping across `\Sigma`
   admits a small-`s` expansion of the stated polyhomogeneous form. This
   requires (a) naming the self-adjoint extension at `\Sigma` - the frontier
   edge's missing input (ii), which item 1 above sharpens by identifying the
   Friedrichs-type branch that the current cone-kernel record implicitly uses
   and by noting that Vertman's non-Friedrichs exotic terms make the choice
   consequential - and (b) controlling the interface, where the verified
   literature set has no entry: no paper in the verified set treats an
   interface hypersurface passing through the edge or conical stratum.
2. **The scout's model-class sub-step**, which is the natural next package and
   is the only route in scout 20261214-0446 with a rigorous published machine
   behind it: the model operator `-∂_r^2-r^{-1}∂_r+r^{-2}L_J` with `L_J` a
   Sturm-Liouville operator on `S^1_α` carrying a piecewise-constant jump at
   two antipodal points, whose spectrum and tip extension are explicit, so
   that the indicial roots and any new exponents can be recorded. The scout
   rates this moderate for a model-class theorem, low for the general case,
   and explicitly *not* a breakthrough, because it leaves the coefficients.
3. **Check D (optional consistency follow-up).** The `n=1` plane-interface
   counterpart of Check C: the same insertion-trace reduction on a flat
   two-half-space geometry, where the interface does not pass through a
   conical stratum. It would test that the vanishing mechanism is not an
   artefact of the cone. Not performed in this run.
4. **The `d=1` `\Sigma`-datum** along `(-,-)` directions (review-216-r2 avenue
   3, review-217-r2 avenue 4), which is what an actual computation of the
   surviving odd-dimension term would need. appH L2979 records that the
   `(-,-)` part has nonzero data of dimension one in the class.
5. **The comment correction** at `verify232_r1.py` L250-255, one line, no
   recomputation, to be applied together with a re-pin if a later round edits
   the script anyway.

None of 1-5 is started. Per the dispatch, this run's deliverable is
`proposal-r1.md` only.

## Special instructions for the gatekeeper

**Scope of what is claimed.** Only this: on a maximally symmetric model of the
replica cover, the reduction of L to an insertion trace, the grading law L
consumes, and the resulting even-dimension cancellation are correct, and the
expansion shape is available in closed form. Nothing about the existence of
such an expansion on the actual cover is claimed.

**Must not be asserted.**

- That L is proved, or that its analytic existence is established, or that the
  extension at `\Sigma` is fixed.
- That the general-direction area/log statement is unconditional. It remains
  conditional on L.
- That Problem B is advanced toward closure. Rule 3 applies: a model-level
  numerical check is a consistency check.
- That the Dirac sectors are covered. They are inside the same assumption
  (appH L2994) but are not exercised here.
- That any cited paper supports the NAMCG step. The four records are cited as
  existing works on their stated subjects; the mapping to NAMCG is the scout's
  conjecture, not a theorem.
- That the absence of a covering paper in the literature is established.

**What to re-check.**

- The Weber derivation in "Check B / B1b-i". It is an exact identity and the
  proposal gives the full exponent accounting; note in particular that the two
  Gaussians must be pulled out separately as `e^{-x^2/(4s)}` and
  `e^{-y^2/(4t)}`, which is the step where an earlier shorthand was loose.
- The three C3 coefficients in "Check C / C3". They are re-derived here from
  (**), independently of the script, and should be re-derived again from
  scratch; the script's own history contains four normalisation bugs that were
  found and fixed, so the corrected forms (`A_\delta=n\Gamma((\delta+2)/2)/4`,
  `B_\delta=2^{\delta/2}J_\delta`) deserve independent confirmation rather
  than trust in the recorded output.
- The stale comment at `verify232_r1.py` L250-255 versus the executable code
  at L433 and L470-471. Confirm that the code, the docstring and the recorded
  output agree with each other and with this proposal, and that the comment is
  the only inconsistent artefact.
- The line-number discrepancy flagged under "Source reading". The frontier edge
  record and the dispatch brief carry stale `appH` line references for items
  215/216; the quoted text matches, the numbers do not.
- The reproduction pack, run at the two pins above with the thread-capped
  invocation.
