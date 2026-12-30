# Proposal 326-a-darboux-lift-relaxation, round 1

Dispatch: advance Problem A route-(b) Missing-step sub-problem 1 (frontier edge
`A.route-b.constant-block-restriction-lift`, rank 1 / `next_1` post335, state
`attempted-partial` — frontier records are pointers, never authority) by pursuing
the top two relaxations of the package-325 review (review-r2 (325) L110-118,
esp. L118: "(1) and (2) are the two I judge most promising, because each removes
an *input* rather than adding a hypothesis"): (1) remove the selection input,
(2) upgrade the centre from transported to derived on the dressed tuple.

## Result

Both relaxations are delivered as bounded positive derivations inside the class
of package 325 (coordinate matrices within Hilbert–Schmidt distance of a Darboux
tuple, smooth first-order profile `b`, first order in the background gradient,
`eps` small, Euclidean signature). Neither closes sub-problem 1: the state
identification, orders beyond the first and the general class remain open.

**(1) Selection-free construction (relaxation 1 delivered).** The five-ingredient
construction (slice, cut, momenta, state, centre — appH L3568-3615) is a function
of the first-order profile `b = A - dG` alone: a verbatim text audit shows none of
the ingredients invokes the selection (verify Part E, checks E1-E5), and the
derived orbit-covariance laws show the construction applies at every gauge-orbit
point of the constant block:

- the slice moves to the graph of height `-eps (theta_0 b)_2 + eps (theta_0 dl)am_2 + O(eps^2)`
  (B5: Newton-solved heights at eps = 0.02/0.01, deviation ratio 3.76, consistent
  with an O(eps^2) correction), in line with the corpus's own record that "the
  gauge orbit moves the slice to a graph of the same first-order form, with
  F=dA invariant" (appH L3572-3573);
- the implicit-function nondegeneracy `1 + eps d_2 (theta_0 b)_2` changes by
  O(eps) — exactly `eps * th1 * d_1 d_2 lam` in the verify convention (B1a,
  symbolic) — and stays nonzero for eps small (B1b: min 0.9952 > 0.9 on a
  4000-point grid at both orbit points), so the slice ingredient applies at every
  orbit point;
- the cut transport formula (appH L3583-3587) applies verbatim to the
  orbit-shift profile `-theta_0 dl`am (D3: first-order boundary formula with exact
  Newton endpoints, deviation ratio 4.04), and the symmetric difference of the two
  cuts lies inside the pointwise layer `eps ||theta_0 dl`am(y)||_2` (B6: 300,000
  samples, 45 crossings, max d/layer-width 0.804 < 1);
- the relabelling Jacobian density is orbit-invariant at first order,
  `div(theta_0 dl`am) = 0` (B2, antisymmetry against the Hessian, symbolic), and
  canonical: `div(theta_0 b) = (1/2) theta_0 F`, `F = dA` (B3 symbolic; B3b
  control pins the factor 1/2);
- the dressed gauge derivative itself shifts by a genuine second-order operator,
  `D^{G+lam}_mu - D^G_mu = -i eps theta_0 theta_0 (dd lam) d` (B4 symbolic from
  the symbol definitions; B4b control: constant lam gives zero shift).

The selection (the S_h-minimiser, corpus notation appH L2245-2445) therefore buys
canonicity — to first order the selected tuple depends on `A` only through the
curvature `F` (corpus record appH L2278) — and not constructibility: the
construction is a function of `b` alone, and the tuple may be any Darboux tuple on
the orbit of the constant block within the stated regime.

**(2) Derived centre (relaxation 2 delivered).** The centre of the subalgebra
commuting with the dressed linearised gauge generator is no longer carried along
from the constant block: the lifted one-particle data (graph restriction with the
induced density and the Weyl-transported symplectic form — 325 ingredient (iii),
appH L3589-3597) satisfy the hypotheses of the constant-block centre theorem
(appH L3001-3003) at first order (closedness of the lifted test space from the
induced density bounded above and below for smooth `b` and eps small; the dressed
gauge derivative is a first-order differential operator with smooth coefficients —
C2 decomposition), and the CCR linear algebra re-run on them (D1a-f, finite model
rank 2 in R^7, with two controls) gives the centre as the momenta smeared in the
closure of the projection of the range of the dressed gauge derivative
`i theta_0^{alpha beta} d_alpha sigma^mu d_beta` onto the relabelled cut. The
structural formula is the corpus theorem's (appH L3002) and 325 ingredient (v)
(L3607-3610); what is new is the warrant: hypothesis verification plus re-run, not
transport. The first-order integration by parts of the dressed derivative against
the flat density produces the formal adjoint `-D^G - i eps (div V)` carrying the
density weight (D2 symbolic, residual 0; D2b control fires; D2c periodic
quadrature |lhs-rhs| 2.22e-16 with |lhs| 9.87e-01, non-vacuous), and the boundary
term is the dressed normal electric flux — the flux identification derived at
first order, with the corpus caveat "formally, modulo the generators that vanish
on the boundary" preserved verbatim (appH L3003, L3610-3612). The payload states
the confluence distinction: this is the Gauss-law centre of the lifted algebra,
not the electric centre of the connection sector on the bare noncommuting
matrices (fence appH L3612-3615; the sibling edge
`A.nonconstant-background-joint-J-calculus-centre-gauge-invariance` is untouched;
the two edges are not merged).

**(3) Moyal-remainder sharpening** (cost refinement of appH L3621): the remainder
beyond the Poisson part of the dressed commutator has no theta_0^1 term (Poisson
exact at first order — C4a) and no theta_0^2 term, the cancellation of the second
being universal because the Moyal commutator is odd in theta_0 (C4b), and its
first term, linear in the dressing, is of order theta_0^3 (C4c-C4e; control: the
undressed linear symbol has vanishing remainder). For symbols of degree at most 2
the commutator equals the Poisson bracket exactly (C1 residual 0 — re-verification
of the corpus records appH L3566-3567 and L3606-3607; control C1b: degree-3 sigma
fires with residual -3 i theta^3/2).

**Not established.** The state prepared by the background dynamics (ingredient
(iv), appH L3598-3604 "The identification of this state with the state prepared by
the background dynamics is not constructed here") is not constructed; general
non-Darboux / square-integrable backgrounds, orders beyond the first, and the
general matrix-to-modular map (Missing-step sub-problem 2) are untouched. Neither
sub-problem is part of the statement of Assumption~\ref{ass:dictionary}, and the
two do not meet the item by themselves (appH L3653-3655). Problem A remains
`Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion:
PROGRAMME CONDITIONAL.` (appH L15-17). No label change is proposed. Milestone
assessment: none (see below).

**Artifacts.** One LaTeX paragraph payload ("Orbit covariance and the dressed
centre in the Darboux class.", 3,379 B CRLF, 55 lines) with a full certificate
chain: payload guards CLEAN with 22 positive controls fired; G1 (anchor
uniqueness, stem 9 / anchor 1, control raised), G2 (escape survival, control
fired), G3 (three load-bearing snippets verbatim, three perturbation controls
fired); independent POST recomputation by slicing; out-of-repo compile
certificate PASS (rc=[0,0,0,0]; undefined citations/references/multiply-defined
0; Overfull \hbox total 1, above 2pt 0, max 0.245pt; probe found once; 714 pages;
throwaway `git diff --check` clean with the trailing-space control fired).
Verification suite: 59 checks, 0 failures.

## Target and status

- **Problem.** Problem A (infrared dictionary), problem-ledger appendix entry at
  appH L12-19, read live: "Status: OPEN. Priority: CRITICAL PATH for the
  matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- **Original target.** ch17 `sec:ch17-done` item 1 (L721-723): "Problem~A:
  Assumption~\ref{ass:dictionary} is derived, or the chains of the other items
  are re-derived without invoking it. Renaming the same map does not meet this
  item." The label criterion (L713-718): the label applies "only if all the
  critical-path problems below are DERIVED", DERIVED meaning "no remaining
  assumed premise in the claimed chain".
- **The pursued clause.** Route (b) Missing-step sub-problem 1 (appH L3645-3648,
  read live): "constructing that algebra on nonconstant backgrounds, with its
  slice, canonical momenta, state and centre" — the Presentation-A algebra of
  `def:rhoD`. Frontier pointer: edge `A.route-b.constant-block-restriction-lift`,
  rank 1 (post335 `next_1`), state `attempted-partial` since ordinal 232 (package
  325 integration); the post335 record names the residual as the six ranked
  relaxations of review-r2 (325), of which this package takes the top two.
- **Dependencies.** review-r1 (324) L75: sub-problem 1 is "Upstream of **both**
  branches for the general target: without it there is no inclusion to identify.
  Heaviest construction, but the true gating step under the derivation-first
  directive." Standing caveat appH L3653-3655: neither sub-problem is part of the
  statement of `ass:dictionary` and the two do not meet the item by themselves.
  appH L3656-3661: the Problem F chain uses `ass:dictionary` to attribute the
  heat kernel to Presentation A; the Problem G chain requires a Presentation-A cut
  / `dM` identification without the assumption. Serial confluence guard: the cut
  half belongs to item 196 / proposal 282 and the sibling edge; not re-attempted
  here.
- **Critical-path set re-derived from the manuscript** (ch17 L720-752): A, B, C,
  D1, E, F, G-derived, N; Problems H, I, J remain optional within their stated
  scopes (L705, L764-765). Matches CLAUDE.md rule 1.
- **Classification: PROGRAMME-CONDITIONAL.** This is a bounded positive
  construction within the 325 class; it removes two inputs/refines one
  carried-along warrant but does not derive the original target of sub-problem 1
  (state, higher orders, general class remain open), still less of Problem A.

## Source reading

**Digest + targeted reads.** The compact digest was used for navigation; the tree
is dirty with the uncommitted, author-accepted package-325 integration, and
`make_digest --check` is vacuous on a dirty tree, so all pins were re-hashed live
(verify Part A pins sha256 of `chapters/appH-microscopic-proofs.tex`
(`efdfe5ba1fb98698...`, 1,816,389 B), `ch06` and `ch17`, plus 17 verbatim corpus
passages and the 9-stem anchor control). No full scan is claimed; protocol 3(c) is
not triggered — the payload changes no definition, assumption, scope statement or
status passage (it adds a bounded refinement paragraph and restates the existing
status unchanged in its closer, per the CLAUDE.md convention).

Read in full this package: appH L10-19 (Problem A ledger label); appH L2985-3044
(constant-block Gauss-law generator, centre theorem, flux identification, "the
centre is carried along, not fixed"); appH L3557-3664 (the whole 325 payload, the
costs sentence, the not-constructed list, the status closer, the Missing-step
anchor, both sub-problems, the standing caveat, the F/G dependencies); ch17
L705-764 (`sec:ch17-done` criterion and the full critical-path list);
`MILESTONE.md` (triggers 1-5 and the routine list); review-r2 (325) L100-139
(the "Transported, not derived" finding, the six ranked relaxations, the
disposition and certified bytes); review-r1 (324) L68-97 (the gating relation and
ranked relaxations); frontier.yaml entries for the edge (post335 bookkeeping,
`next_1` note, sibling-claims records — pointers only); `scripts/payload_kit.py`
guards section (regexes for the scope-sentence replacement);
`reports/ledger.md` L9966 (avenue pointer). Unreadable files: none.

## Research and reasoning

### 0. Setup and conventions (corpus, verified)

Notation as in 325: `theta_0` the constant antisymmetric Moyal matrix (block
diagonal in the tests, components `th1`, `th2`), `sigma^mu` the symbols of the
coordinate matrices in the Weyl calculus, `b = A - dG` the first-order profile
(appH L3565), the dressed slice coordinates `sigma^G_mu = y_mu + eps (theta_0
b)_mu`, the dressed gauge derivative `D^G_mu f = i theta_0^{alpha beta}
(d_alpha sigma^mu)(d_beta f)` (the corpus `ad^X_mu` form), the slice the zero set
of `J'_2 = sigma^2(J^Y)` (appH L3568-3571), the cut `1_{sigma^{-1}(R)}(J^Y)` with
relabelled region `R_eps = {y : y + eps theta_0 b(y) in R}` and boundary transport
formula `d/deps <phi, 1_{R_eps} psi>|_{eps=0} = -int_{dR} (theta_0 b . n) phi_bar
psi d sigma` (appH L3583-3587). The orbit shift is `G -> G + lam`, under which
`b -> b - dl`am; the verify script's symbol naming (`y1..y4` = coordinates 1..4,
`th1 = theta_0^{12}`, `th2 = theta_0^{34}`) is used below.

### 1. Relaxation (1): the selection is not invoked

**Audit.** The 325 text takes "the positive-definite form `h` and its selection"
as inputs (appH L3559-3560) and lists "the selection inputs" first among the
costs (L3621). The audit (E1-E5, verbatim counting against the live file) shows:
the slice ingredient is written with height `-eps (theta_0 b)_2` (E5: the formula
carries `theta_0 b`, never `h`); the cut transport formula carries `(theta_0 b .
n)` (E4); and the canonicity records are present in the corpus — "For
square-integrable `A` and `dG` its minimiser is unique" (L2266), "to first order
`Y-X` depends on `A` only through `F`, hence only on `C`; it is unchanged under
`A -> A + dl`am" (L2278), "the selection depends on `h` only up to a positive
factor" (L2300). The five ingredients' well-definedness uses the Darboux property
(one commuting tuple `J^Y`, whose spectral projections commute — appH L3573-3576),
not the minimiser property.

**Orbit-covariance laws** (each derived and checked; see Claim classification):

| object | orbit law | check |
|---|---|---|
| profile | `b -> b - dl`am | definition |
| slice height | `-eps(theta_0 b)_2 -> -eps(theta_0 b)_2 + eps(theta_0 dl`am)_2 + O(eps^2)` | B5 (Newton heights, dev 1.53e-05/4.07e-06, ratio 3.76) |
| IFT nondegeneracy | `1 + eps d_2(theta_0 b)_2` changes by `eps th1 d_1 d_2 lam` | B1a (symbolic, exact), B1b (openness: min 0.9952) |
| cut layer | symmetric difference inside `eps ||theta_0 dl`am(y)||_2` pointwise | B6 (300k samples, 45 crossings, max ratio 0.804) |
| cut transport | corpus formula verbatim at profile `-theta_0 dl`am` | D3 (exact endpoints, dev 4.11e-06/1.02e-06, ratio 4.04) |
| Jacobian density | `div(theta_0 dl`am) = 0`; `div(theta_0 b) = (1/2) theta_0 F` | B2, B3 (+B3b control) |
| dressed derivative | shift `= -i eps theta_0 theta_0 (dd lam) d` (2nd order) | B4 (+B4b control) |

The B1a result deserves emphasis because it corrected a working claim of mine
(Decisions Taken, item 2): the IFT nondegeneracy is NOT exactly orbit-invariant.
Antisymmetry of `theta_0` against the Hessian kills the full contraction
`theta_0^{ab} d_a d_b lam` (B2), but the IFT condition picks a single row of
`theta_0`, and a single row need not vanish: the correction is `eps th1 d_1 d_2
lam`, generically nonzero. The slice therefore MOVES under the orbit — exactly as
the corpus records at appH L3572-3573 — and what survives the shift is the
openness (nondegeneracy at eps = 0 is 1, so it persists for eps small by
continuity; B1b on the test profile). The payload states this correctly ("changes
by O(eps) and stays nonzero for eps small").

**Conclusion of relaxation (1).** Every ingredient of the 325 construction is a
function of `b` (and the fixed `theta_0`/Darboux-class data); under the orbit
shift each ingredient's defining data transforms by the laws above and the
construction remains well defined at every orbit point in the regime. The
selected tuple is not an input the construction consumes: it selects a canonical
representative (canonicity: first-order `Y - X` determined by `F` alone, appH
L2278), and the construction runs at any Darboux tuple on the orbit.

### 2. Relaxation (2): the centre derived on the dressed tuple

**The carried-along warrant being upgraded.** 325 ingredient (v) states the
dressed centre formula and records that the flux identification "is carried along
as at the constant block" (appH L3605-3612); review-r2 (325) L100-101 classifies
it: "Transported, not derived. ... Warrant is transport from the constant block
(appH L3001-3003, which itself records the identification as formal)."

**The constant-block theorem** (appH L3001-3003, verbatim above): for a closed
space `V` of test functions, the subalgebra commuting with every `G_eps(lam) =
E(D_eps lam)` is generated by the fields smeared in the orthogonal complement of
the range of `D_eps` in `V` and by all the momenta smeared in `V`; "Its centre is
generated by the momenta smeared in the closure of the projection of that range
onto `V`"; at the constant block the centre generators `E(1_R d psi)` are
"formally, modulo the generators with `psi` vanishing on `dR`, the normal electric
flux through `dR`". The theorem is CCR linear algebra for a linear operator `D`
on a closed `V`; nothing in it uses the specific form `D_eps lam = dl`am + eps
a_S Xi_s lam` (appH L2999) beyond first-order structure.

**Hypothesis verification on the lifted data (first order).** (a) The one-particle
space of the lifted algebra is the graph restriction of the constant-block
one-particle space with the induced density (appH L3596-3597); for smooth `b` and
eps small the induced density is `1 + O(eps)`, bounded above and below by
continuity and positivity at eps = 0, so the lifted test space is closed and
L^2-equivalent to the constant-block space. (b) The Weyl identification is an
isometry up to the constant `(2 pi)^{-2} |Pf theta_0|^{-1}`, "so the
constant-block symplectic form transports" (appH L3589-3591, corpus record).
(c) The dressed gauge derivative is a first-order differential operator with
smooth coefficients: C2 decomposes it numerically (residual 4.24e-12) into the
constant-block part `i theta_0^{mu b} d_b` (C3: eps = 0 reduction, residual
7.20e-13) plus the correction `i eps theta_0^{ab} theta_0^{mu nu} (d_a b_nu)(d_b
f)` — a first-order operator with smooth coefficients for smooth `b`. Hence the
linearised generator acts as the constant-block Gauss operator plus the
background-gradient correction, exactly for symbols of degree at most 2 (appH
L3605-3607; the underlying Moyal fact re-verified as C1), and the hypotheses of
the constant-block centre theorem hold for the dressed data at first order.

**The re-run.** With the hypotheses in place, the CCR linear algebra (commutant
condition `<f, D lam> = 0` for all lam; centre condition: central momenta
orthogonal to the commutant fields' space) re-runs verbatim with `D_eps -> D^G`
and `V -> ` the relabelled-cut space. The finite model D1a-f (fields and momenta
in R^7, `D : R^3 -> R^7` of rank 2) verifies the mechanism: commutant pairing
5.66e-16 (D1b) with the outside-complement control firing at 3.50 (D1c); centre
pairing 5.55e-16 (D1d) with the outside-range control firing at 6.97e-01 (D1e);
centre dimension = rank D = 2 (D1f). The model exercises the case range(D)
subspace V, where the projection is the identity; the projection case in general
("closure of the projection of that range onto V") is the corpus theorem's own
generality (appH L3002), which the dressed statement inherits — the payload's
centre sentence now carries the projection wording explicitly (matching appH
L3608-3610; this session's amendment, Decisions Taken item 9). Result: centre =
momenta smeared in the closure of the projection of the range of the dressed
gauge derivative onto the relabelled cut — **derived** (hypotheses verified +
linear algebra re-run), not carried along.

**First-order adjoint and flux.** The integration by parts of `D^G` against the
flat density, in the 2D model `D^G = i th d_2 + i eps (V_1 d_1 + V_2 d_2)`,
gives the exact symbolic identity `w D^G(psi) - adj(w) psi = d_1(F_1) + d_2(F_2)`
with `F_1 = i eps V_1 w psi`, `F_2 = i th w psi + i eps V_2 w psi` (D2 residual
0) and `adj = -D^G - i eps (div V) * w` — the density weight `w` is load-bearing
(the omission leaves residual `i eps (div V) psi w`, pinned by control D2b). The
periodic quadrature D2c verifies the pairing identity `int w D^G psi = int adj(w)
psi` to 2.22e-16 with |lhs| 9.87e-01 (complex comparison; a real cast would be
vacuous since `D^G = i L` is purely imaginary for real data — Decisions Taken
item 4). On a domain with boundary the divergence theorem turns `F` into the
boundary term, which is the dressed normal electric flux: the flux identification
is derived at first order, keeping the corpus caveat — "formally, modulo the
generators that vanish on the boundary" (appH L3003) — verbatim in the payload.

**Confluence distinction.** The payload states: "This is the Gauss-law centre of
the lifted algebra; it is not the electric centre of the connection sector on the
bare noncommuting matrices." The fence at appH L3612-3615 (those objects "are not
constructed here") and the sibling edge's ownership of that half are respected;
no attempt is made to construct the bare electric centre.

### 3. Moyal-remainder sharpening

The Moyal product series `f star g = sum_n (i th/2)^n/n! B^n(f,g)` with
`B = d_{x1} d_{y2} - d_{x2} d_{y1}` gives, under the x/y swap, `B^n(g,f) =
(-1)^n B^n(f,g)`, hence the commutator is ODD in theta: only odd `n` survive.
Consequences verified symbolically (C4a-e, rich profile `sigma = x1 + epsn sin(0.7
x1) cos(0.5 x2)`, `f = x1^3 + x2^3 + x1^2 x2`): the remainder beyond the Poisson
part has zero `th^1` coefficient (C4a), zero `th^2` coefficient — universal,
profile-independent (C4b) — and nonzero `th^3` coefficient (C4c: `i(0.03125 sin(0.7
x1) sin(0.5 x2) + 0.1295 cos(0.7 x1) cos(0.5 x2))` per unit epsn), linear in the
dressing amplitude (C4d: `c3(2 epsn) = 2 c3(epsn)`, residual 0), vanishing for the
undressed linear symbol (C4e control). For degree-2 sigma and general cubic f the
commutator equals the Poisson bracket exactly (C1 residual 0 — third and higher
x-derivatives of a quadratic symbol vanish, killing all `n >= 3` terms, and the
`n = 2` term cancels by oddness); degree-3 sigma fires (C1b residual `-3 i
theta^3/2`). This sharpens the dropped cost at appH L3621: the remainder the
construction drops starts at `theta_0^3` (not `theta_0^2`) and its second-order
cancellation is universal.

### 4. Corrections to my own working claims (honest record)

Three working claims of mine were corrected during verification, all BEFORE any
proposal text existed; none touches merged corpus text:

1. **IFT invariance (B1).** Working claim: the IFT nondegeneracy is exactly
   orbit-invariant. False: the correction `eps th1 d_1 d_2 lam` is a single row of
   `theta_0` against a Hessian — antisymmetry kills the full contraction, not a
   single row. Replaced by B1a (correction formula) + B1b (openness). The corpus
   record appH L3572-3573 ("the gauge orbit moves the slice") is consistent with
   the correction and was inconsistent with the false claim.
2. **Moyal remainder order (C4).** Working claim: the remainder starts at
   `theta^2`. False: the commutator is odd in theta universally, so `theta^2`
   cancels and the remainder starts at `theta^3`. Restructured as C4a-e with a
   rich profile (the original `sin(x2)`-only profile was degenerate: all
   `x1`-derivatives beyond first order vanish and the remainder died).
3. **Adjoint density weight (D2).** Working formula omitted the factor `w`:
   `adj = -D^G(w) - i eps div V`. False: the correct adjoint carries the density
   weight, `-D^G(w) - i eps (div V) w`; the omission leaves a nonzero residual,
   pinned by control D2b.

### 5. Comparison with the original target

Sub-problem 1's original target is the algebra "with its slice, canonical
momenta, state and centre" (appH L3645-3648). After 325 + this package, within
the stated class and at first order: slice — constructed (325) and orbit-covariant
(this package); canonical momenta — constructed (325, ingredient (iii)) and the
CCR data verified to satisfy the centre theorem's hypotheses; state — restriction
constructed (325, ingredient (iv)) but the identification with the dynamically
prepared state remains NOT constructed; centre — formula carried along (325) and
now DERIVED at first order with the flux identification derived modulo the corpus
caveat. The class remains bounded (first order, smooth `b`, Darboux, eps small,
Euclidean); the item as a whole is not met (appH L3653-3655), and Problem A
remains OPEN / PROGRAMME CONDITIONAL.

## Claim classification

| # | claim | classification |
|---|---|---|
| 1 | the five ingredients' texts are b-parametrised and invoke no selection (E1-E5 audit) | established (corpus-text audit; reading checks — gatekeeper re-check requested for hidden selection dependence) |
| 2 | orbit shift `b -> b - dl`am`; `div(theta_0 dl`am) = 0`; `div(theta_0 b) = (1/2) theta_0 F` | established identities (B2/B3 symbolic; double-sum convention with 1/2, B3b pins the factor) |
| 3 | slice height shift law `-eps(theta_0 b)_2 + eps(theta_0 dl`am)_2 + O(eps^2)` | established-within-class (symbolic from the graph equation; B5 numerical first-order verification, O(eps^2) remainder not bounded beyond the ratio test) |
| 4 | IFT correction `= eps th1 d_1 d_2 lam`, O(eps), generically nonzero | established identity (B1a symbolic) |
| 5 | IFT nondegeneracy stays nonzero for eps small | established-within-class (B1b on the test profile; general continuity argument) |
| 6 | cut symmetric difference inside the pointwise layer `eps ||theta_0 dl`am(y)||_2` | established (elementary geometry; B6 numerical, 300k samples) |
| 7 | cut transport formula applies verbatim to `-theta_0 dl`am` | established-within-class (corpus formula appH L3583-3587; D3 first-order numerical) |
| 8 | dressed-derivative orbit shift `= -i eps theta_0 theta_0 (dd lam) d` | established identity (B4 symbolic from symbol definitions) |
| 9 | selection buys canonicity (first-order `Y-X` depends on `A` only through `F`) | corpus record (appH L2278; also L2266, L2300); "and not constructibility" — established structural reading from items 1-8 |
| 10 | lifted one-particle data satisfy the constant-block centre theorem's hypotheses at first order | conditional (closedness via density `1+O(eps)` bounds for smooth b, eps small; Weyl isometry transport = corpus record appH L3589-3591; first-order operator structure = C2/C3) |
| 11 | centre = momenta in closure of projection of range of dressed gauge derivative onto relabelled cut | conditional, DERIVED-within-class (item 10 + CCR re-run; mechanism D1a-f with controls; formula structure = corpus theorem appH L3002 / 325 L3607-3610 — the formula is not new, the warrant is) |
| 12 | formal adjoint `-D^G - i eps (div V)` with density weight | established identity at first order (D2 symbolic; D2b control; D2c quadrature) |
| 13 | boundary term = dressed normal electric flux; identification formal modulo boundary generators | conditional/formal (first-order integration by parts; corpus caveat preserved verbatim) |
| 14 | confluence distinction (lifted Gauss-law centre is not the bare connection-sector electric centre) | established (definitional; fence appH L3612-3615 respected) |
| 15 | Moyal commutator odd in theta (universal even-order cancellation) | established identity (standard Moyal algebra; C4b) |
| 16 | remainder: no theta^1, no theta^2, first term theta^3 linear in dressing; degree-2 exactness | established (C4a-e, C1 for the tested profile classes; nonvanishing at theta^3 shown for the rich profile — not claimed for every dressed symbol; C1b/C4e controls) |
| 17 | payload certificate chain (guards, controls, splice accounting, compile cert) | established (mechanical; reproduction pack below) |
| 18 | "the tuple may be any Darboux tuple on the gauge orbit of the constant block" | conditional (items 1-8 give well-definedness at every orbit point of the class; the orbit must stay in the Darboux/HS regime — regime-limited by the scope sentence) |
| 19 | state prepared by dynamics; general non-Darboux class; higher orders; sub-problem 2 | unresolved (not addressed by this package) |

## Proposed changes

**Default: the single payload block below, spliced before the Missing-step
paragraph of `chapters/appH-microscopic-proofs.tex`.** No other file changes; no
bib changes (the payload cites nothing external; its only `\ref` is
`ass:dictionary`, which exists — kit label guard CLEAN, cert undefined-references
0). I make no manuscript edit; the integrator owns the build.

### Payload (fenced `latex` block; verbatim source of `payload_src_326_r1.tex`)

```latex
\paragraph{Orbit covariance and the dressed centre in the Darboux class.}
The construction above is a function of the first-order profile
\(b=A-\partial G\) alone: none of the five ingredients invokes the
selection, and the tuple may be any Darboux tuple on the gauge orbit of
the constant block, with \(G\) arbitrary rather than the \(S_h\)-minimiser.
Under the orbit shift \(G\mapsto G+\lambda\) the profile moves by
\(b\mapsto b-\partial\lambda\). The slice moves to the graph of height
\(-\epsilon(\theta_0 b)_2+\epsilon(\theta_0\partial\lambda)_2+O(\epsilon^2)\):
the implicit-function nondegeneracy \(1+\epsilon\,\partial_2(\theta_0 b)_2\)
changes by \(O(\epsilon)\) and stays nonzero for \(\epsilon\) small, so the
slice ingredient applies at every orbit point in the regime. The cut
transport formula applies verbatim to the orbit-shift profile
\(-\theta_0\partial\lambda\), the symmetric difference of the two cuts
lying inside the layer \(\epsilon\lVert\theta_0\partial\lambda\rVert\),
and the Jacobian density of the relabelling at first order is
orbit-invariant, \(\operatorname{div}(\theta_0\partial\lambda)=0\) by
antisymmetry of \(\theta_0\) against the Hessian of \(\lambda\), and
canonical:
\[\operatorname{div}(\theta_0 b)=\tfrac12\,\theta_0 F,\qquad F=dA,\]
so the first-order Jacobian of the relabelling is determined by the
background curvature alone. The selection inputs therefore buy
canonicity --- to first order the selected tuple depends on \(A\) only
through the curvature \(F\) --- and not constructibility.
The structural centre need not be carried along from the constant
block: the one-particle data of the lifted algebra (graph restriction
with the induced density, the symplectic form transported by the Weyl
isometry) satisfy the hypotheses of the constant-block centre theorem
at first order, and the CCR linear algebra re-run on them gives the
centre as the momenta smeared in the closure of the projection of the
range of the dressed gauge derivative
\(\mathrm i\theta_0^{\alpha\beta}\partial_\alpha\sigma^\mu\partial_\beta\)
onto the relabelled cut. The integration by parts of the dressed
derivative against the flat density produces, at first order, the
formal adjoint
\[
  -\mathrm i\,\theta_0^{\alpha\beta}\,\partial_\alpha\sigma^\mu\,
  \partial_\beta-\mathrm i\epsilon\,\operatorname{div}V,
\]
and the boundary term is the dressed normal electric flux, the
identification holding, as at the constant block, formally and modulo
the generators that vanish on the boundary.
This is the Gauss-law centre of the lifted algebra; it is not the
electric centre of the connection sector on the bare noncommuting
matrices. The Moyal remainder of the dressed commutator is dropped at
this order: it has no term of order \(\theta_0^1\) or \(\theta_0^2\),
the cancellation of the second being universal, and its first term,
linear in the dressing, is of order \(\theta_0^3\). These refinements
are at first order in the background gradient for smooth \(b\) in the
Darboux class; they do not construct the state prepared by the
background dynamics, the bare electric centre, general non-Darboux
backgrounds or orders beyond the first, and they do not derive
Assumption~\ref{ass:dictionary} or close anything in Problem~A.
Problem~A remains OPEN;
its completion remains PROGRAMME CONDITIONAL.
```

### Anchor, boundary, and what is kept

- **Anchor (occurs exactly once in PRE, G1-confirmed):** the two lines
  `\paragraph{Missing step.}` + `Either route of the Problem~A item of
  Section~\ref{sec:ch17-done}:` at PRE L3636-3637. The one-line stem
  `\paragraph{Missing step.}` occurs 9 times in PRE, so the two-line anchor is
  required; the G1 control proves a stem-only splice raises.
- **Position:** the payload is inserted immediately BEFORE the anchor, i.e. after
  the 325 paragraph's closer "Problem~A remains OPEN; its completion remains
  PROGRAMME CONDITIONAL." (appH L3633-3634, blank line L3635). Payload occupies
  POST lines 3636-3690 (55 lines); the anchor moves PRE L3636 -> POST L3691.
- **Kept verbatim:** the entire 325 payload (L3557-3635), the entire Missing-step
  paragraph and everything after it, and every other file. No existing equation
  is removed or replaced; guard G3 enforces verbatim containment of the three
  load-bearing snippets.
- **Closer:** one scoped status sentence per contiguous block, restating the
  existing status unchanged (CLAUDE.md convention; same closer text as the 325
  payload).
- **Boundary sentence quoted for confirmation:** the payload's final sentence is
  `Problem~A remains OPEN;\r\nits completion remains PROGRAMME CONDITIONAL.\r\n\r\n`
  (kit `closer`/`closer-count` guards, both CLEAN with controls fired).

### Certificate chain (paste-ready lines from the captures)

```
PRE   sha1 c676abd35f9cfce817b9fcf0df7046170e57ef8e  1816389 B
      (sha256 efdfe5ba1fb98698c65b4996c0653b25c4dec29988c7b48f6d515c203ffa65d4)
INS   sha1 dfc1acdf7428cc1b5a773a9f0488b7a5ee52e6d1  3379 B  CRLF=55
POST  sha1 b5caaeb902ccf6a8ba4cae0da9ea590a0fdff369  1819768 B
      (sha256 a453e02377ed4506574a53277903dda3fbd5d25c9da77199a1b5c0f2b02d4448)
      = PRE + INS exactly; anchor PRE line 3636 -> POST line 3691;
      payload POST lines 3636-3690
payload guards: CLEAN   (22 CTRL-FIRED positive controls, output_payload_r1.txt)
G1 one-line stem occurs 9 times; two-line anchor occurs 1 times
G1/CTRL non-unique anchor splice raised: anchor occurs 9 times (must be exactly once)
G2 escape survival src->payload diff: {}   G2/CTRL CR-eating corruption detected: YES
G3 S1/S2/S3 verbatim: YES; all three perturbation controls: found NO (fired)
CERT PASS: rc=[0,0,0,0]; undefined citations 0, references 0, multiply defined 0;
      bibtex Warning-- 0; Overfull hbox total 1, >2.0pt 0, max 0.245pt;
      714 pages; probe 'Orbit covariance and the dressed centre in the Darboux
      class': 1; git diff --check rc=0; trailing-space control rc=2 FIRED
```

### Stale passages elsewhere (notes only; NO replacement proposed)

- appH L3621-3623: "The costs are the selection inputs, the Moyal remainder of
  second order in derivatives, and the agreement with the Weyl functional calculus
  only to leading order in derivatives." — remains true as 325's cost
  accounting; the new paragraph refines the structural role of the selection
  (canonicity, not constructibility) and the order structure of the remainder
  (starts at theta_0^3). Per dispatch, the old paragraph stays true; no edit is
  proposed.
- appH L3558-3560: "with the positive-definite form `h` and its selection taken as
  inputs" — remains true as a statement of what 325 took as inputs; same
  treatment.
- appH L3612 "and is carried along as at the constant block" — remains true as a
  record of 325's warrant; the new paragraph's "need not be carried along" is a
  modal refinement (a derivation exists that makes transport unnecessary), not a
  correction of 325's text. Flagged for the gatekeeper (Special instructions).

## Verification scripts

All scripts and captures live in `proposals/326-a-darboux-lift-relaxation/`.
Run from the repository root with `python -I -B` (isolated; numpy 2.x and scipy
required — D3 carries the `np.trapezoid`/`np.trapz` fallback).

### 1. Verification suite

```
python -I -B proposals/326-a-darboux-lift-relaxation/verify_326_r1.py
```

Capture: `output_verify_326_r1.txt` (sha256 `b8e5c6fe1b8d06682c59d64634a1a8097623572e5ce99aa91335e749b941c6b1`,
6,485 B). Script sha256 `12cfad94c00f9ba9989dbfe903dcdbd9141e33385fe838ee9f60d72bdc987602`.
Expected final line: `--- summary: 59 checks, 0 failures ---` (59 PASS lines).
Structure: Part A corpus pins (3 file hashes; 17 verbatim passages; two-line
anchor once + 9-stem CTRL); Part B orbit-covariance identities; Part C Moyal
machinery; Part D centre/adjoint/transport; Part E selection audit (E1-E5).

**Invariant outputs the gatekeeper must see (exact strings from the capture):**

```
B1a ... PASS  -> eps*th1*Derivative(lam(y1, y2, y3, y4), y1, y2)
B2  ... PASS  -> 0
B3  ... PASS  -> 0
B3b/CTRL ... PASS  -> -th1*Derivative(A0(...), y2) + th1*Derivative(A1(...), y1) - th2*Derivative(A2(...), y4) + th2*Derivative(A3(...), y3)
B4  ... PASS  -> 0
B4b/CTRL ... PASS  -> 0
B5 residual ... PASS  max res 0.00e+00 / 0.00e+00
B5 height shift ... PASS  dev 1.53e-05 / 4.07e-06, ratio 3.76
B1b/OPEN ... PASS  min 0.9952
B6 ... PASS  45 crossings of 300000, max d/layer-width 0.804
C1 ... PASS  residual 0
C1b/CTRL ... PASS  residual -3*I*th**3/2
C2 ... PASS  |D_full-(const+corr)| 4.24e-12
C2b/CTRL ... PASS  |corr-wrong| 5.00e-03
C3 ... PASS  |D_full0-D_const| 7.20e-13
C4a ... PASS  th^1 coeff 0
C4b/CTRL ... PASS  th^2 coeff 0
C4c ... PASS  th^3 coeff / epsn I*(0.03125*sin(0.7*x1)*sin(0.5*x2) + 0.1295*cos(0.7*x1)*cos(0.5*x2))
C4d ... PASS  residual 0
C4e/CTRL ... PASS  residual 0
D1a ... PASS  rank 2, comp dim 5
D1b ... PASS  max 5.66e-16
D1c/CTRL ... PASS  max 3.50e+00
D1d ... PASS  max 5.55e-16
D1e/CTRL ... PASS  max 6.97e-01
D1f ... PASS  dim 2
D2 ... PASS  -> 0
D2b/CTRL ... PASS  residual I*eps*(Derivative(V1(y1, y2), y1) + Derivative(V2(y1, y2), y2))*psi(y1, y2)*w(y1, y2)
D2c ... PASS  |lhs-rhs| 2.22e-16, |lhs| 9.87e-01
D3 ... PASS  dev 4.11e-06 / 1.02e-06, ratio 4.04
E1..E5 ... PASS  found 1  (each)
```

Parameter-coverage note (verify-pack discipline): the numerical laws are checked
at two eps values with a deviation-ratio test (B5 ratio 3.76 in (2,8); D3 ratio
4.04 in (2,8)), the layer containment at 300,000 random samples with a strict
pointwise bound, and the symbolic identities exactly; every numerical check has
either an exact symbolic counterpart or a fired control (B3b, C1b, C2b, C4e, D1c,
D1e, D2b, B4b). The off-default-value run the gatekeeper may add: B1b/D3 monotonicity
guards fail closed if eps is raised so that `1 - eps|zeta'| <= 0` (asserts in the
script).

### 2. Payload generator (guards G1/G2/G3 + splice accounting)

```
python -I -B proposals/326-a-darboux-lift-relaxation/make_payload_326_r1.py
```

Script sha256 `d2f51103555d1b6a8f2ce854e473b3dd9f8bde75492bb9c2aa81b2feb808d51c`.
Payload source `payload_src_326_r1.tex` sha256 `5b06c2e495f1168296db2bb263ab10b56b8920b4543dc10d520bad0e260708c2`
(3,323 B LF; the kit normalises to CRLF: INS 3,379 B, 55 CRLF). Capture:
`output_payload_r1.txt` (sha256 `31372c613a3fa78d91b475b74bebb32c97085a331fd115f00faf1a783d7d46e7`).
The generator pins PRE by sha1 + sha256 + length and fails closed on mismatch;
it recomputes POST independently by slicing. Expected lines: the Certificate
chain block above (guards CLEAN; 22 CTRL-FIRED; G1/G2/G3 with controls; PRE/INS/POST
hashes; anchor 3636 -> 3691). It writes `appH-spliced-r1.tex` (POST file, sha256
`a453e02377ed4506574a53277903dda3fbd5d25c9da77199a1b5c0f2b02d4448`, 1,819,768 B)
and `output_payload_r1.txt`.

### 3. Out-of-repo compile certificate

```
python -I -B scripts/payload_kit.py cert "C:/Users/redgi/AppData/Local/Temp/pk-cert-326r1c" "chapters/appH-microscopic-proofs.tex=proposals/326-a-darboux-lift-relaxation/appH-spliced-r1.tex" --probe "Orbit covariance and the dressed centre in the Darboux class"
```

(The temp directory is outside the repository and is removed by the kit —
`scratch trees removed: True`. Any fresh directory name works.) Capture:
`output_cert_r1.txt` (sha256 `2a899b31022a1bf0a587016bb6e55de9966a82e5e05394cccbd947d07a688ecc`,
727 B). Expected: the CERT PASS block above. Right-margin scan: Overfull hbox
total 1, above 2pt 0, max 0.245pt — the payload adds no breach above the 2pt
threshold (baseline box unchanged).

## Decisions Taken

1. **One package for both relaxations.** The dispatch allows "and/or"; both
   relaxations are derived from the same orbit/CCR setup, share the scope
   sentence, the neighbourhood and the single anchor region, and split across two
   packages would duplicate the certificate chain. Rejected: two packages (cost
   without mathematical separation).
2. **B1 correction (slice moves).** My pre-run claim that the IFT
   nondegeneracy is exactly orbit-invariant was false (single row of `theta_0`
   against a Hessian; correction `eps th1 d_1 d_2 lam`). Replaced by B1a (exact
   correction) + B1b (openness). The payload states movement, not invariance.
   Rejected alternative: keeping the invariance claim — false, and contradicted
   by the corpus's own record at appH L3572-3573.
3. **C4 correction (remainder starts at theta^3).** The Moyal commutator is odd
   in theta universally; the theta^2 cancellation is profile-independent.
   Restructured with a rich profile (the `sin(x2)`-only profile was degenerate).
   The payload's remainder sentence reflects the corrected structure.
4. **D2 correction (density weight).** The formal adjoint carries the factor `w`;
   the omission is pinned by control D2b; D2c uses a complex comparison because a
   real cast would be vacuous (`D^G = iL` purely imaginary on real data).
5. **C2 fixes.** Base-coordinate bug (`sp_` evaluated at `ypp`, not `yv` —
   otherwise the `delta^mu_a` term is lost) and the einsum free index
   (`'ab,mv,va,b->m'` with `[mu]` selected afterwards); the wrong contraction
   `(Tnp@db)[a,mu]` is pinned by control C2b (fires at 5.00e-03).
6. **B5 profile enrichment.** The original profile had no y2-dependence in the
   slice component, making the height-shift law exact to machine precision
   (vacuous ratio test); enriched with a y2-coupled component and a lam with
   `d_1 d_2 lam != 0`, giving the reported deviation ratio 3.76.
7. **B6 sharpening.** Pointwise Euclidean-norm layer `eps||theta_0 dl`am(y)||_2`
   (sharper than the uniform sup-norm layer), vectorised over 300,000 samples,
   strict containment with zero crossings outside; threshold > 40 crossings keeps
   the test non-vacuous (45 observed).
8. **D3 exact endpoints.** Raw indicator-function grids exceeded tolerance;
   endpoints of `R_eps` are Newton-solved exactly and the integral taken by fine
   trapezoid on the exact interval; the first-order boundary formula is checked
   with a deviation-ratio test; numpy 2.x compatible.
9. **Centre-formula amendment (this session).** The payload's centre sentence
   originally omitted "the projection of the range ... onto the relabelled cut".
   Both the constant-block theorem (appH L3002) and 325 ingredient (v)
   (L3608-3610) carry the projection; the omission was a substantive
   misstatement. Amended to match the corpus formula structure. The derivation
   claim concerns the warrant (derived vs carried along), not a new formula.
   Rejected alternative: extending D1 to a projection-exercising finite model
   (range not in V) — the projection case is the corpus theorem's own generality;
   D1 verifies the linear-algebra mechanism with controls, and the gatekeeper
   instruction below asks for the hypothesis verification to be re-derived.
10. **Scope-sentence amendment (this session).** Replaced the ambiguous "neither
    is part of the statement of Assumption~\ref{ass:dictionary}" (no clear
    antecedent after a four-item list) with the corpus's own scope idiom "they do
    not derive Assumption~\ref{ass:dictionary} or close anything in Problem~A",
    checked guard-safe against the kit's CLOSURE_CLAIM regex (which matches only
    affirmative "Problem X is/are closed/solved/derived/complete").
11. **Stale passages: notes only.** Per dispatch ("the old paragraph stays
    true"), appH L3621-3623 and L3558-3560 are recorded as refinement targets
    with NO replacement proposed; the payload is purely additive.
12. **Sibling confluence guard honoured.** The cut half (item 196 / proposal
    282) is not re-attempted; the bare connection-sector electric centre is not
    constructed (fence appH L3612-3615); the payload's confluence-distinction
    sentence enforces the boundary; the two edges are not merged.
13. **Payload shipped as proposal artifact only.** No manuscript edit by me; the
    certificate chain is complete so the integrator can splice without
    re-derivation; default PROPOSED CHANGES is the single payload block.
14. **"G arbitrary rather than the S_h-minimiser" phrasing kept.** `S_h` is
    established corpus notation (appH L2245-2445); the phrase identifies the
    selected orbit representative. Flagged for the gatekeeper rather than
    reworded, to avoid churn after certification.

## Milestone assessment

**Milestone: none.** Checked against MILESTONE.md triggers 1-5:

1. No critical-path step is derived. Sub-problem 1's original target (algebra
   with slice, canonical momenta, state and centre) is not fully derived: the
   state identification remains not constructed, and the class stays bounded
   (first order, smooth b, Darboux, eps small, Euclidean). The package removes
   two inputs and upgrades one warrant — real progress on the rank-1 edge, not
   the missing step itself.
2. No new no-go (both relaxations are positive).
3. No merged or accepted manuscript claim is wrong. The three corrections
   (Decisions Taken 2-4) were to my own working claims inside this package,
   corrected before any proposal text existed; merged corpus text is untouched
   and remains true (appH L3572-3573 corroborates the B1a correction; L3621's
   cost list remains true as 325's accounting). No PRIOR-CLAIM-ERROR.
4. No status, priority or completion-classification change is proposed.
5. No structural change; no critical-path dependency is made optional; spacetime
   stays emergent throughout (the payload is continuum algebra on the Darboux
   class, inside the existing programme).

The package is not "routine" in the MILESTONE.md sense (it is a positive
derivation package with a payload), but no trigger fires. Consistent with the
precedent assessment of package 325 ("not a milestone, not a label change, not a
breakthrough"). No BREAKTHROUGH: no critical-path step derived from the matrix
theory; the centre upgrade is a warrant derivation within the bounded class.

## Status-label recommendation

Critical-path set re-derived from the manuscript on this task: ch17
`sec:ch17-done` L720-752 lists A, B, C, D1, E, F, G-derived, N; Problems H, I, J
remain optional within their stated scopes (L705, L764-765). This matches the
ledger-label set in CLAUDE.md rule 1. The problem-ledger appendix entry for
Problem A (appH L15-17) reads `Status: OPEN. Priority: CRITICAL PATH for the
matrix-derived label. Completion: PROGRAMME CONDITIONAL.` — unchanged by this
package, and the payload closer restates it unchanged. **Affected labels: none.
No label edit is proposed or made in the payload LaTeX.** No discrepancy between
the agenda and the ledger appendix was found on this target.

## Author decision needed

None. (The projection-wording and scope-sentence amendments were routine
record-accuracy choices within my remit, resolved in favour of matching the
corpus formula and the corpus scope idiom; Decisions Taken 9-10.)

## Remaining open step

Sub-problem 1's original target is still open. To close it for the stated
programme (then the full Missing-step item needs route (a), or route (b) plus
sub-problem 2, per appH L3653-3655):

1. **The state (named missing sub-step, positive-aimed).** The identification of
   the lifted quasi-free state with the state prepared by the background dynamics
   (appH L3598-3604: "not constructed here"), at first order, inside the class.
   This consumes this package's machinery directly: the graph-restriction
   one-particle space, the induced density, the 325 split of the first-order
   state change into "the change of the state at fixed cut and the change of the
   cut at fixed state" (appH L3600-3602). Success criterion: a derivation-grade
   identification or a precise sub-lemma (e.g. first-order covariance matching of
   the prepared state's two-point function on the lifted algebra).
2. **Second order in the background gradient / ledger items 213 and 215.**
   review-r2 (325) L104 records items 213 (tangency/Hurwitz-Trotter) and 215
   (third-term order) as "not addressed, so `requires_symbols` (2) is met only
   partially", and L115 ranks carrying the Moyal remainder second. This package
   fixes the exact starting point: the remainder has no theta_0^1 or theta_0^2
   term and begins at theta_0^3 (C4a-e).
3. **The square-integrable `A` class.** review-r2 (325) L113 (relaxation 3):
   replacing "smooth" by the corpus's square-integrable class (appH L2266 records
   minimiser uniqueness there) would align the construction with the corpus
   hypotheses; the review notes the derivative clause would then need a
   uniformity statement. Ranked below 1-2 because it widens the hypothesis class
   rather than deriving a named missing sub-step (derivation-first directive,
   2026-11-20).
4. **Sub-problem 2 (downstream; gated).** review-r1 (324) L75: sub-problem 1 is
   upstream of both branches of the matrix-to-modular identification. Package 324
   bounded the constant-block diamond class (corpus-scoped bounded negative; no
   in-class re-attempt — ledger operational consequence D4). Its remaining routes
   (beyond-Gaussian, H5 — STRUCTURAL and author-gated, U_ent branch inputs;
   review-r1 (324) L74-79) consume whatever Presentation-A algebra routes 1-3
   produce. **What transfers from this package there:** the selection-free
   construction widens the tuples for which the algebra exists without a
   canonicity input; the derived centre gives the Gauss-law centre on that
   algebra; the orbit-covariance laws and the canonical density
   `div(theta_0 b) = (1/2) theta_0 F` are the covariance structure any
   error-controlled identification must respect.
5. **Bottom of the record (not proposed while 1-4 are open):** in-class
   re-attempt of the item-217 constant-block diamond class (bounded negative,
   forbidden as a re-attempt); the bare noncommuting electric centre without
   dressing (fenced at appH L3612-3615; owned by the sibling edge
   `A.nonconstant-background-joint-J-calculus-centre-gauge-invariance`).

## Special instructions for the gatekeeper

**Scope limits to enforce on every claim.** First order in the background
gradient; smooth `b` in the Darboux class; eps small; Euclidean signature; the
symbolic identities (B1a/B2/B3/B4/D2/C1/C4) are dimension-general for the stated
block-diagonal `theta_0` structure, the numerical laws (B5/B6/B1b/D3) are checked
on the stated test profiles and grids, and the finite centre model D1 is 7
dimensional with rank-2 `D`.

**Must NOT be asserted.** (i) That sub-problem 1 or Problem A is closed, derived
or met — the package is PROGRAMME-CONDITIONAL. (ii) That the centre FORMULA is
new — it is the constant-block theorem's formula (appH L3002) and 325's
ingredient (v) (L3607-3610); what is new is the warrant (hypotheses verified on
the lifted data + CCR re-run + first-order adjoint/flux). (iii) That the flux
identification is exact — the corpus caveat "formally, modulo the generators that
vanish on the boundary" is preserved verbatim. (iv) That the state is constructed.
(v) Any label change. (vi) That appH L3621 or L3558-3560 are false — they remain
true as 325's accounting; the payload refines, it does not correct. (vii) That
the remainder vanishes at theta^3 for every dressed symbol — C4c shows
nonvanishing for the rich profile, C4e vanishing for the undressed linear symbol.

**Re-check list.** (1) The B1a correction direction: the IFT condition changes by
`eps th1 d_1 d_2 lam` — re-derive the single-row-vs-full-contraction distinction
(antisymmetry kills `theta_0^{ab} d_a d_b lam`, not `d_2(theta_0 dl`am)_2`);
confirm consistency with appH L3572-3573. (2) The C4 odd structure: `B^n(g,f) =
(-1)^n B^n(f,g)` under the x/y swap, hence even orders cancel universally.
(3) The D2 density weight `w` in the adjoint and the D2b control. (4) The
selection audit: re-read the five ingredient texts (appH L3568-3615) for any
hidden dependence on the minimiser property rather than the Darboux property
(esp. L3573-3576, where well-definedness uses "the one commuting tuple `J^Y`").
(5) The projection wording in the centre sentence against appH L3002 and
L3608-3610. (6) The compatibility of "The structural centre need not be carried
along" with appH L3612 "is carried along as at the constant block" (warrant
refinement vs record — Decisions Taken 11). (7) The claim "the tuple may be any
Darboux tuple on the gauge orbit" is regime-limited: the orbit must stay within
the Darboux/HS neighbourhood and the smooth-b regime — check the payload's scope
sentence covers it. (8) The certificate chain: re-run the generator (fails closed
on PRE mismatch) and confirm the hashes; re-run the cert in a fresh temp
directory. (9) Margin scan: 0 Overfull above 2pt (max 0.245pt baseline).

**Serial confluence.** The sibling edge `A.nonconstant-background-joint-
J-calculus-centre-gauge-invariance` shares these passages and is SERIAL: the cut
half (item 196 / proposal 282) is not touched here, the two edges are not merged,
and the optional ch06 edit stays deferred to that sibling (review-r2 (325) L133).

No files outside the assigned `proposals/326-a-darboux-lift-relaxation/` folder
were changed.