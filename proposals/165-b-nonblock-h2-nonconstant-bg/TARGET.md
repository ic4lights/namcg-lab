# Target 165-b-nonblock-h2-nonconstant-bg

## Edge (frontier, chain 3, rank 10, state untried at dispatch)

`B.nonblock-h2-nonconstant-bg` — review-144-r2 open avenue 3, verbatim: "Relax (h2): a
nonconstant rotation-invariant background." Second naming: review-146-r1 avenue 1 ("Relax
(H2): a nonconstant rotation-invariant background, e.g. the 141 radial F."). Post-88 head
note: review-163-r1 ranked avenue (i): non-constant `Theta-bar` backgrounds beyond the
stated expansion. Stored hazards: `reports/adversary/adversary-P-20261129-1258.md` F1-F3
(named tests answered in `proposal-r1.md`). `missing_inputs`: "a first-order expansion
about a nonconstant background with delta rho = 0 directions: nothing upstream supplies
it".

## Problem B ledger state (quoted from the live source, unchanged by this package)

`Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.` Missing step,
verbatim opening: "Derive from the microscopic dynamics the entanglement-stationarity
condition \(\delta S_D=0\) for the allowed fixed-volume variations, and establish the area
contribution and its relation to the \emph{emergent} metric without presupposing that
metric or the fluctuation split of Chapter~5." This package closes nothing for Problem B;
it supplies the first-order \(\Sigma\)-data that the recorded constant-background
statements leave unsupplied.

## What this package computes

First-order expansion about a NON-constant rotation-invariant background of the block
class, \(\Theta^{12}=1/F(r^2)\), \(\Theta^{34}=1/b(x^3,x^4)\), \(f=F\) radial (the 141
radial profile), along the block-diagonal path
\(f_t=F(1+tQ(r^2))\), \(b_t=b(1-tQ(r^2))\), for which \(\rho_t=Fb(1-t^2Q^2)\) exactly, so
\(\delta\rho=0\) to ALL orders in \(t\) while the area density varies,
\(\partial_t\sqrt{G_\Sigma}|_0=-2Qb^2\). Output (headline, verified symbolically for
general profiles and pinned on explicit profiles):
\(\partial_t[\sqrt{G_\Sigma}\operatorname{tr}E]|_0 = 32\,Q(0)\,b^2\,F'(0)/F(0)^3\) on
\(\Sigma=\{x^1=x^2=0\}\), equal to \(-16F'(0)/F(0)^3\) times the area-density variation
and to \(8Qb^2\) times the \((1,2)\)-block part of \(\Box_G\ln\rho|_\Sigma\). This is the
first \(t\)-derivative at \(t=0\) of the \(\Sigma\)-density
\(\sqrt{G_\Sigma}\,\operatorname{tr}E\) of the connection-sector Laplace endomorphism (the
object the recorded \(-\frac1{12}(\frac1n-n)\operatorname{tr}E\) log contact consumes),
evaluated on \(\Sigma\), for general \(F,b,Q\) and confirmed on explicit profiles.

## Hypotheses (exact class of the result)

Poisson limit; block class with \(f\) radial (Jacobi identity forces the block
dependence); Gaussian order one-loop Laplace-type heat-kernel data; Euclidean section
\(\eta=\delta\); first order in \(t\) about the nonconstant background; \(n_D=0\)
(bosonic); regularity of \(F,b,Q\) and their derivatives at \(\Sigma\). Path status,
stated exactly: the path is block-diagonal with \(\delta\omega_{i\beta}=0\); the
background bivector is Poisson (verified, all Schouten components), and the path is
Poisson for constant \(Q\) (verified for all \(t\)), but for nonconstant \(Q\) the
Schouten component \(N_{134}(\Theta(t))=2x^2Q'(r^2)/(bF)\,t+O(t^2)\) (verified; probe,
V9 closed forms pinned via pretest2/3) so \(\Theta(t)\) leaves the Poisson locus at
\(t\neq0\) and \(J_1\) is the first variation
of the \(\Sigma\)-density of the fixed functional \(\operatorname{tr}E\) in the
block-diagonal direction (a legitimate chain-rule derivative at the Poisson point
\(t=0\)); the path is not asserted to be the full rotation-covariant \(\varpi\) ansatz
with its \(B_\beta\)-cross terms, and mixed-component \(\delta\rho=0\) directions are not
computed. The density at constant \(F\) is first-order stationary at \(\Sigma\) (verified)
but NOT exactly \(t\)-invariant beyond first order (verified nonzero \(d/dt\) at
\(t\neq0\)); all structural statements are first-order. Not claimed beyond this class: no
statement about the full replica, the wedge algebra, Lorentzian section, Dirac content,
\(\kappa_X\)-weighted supply, second order in \(t\), or the emergent metric.

## Live pins at dispatch

- `chapters/appH-microscopic-proofs.tex`: sha1 `c43583c5243602236c80800b0b2267ba0fcdbd4f`,
  1,033,328 bytes (re-pinned by the generator before splicing).
- Insertion anchor (unique, verified binary): line
  `\paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}`,
  offset 274573, line 1215, preceded by CRLFCRLF; payload inserts immediately BEFORE it.
- Boundary kept: the 163 paragraph above (`... change no status label, and close nothing in
  Problem~B.`) and the Nearest published paragraph below stay untouched.

<!-- patch4 applied: V9 closed form (b F); P2 polynomial verbatim -->
