# Proposal 347-presentation-a-algebra-assembly, round 2

Round 2 of 4. Gatekeeper verdict on round 1: `VERDICT: REJECT | MILESTONE: none |
FLAGS: RESEARCHER-DECISION | PROGRESS: first | OPEN: 3/2`, treated under the
run-cycle as accept-with-required-revisions. Every finding of `review-r1.md`
(B1, B2, B3, M1, M2, m1-m10) is addressed below; the disposition table is in
"Research and reasoning" §0. No round-1 artifact was modified.

## Result

The package now claims exactly what it delivers. After the corrections it is a
bounded presentation of generators and relations on the slice one-particle space
for the Presentation-A class on nonconstant backgrounds, with six identities
reproduced from first principles and two assertions of round 1 deleted because
they were false.

**Derived, machine-checked, exact in `epsilon` where stated.**

1. **Slice.** `\mathsf T_a=\partial_a+(\partial_a\Gamma_\epsilon)\partial_s`
   annihilates the graph-defining function `x^s-\Gamma_\epsilon`, commutes
   pairwise, and with `\mathsf\Pi_a=-i\mathsf T_a` gives
   `[z^a,\mathsf\Pi_b]=i\delta_{ab}` and `[\mathsf\Pi_a,\mathsf\Pi_b]=0` at
   every order in `\epsilon` with no remainder (G2, six `(d,s,N)` cases).
2. **Centre, scoped.** Against the **graph density** `\rho_\epsilon` the bulk
   term of the density-weighted adjoint is
   `B^\mu=-iX_\epsilon^{\mu\beta}\partial_\beta\log\rho_\epsilon` with
   `\mathrm{div}\,X_\epsilon^\mu=0`; `B_1=0` and
   `B_2=-(i/2)\theta_0^{\mu\beta}\partial_\beta|\nabla H_1|^2`. The
   momentum-side object controlled by the same function is the
   `\rho_\epsilon^{1/2}`-conjugation shift `-(i/2)\partial_\beta\log\rho_\epsilon`,
   whose formal adjoint for the bilinear pairing `\int u\,v\,\rho_\epsilon` is
   **minus itself**, with no residual bulk term (G4, G5, G9, G10). This is a
   bulk-term identity, not an extension of the centre: it does not go beyond
   first order and it is density-sensitive.
3. **Cut.** `P_\epsilon(R)=1_{\sigma_\epsilon^{-1}(R)}(J^Y)` is a
   projection-valued measure, the three PVM relations hold exactly at every
   order, and `R\mapsto P_\epsilon(R)` is the pullback of the constant-block
   projection-valued measure along `\sigma_\epsilon`, hence a **homomorphism**
   of Boolean algebras (G1). No further star product enters the relations among
   the cut projections; the whole noncommutativity is carried by
   `\sigma_\epsilon` itself, which is the star-conjugated symbol.
4. **Injectivity, stated as open.** The homomorphism is injective, hence an
   isomorphism onto its image, only if `\sigma_\epsilon` does not identify two
   regions differing on a set of positive spectral measure of `J^Y`. That
   condition is **not established**, and it fails outright when the spectral
   measure of `J^Y` is carried by a finite set (G6: positive regime 65536
   regions / 65536 distinct images; negative regime 262144 regions / 65536
   distinct images / 196608 colliding pairs, each colliding pair differing
   entirely off the spectral support).
5. **Defect, separated from the transport.** `[M_\chi,\mathsf\Pi_k]=i\,\partial_k\chi`
   exactly, for both the plain and the density-symmetrised lift, sharpening to
   a unit surface density with normal datum `-n_k`, a **covector** with free
   index `k` (G3). The recorded first-order boundary transport
   `-∫_{∂R} μ\,v_1·n` is a **different object with a different datum**, a scalar
   density (G3b, G8). The two normal data do not coincide, so the defect is not
   the transport (G7).
6. **`s_1=v_1=\theta_0 b`** (G3b, matching appH L3954 verbatim).
7. **The O(`epsilon`) transport for nonconstant `v_1`** in d=2 and d=3 by two
   independent routes, explicit faces and Gauss, with the induced Jacobian
   load-bearing (G8). This closes the round-1 coverage gap m3.

**Not claimed anywhere.** No construction of the Presentation-A algebra of
`def:rhoD`; no operator algebra on the matrix Hilbert-Schmidt space; no
multiplication, closure, involution or inclusion; no `\rho_D`, `H_D` or `S_D`;
no state with a converged kernel; no existence, convergence, positivity or
self-adjointness claim; no identification of `\mathsf T_a`, `\mathsf\Pi_a`,
`P_\epsilon` or `B^\mu` with the 325 first-order lifted momenta and cut; no
centre beyond first order; no cut/momentum cross-relation; `ass:dictionary` not
derived. Problem A stays `OPEN` / `CRITICAL PATH for the matrix-derived label` /
`PROGRAMME CONDITIONAL`.

**Two deviations from the review's corrected snippet**, both corrections against
the snippet and both derived in "Research and reasoning" §6 and recorded in
"Decisions Taken": the m5 wording (the snippet says the shift "is symmetric for
the bilinear pairing"; under that pairing it is skew, its formal adjoint being
minus itself) and the title (the snippet keeps the word "algebra" in "Presentation-A
slice algebra", which route (b) removes).

## Target and status

**Problem.** Problem A, route (b) sub-problem 1.

**Original target, verbatim from the problem-ledger appendix** (appH L4264-4267,
re-read this round):

> For the chains that use the Presentation-A algebra of Definition~\ref{def:rhoD},
> route~(b) includes two sub-problems: constructing that algebra on nonconstant
> backgrounds, with its slice, canonical momenta, state and centre; and an
> error-controlled identification of the algebraic inclusion generated by
> `K_0` (or of `[\hat X,\Phi]`) with the modular Hamiltonian `H_D` of a causal
> diamond, or with the mutual-information functional `U_{\mathrm{ent}}[I(A:B)]`,
> that holds for the general (non-quadratic) matrix model before the composite
> metric is defined.

Chapter 17 L404-409: "For the chains that use the Presentation-A algebra of
Definition~\ref{def:rhoD}, this includes constructing that algebra on
nonconstant backgrounds and identifying its modular Hamiltonian from matrix data
(`sec:status-A`); neither step derives `ass:dictionary`."

**Current status, verbatim from the problem-ledger appendix** (appH L16-17,
re-read this round): "Status: OPEN. Priority: CRITICAL PATH for the
matrix-derived label. Completion: PROGRAMME CONDITIONAL."

**Dependencies.** 340-345 supply the slice graph, the symbol `sigma_eps`, the
dressed flux `X_eps` and the induced density; 346 supplies the state kernel
`Q_X` and its unresolved resolvent-series convergence. 325 supplies the
first-order lifted momenta and cut that this package does **not** claim to
identify with its own objects (round-1 finding B3 item 3).

**Classification: PROGRAMME-CONDITIONAL.** The package narrows route-(b)
sub-problem 1 by exhibiting an every-order presentation of generators and
relations on the slice one-particle space and by isolating four named
sub-questions (injectivity of the cut homomorphism, the cut/momentum
cross-relation, the centre beyond first order, the `Q_X` completion). It derives
none of the four and constructs none of the target.

**Critical-path list re-derived from the current sources** (ch17
`sec:ch17-done` L710-752 enumerate items 1-8 as A, B, C, D1, E, F, G-derived, N;
L705 marks H, I, J optional; the problem-ledger appendix agrees). No discrepancy
with round 1. No label change is proposed.

### Nomination verification

Re-derived from current sources, not from the frontier: appH L4264-4267 and
ch17 L404-409 both support the nomination of route-(b) sub-problem 1. The
round-1 nomination stands.

## Source reading

**Digest + targeted reads.** No full scan was performed and none is claimed.

- `scratch/digest.md` read in full: 35,851 B, sha1
  `8e7dd7544a8522d220560c4f41a9533e987324b4`, tree-hash `67f79d093e6f8ee7`,
  chapters-hash `8e8e175fecfbea94`, `dirty-chapters: yes`, 30 files. The digest
  figure in the round-1 dispatch was stale (review finding m9); the on-disk
  figure above is the measured one. `make_digest.py --check` prints
  `DIGEST CURRENT`, which per the standing note is vacuous on a permanently-dirty
  tree, so every anchor-critical pin was re-hashed byte-exact instead (the PIN
  group of `verify_347_r2.py`).
- **Protocol 3(c) is NOT engaged.** Route (b) changes no definition, no
  assumption, no scope statement and no status passage. The insertion adds 0 new
  labels, references 2 pre-existing ones (`def:rhoD`, `ass:dictionary`, both
  verified present), adds no citation, and its closing status sentence restates
  appH L16-17 in prose without altering it. Had route (a) been chosen, appH
  L3560-3562, L3630 and L4020-4021 would have had to change and 3(c) would have
  been engaged; it was not chosen (binding orchestrator decision).
- **Protocol 3(a) is UNDISCHARGED.** No full scan performed, none claimed. The
  debt is pinned at ordinal 238; the fifth integrated item was reached at 243;
  the next boundary is 248; ordinal 244 is not a 3(a) boundary. The
  scan-mechanism question is an open author question preserved at
  `reports/ledger.md` L11194 and is **not** resolved here.
- Read in full this round: `CLAUDE.md`, `MILESTONE.md`, `scratch/digest.md`,
  `proposal-r1.md` (512 lines, 29,706 B), `review-r1.md` (358 lines, 52,657 B),
  `payload_src_347_r1.tex`, `verify_347_r1.py` (507 lines),
  `make_payload_347_r1.py`, `output_cert_347_r1.txt`, and
  `scripts/payload_kit.py` (517 lines).
- Targeted reads: appH L3558-3590 (325 lift, cut, momenta), L3628-3632,
  L3695-3699, L4018-4023 (344 caveats), L4255-4272 (Missing step block, quoted
  above), L214-227 (rho-weighted pairing); ch06 L148-193 (`def:rhoD` at
  L175-190); ch17 L383-434 and L700-764.
- Gatekeeper scripts under `scratch/gk347/` (`gk347_b_cut.py`,
  `gk347_c_defect.py`, and the review's descriptions of `gk347_d_centre.py` R2d
  and `gk347_f_fast.py` F3) were read for route ideas and for the three FAIL
  classes it traced and dismissed. **None was imported, run or modified**; every
  check in `verify_347_r2.py` is my own.
- `proposals/344-every-order-dressed-symbol-cut/verify_A_cut.py` was **never
  run, imported or read**, per the dispatch.
- No git write command was run. Nothing under `chapters/`, `bib/`, `reports/`,
  `scratch/gk347/` or any round-1 artifact was modified.

## Research and reasoning

### §0. Disposition of every review-r1 finding

| Finding | Class | Action taken | Where |
|---|---|---|---|
| **B1** isomorphism false | BLOCKING | Payload narrowed to a homomorphism; the injectivity condition stated and marked not established; the finite-spectral-support failure stated. C1 reclassified. Avenues 1 and 4 restated so they no longer rest on inheritance of the Boolean algebra. | payload cut clause; C1/C1i; avenues 1, 4; new group **G6** |
| **B2** defect = transport false | BLOCKING | The identification is **deleted**. The commutator identity and the transport are stated as two separate facts with different normal data and different objects. D3 and Remaining-open-step item 1 rewritten; avenue 1 restated. | payload defect paragraph; new group **G7** |
| **B3** title/first sentence overclaim | BLOCKING | **Route (b)** taken per the binding orchestrator decision: retitled and the first sentences rewritten to what the paragraph delivers. The added caveat clause on the reduced state and modular Hamiltonian of `def:rhoD` is present. The Stale-passages statement is corrected (it was "none" in round 1). | payload title, first paragraph, caveat; "Stale passages elsewhere" below |
| **M1** centre "exact at every order" | MAJOR | Scoped to a bulk-term identity **against the graph density**; "Gauss-law" added; "exact at every order" dropped for the centre; the appH L3904-3913 density-dependence sentence carried into the payload. | payload centre clause |
| **M2** "noncommutativity never reaches the cut" | MAJOR | One-clause rewrite: no **further** star product enters the relations among the cut projections; the whole noncommutativity is carried by `sigma_eps` itself. C2's class stays established, its statement changes. | payload cut clause; C2 |
| **m1** four-clause split mis-states the list | MINOR | The correspondence is now stated: the missing step names slice, canonical momenta, state and centre; the payload presents four statements with the slice and the momenta together and the cut as an extra clause. | payload first paragraph |
| **m2** notation collisions | MINOR | **Rename chosen** per the binding orchestrator decision: `\mathsf T_a` and `\mathsf\Pi_a` (colliding with the so(4,2) generators at appH L9197, L10072, L10327 and the kernel momenta `\Pi_a` at L10253, all in the same file). The four new symbols are added to the keep-the-notation list. Enforced by package guards `req-mathsf-T`, `req-mathsf-Pi`, `ban-bare-T_a`, `ban-bare-Pi_a`. Corpus check added this round (literal substring counts over `chapters/*.tex`), recorded so the near-collision is on the record rather than discovered later: the braced literals `\mathsf{T}` and `\mathsf{\Pi}` occur **0** times, but the unbraced literal `\mathsf T` occurs **49** times in appH -- 21 as the transpose superscript `^{\mathsf T}` (appH L228, L789, L1943, L3531, L4288, L10218, L10697 among others) and 28 inside the first-order equivariant-class block L8793-L8972, where `\mathsf T_{ab}{}^c` is the torsion and `\mathsf T=0` its trace (appH L8793, L8801, L8805). The new symbols are braced and carry a single lower index `a`, they sit in the route-(b) block at L4255, and the payload's own notation list declares them new, so no literal collision arises. Per the binding decision no disambiguation clause is added and the decision is not reopened here; if a different frame is preferred later that is an author choice, not proposed. | payload; generator |
| **m3** C9 coverage attribution wrong | MINOR | Corrected. Round-1 G3c/G3c' used a **constant** `v_1`; the nonconstant case was not covered by the pack. New group **G8** covers it in d=2 and d=3 by explicit faces **and** Gauss, with the Jacobian load-bearing, and `div v_1 != 0` asserted so the Jacobian direction is non-vacuous. | G8; C9 |
| **m4** G4 truncates the flux | MINOR (record) | Recorded as a limitation in "Verification scripts", and turned into positive content by new group **G9**: the truncation is shown order-consistent through `epsilon^2`, shown to change `B_3`, and `B_3` is **re-derived independently** with the full flux. The gatekeeper's expression is cited as a datum at `scratch/gk347/gk347_d_centre.py` R2d and my re-derivation agrees; I do not claim it as the gatekeeper's result nor vice versa. | G9; "Verification scripts" |
| **m5** pairing not stated | MINOR (record) | The bilinear pairing `∫ u v ρ_ε` is now stated in the payload, **and** the property is stated correctly: the formal adjoint is minus itself, not "symmetric" (§6 below). No self-adjointness claim is made, per the dispatch constraint. | payload centre clause; new group **G10** |
| **m6** "mis-description" unproven | MINOR (proposal) | The round-1 phrase "the caveat ... is a mis-description of two objects that are each exact" is **dropped**. C4 is reclassified conditional, and the payload keeps the milder "is thereby accounted for". | C4; §5 below |
| **m7** "not a restatement" overstates | MINOR (proposal) | Softened. The link is recorded as a one-line proportionality between two objects both defined from `log rho_eps`, matching the payload's own "carried by a single function". The gatekeeper's correction of its own first-pass assertion (`U(-i d)U^{-1}` versus `U^{-1}(-i d)U`) is recorded in G10d and **not** inherited. | C5; §3; G10d |
| **m8** inclusion mis-described | MINOR (proposal) | Aligned with the corpus: the payload now names the algebraic inclusion of the missing step generated by `K_0` or by `[\hat X,\Phi]` (appH L4268-4270), and the round-1 phrase "the inclusion generated by the cut with the momenta" is removed. Avenues 1 and 4 aligned with Remaining-open-step item 4. | payload caveat; avenues 1, 4 |
| **m9** digest figure stale | MINOR (record) | Corrected figure recorded in "Source reading" above. | — |
| **m10** ch06/appH tier drift | MINOR, pre-existing | **Not acted on**, per the dispatch. Neither ch06 L162-164 nor appH L3560-3562 is edited. Queued for the author. | "Author decision needed" |

### §1. Why the cut clause is a homomorphism and why injectivity is a separate question

`P_\epsilon(R)=1_{\sigma_\epsilon^{-1}(R)}(J^Y)` depends on `R` only through the
set `sigma_\epsilon^{-1}(R)`, so `P_\epsilon(R)=P_\epsilon(R')` whenever the
spectral measure of `J^Y` does not see `sigma_\epsilon^{-1}(R)\triangle
sigma_\epsilon(R')`. Multiplicativity, idempotence and self-adjointness follow
from set theory alone and are exact at every order (G1a/G1b). Injectivity is a
statement about the **spectral measure**, not about the set map, and it is a
strictly stronger condition. G6 exhibits both regimes on one model: with the
spectral support exhausting the codomain sample and `sigma_\epsilon` a bijection
onto it, the map is injective (65536 regions, 65536 distinct images); adding two
codomain points outside the image of the support produces 196608 colliding
pairs, and the symmetric difference of the first colliding pair is a single
point lying entirely off the spectral support. Two paired controls show the
result is caused by the support and not by an accident of the model: shrinking
the support while keeping the codomain breaks injectivity, and enlarging the
support to cover the difference restores it.

This is why round 1's "isomorphism of Boolean algebras" had to go, and why
avenues 1 and 4 are restated: a homomorphism gives a quotient-like image, not
inheritance of the Boolean algebra.

### §2. Why the slice clause is exact, and what it does not show

`T_a` is the pullback of `d_a` along the graph embedding
`z |-> (z, Gamma_eps(z))`, so tangency, vanishing bracket and the CCR are the
standard chart identities; G2 runs six `(d,s,N)` cases with polynomial heights.
The hypothesis is the slice-graph hypothesis, which appH L3568-3570 supports.
What the clause does **not** show is that these operators are the 325
first-order lifted momenta, which appH L3591-3593 describes as "the constant-block
momenta pulled back to the graph with the explicit first-order tilt of the
normal-derivative data". Round 1 asserted the coincidence; round 2 does not
assert it and says so in the payload.

### §3. One function, and the strength of the link (m7)

`B^\mu` and the momentum shift are both linear in `d log rho_eps`, with ratio
the constant `2 theta_0^{mu beta}` up to `O(epsilon)` since
`X_eps^{mu beta}=theta_0^{mu beta}+O(epsilon)`. The link is therefore a
one-line proportionality between two objects defined from the same function.
Round 1 called it "a new structural link, not a restatement"; that overstated it
and is dropped. The payload's own wording ("carried by a single function",
"governed by one computable function") is accurate and is kept.

The payload additionally records what round 1 omitted (M1): the bulk term is
taken against the **graph** density, the centre in question is the **Gauss-law**
centre (appH L3688-3689 distinguishes it from the electric centre of the
connection sector), and against the **cut Jacobian** density
`J_eps=1-epsilon div v_1+O(epsilon^2)` the recorded bulk term is of order
`epsilon` and generally nonzero, so the second-order Gauss-law centre depends on
which density the smearing uses (appH L3904-3913).

### §4. The defect and the transport are two facts (B2)

Three independent obstructions, all now reflected in the payload and checked:

1. **Type.** The defect density `-n_k` carries a free index `k` (a covector
   density on `dR`); the transport density `v_1·n = theta_0^{alpha beta}
   b_alpha n_beta` is a scalar. No metric or `theta_0` appears in the contraction
   that round 1 implied.
2. **Value.** On the unit circle in d=2 with `v_1=theta_0 b=(b_1,-b_0)`, the
   transport datum is `b_1 cos th - b_0 sin th` and the defect datum is
   `(-cos th, -sin th)`. Slot `k=0` alone forces `b=(0,-1)`; slot `k=1` alone
   forces `b=(+1,0)`; the simultaneous system has **no** solution (G7). Paired
   controls: each single-slot system does solve, so the empty simultaneous
   solution is not a solver artifact; the two defect components are not
   proportional in `th`, so the datum is a genuine covector; and no scalar
   rescaling of the transport datum fixes the index mismatch.
3. **Order and object.** `[M_chi,Pi_k]=i d_k chi` carries no `epsilon`, so
   round 1's "its first order in `epsilon`" was incoherent as written. Round 1
   also switched silently between three objects: the spectral projection
   `E_J(sigma_eps^{-1}(R))`, the multiplication operator `M_chi`, and the
   `epsilon`-derivative of the cut **pairing** of appH L3582-3586. Round 2 keeps
   them apart and names each.

What survives and is now fully covered: the sharpening `d_k chi -> -n_k delta_{dR}`
with the outward normal (G3a'', unit total flux for every mollification
parameter), and the O(`epsilon`) pulled-back-cut-integral transport
`-∫_{∂R} mu v_1·n` for **nonconstant** `v_1` in d=2 and d=3 by two independent
routes (G8, closing m3).

**Scope of the negative content.** The non-coincidence of the two normal data is
proved for the d=2 unit-circle witness and follows from the index/scalar type
mismatch in general; it is **not** proved as a classification over all `d` and
all `b`. It is a correction to a specific round-1 assertion, not a no-go about a
route class. The relation between the two boundary fluxes remains open and
nothing in this package supplies it.

### §5. Comparison with the original target

The target is "constructing that algebra on nonconstant backgrounds, with its
slice, canonical momenta, state and centre". This package presents generators
and relations for the slice and the momenta, a bulk-term identity for the
centre, a PVM homomorphism for the cut, and a formal state clause. It produces
no algebra: no multiplication, closure, involution or inclusion, no operator
algebra on the matrix Hilbert-Schmidt space, no state. Round 1's C4 claimed the
325 "up to that tilt and the induced density" caveat was "discharged" and called
the corpus caveat "a mis-description"; per m6 that is dropped. The tilt is
indeed the graph tangency and the induced density is indeed the one-particle
weight, but whether the resulting operators **are** the 325 lifted momenta is
exactly the identification round 2 declines to assert. C4 is therefore
conditional, and the payload keeps the milder "is thereby accounted for".

### §6. Two corrections against the review's own snippet

**(a) m5: "symmetric" is false for the bilinear pairing.** The review's m5
snippet says the conjugated shift "is symmetric for the bilinear pairing
`∫ u v rho_eps` used above". It is not. With
`S = rho^{-1/2}(-i∂)rho^{1/2} = -i∂ - (i/2)(∂log rho)`, the pointwise density
form of the bilinear pairing gives

```
<S f, g>_rho + <f, S g>_rho  =  -i ∂(rho f g)        (a total derivative)
```

so the formal adjoint of `S` is **minus itself** (skew), not `S`. The plain lift
`P=-i∂` instead leaves the residual `i (∂rho) f g`, which is not a total
derivative. G10 verifies all three identities symbolically, with a non-vacuity
control (`∂log rho != 0`) and a control on the plain-lift residual. The review's
own m5 *finding text* says `Pi^sym` is "Hermitian for the **conjugated**
rho-weighted pairing", which is a different pairing and a different property;
the snippet mixed the two. The payload now names the bilinear pairing (the
corpus convention at appH L210-214 -- the trace and pairing identities
and the `rho`-weighted `L^2` unitary -- plus L220 and L3904-3906, and the one under which the
centre clause's `D^dag = -D - i X·grad log rho` is the adjoint) and states the
property that holds for it. This also keeps the package inside the dispatch
constraint "no existence, convergence, positivity or self-adjointness claim":
asserting Hermitian-ness for the conjugated pairing would be such a claim.
G10d records the reverse conjugation `rho^{1/2}(-i∂)rho^{-1/2} = S + i ∂log rho`,
which is the gatekeeper's H2b direction; the gatekeeper's first-pass assertion
`Pi_a^sym = U(-i d_a)U^{-1}` is recorded in `gk347_f_fast.py` F3 as incorrect and
is **not** inherited.

**(b) The title.** The review's route-(b) snippet titles the paragraph
"Generators and relations of the Presentation-A slice algebra on nonconstant
backgrounds". Retaining "algebra" in the title leaves the paragraph naming an
algebra while its own body says it does not construct one, which is the defect
B3 identifies. The payload is titled "Slice generators and relations on
nonconstant backgrounds (formal continuation; bounded)", and the first sentence
ties it to Presentation-A explicitly. A package guard `ban-algebra-title`
enforces that no `\paragraph{...}` stem in the payload contains the word
"algebra". The corpus contains the phrase "slice algebra" zero times, so no
established terminology is lost.

### §7. Literature

No new citation is introduced and `bib/` is untouched; `citecheck.py` was not
required. Every corpus statement consumed is quoted with its line number above
and was re-read this round. The mathematical ingredients used (pullback of a
spectral measure, the chart CCR of a graph, the divergence theorem, conjugation
of a first-order operator by a positive function) are standard and no external
source is needed for any of them. Nothing in this proposal is taken from the
literature on trust.

## Claim classification

| ID | Claim | Class |
|---|---|---|
| C1 | `P_eps(R)=1_{sigma_eps^{-1}(R)}(J^Y)` is a PVM and `R\|->P_eps(R)` is a Boolean-algebra **homomorphism** | **established** (exact at every order; G1a/G1b/G6) |
| C1i | injectivity of `R\|->P_eps(R)` | **open**; sufficient condition stated, finite-spectral-support failure exhibited (G6-POS/G6-NEG) |
| C2 | no **further** star product enters the relations among the cut projections; `sigma_eps` itself is the star-conjugated symbol | **established** (statement corrected per M2; appH L3573-3577, L3935, L3956-3957) |
| C3 | `[z^a,\mathsf\Pi_b]=i delta_ab`, `[\mathsf\Pi_a,\mathsf\Pi_b]=0`, `\mathsf T_a(x^s-Gamma_eps)=0` at every order | **established** for the graph-tangent lift (G2.i-iii, 6 cases); **conditional** on the slice-graph hypothesis |
| C4 | the 325 "up to that tilt and the induced density" restriction is accounted for: tilt = tangency, density = one-particle weight | **conditional** (m6: the identification with the 325 lifted momenta is **not** established) |
| C5 | `B^\mu` and the momentum shift are both controlled by `log rho_eps`; `B_1=0`, `B_2=-(i/2)theta_0 d\|grad H_1\|^2` against the graph density | **established** (G4a-G4d', G9c; reproduces appH L4104-4106 and L4123-4124). The link is a one-line proportionality, **not** a new structural link (m7) |
| C6 | bilinear formal-adjoint identity `u D(v) rho - D^dag(u) v rho = i div(u v X rho)` for div-free `X` | **established** (G5b; pointwise, hence integral with decaying data; appH L3904-3906) |
| C7 | `[M_chi,\mathsf\Pi_k]=i d_k chi`; sharpening gives a unit surface density on `dR` | **established** for smooth `chi` (G3a/G3a'); the sharpening is a **distributional limit**, stated not computed |
| C8 | `s_1=v_1=theta_0 b` | **established** (G3b; appH L3954 verbatim) |
| C9 | the `epsilon`-coefficient of the pulled-back cut integral is `-∫_{dR} mu v_1·n` | **established** for constant `v_1` exactly (G3c) **and** for nonconstant `v_1` in d=2 and d=3 by two independent routes (G8). Round 1's attribution to G3c' was wrong (m3) and is corrected. The general change of variables is the standard one and is not separately machine-checked beyond `O(epsilon)` |
| C10 | the assembly is generators and relations on the slice one-particle space, not an operator algebra on the matrix Hilbert-Schmidt space | **scope limitation**, not a claim |
| C11 | `Q_X` resolvent-series convergence | **unresolved step** (carried from 346; not addressed) |
| C12 | existence / convergence / positivity / self-adjointness of any operator here | **not claimed** |
| C13 | "on nonconstant backgrounds" in the sense of route-(b) sub-problem 1 | **conditional** -- backgrounds in the constant-`theta_0` Darboux class with a slice-graph dressing; the hypothesis class is exactly that of 344/345/346 |
| C14 | the defect normal datum `-n_k` and the transport normal datum `v_1·n` do not coincide | **established** for the d=2 unit-circle witness and by the index/scalar type mismatch; **not** a classification over all `d` and all `b` (G7) |
| C15 | `rho^{-1/2}(-i∂)rho^{1/2}=-i∂-(i/2)∂log rho`; skew for the bilinear pairing with no residual; the plain lift leaves residual `i(∂rho)fg`; the reverse conjugation differs by `i∂log rho` | **established** as formal-adjoint identities (G10a-G10d). **No** self-adjointness or Hermitian-ness claim |
| C16 | the truncation `X_eps->theta_0` is order-consistent through `epsilon^2`, changes `B_3`, and `B_3=-i[theta_0^{mu beta}d_beta(grad H_1·grad H_2)+(1/2)theta_0^{alpha beta}(d_alpha v_1^mu)d_beta\|grad H_1\|^2]` | **established** (G9a/G9a'/G9b), re-derived independently; agrees with the datum at `scratch/gk347/gk347_d_centre.py` R2d |

## Proposed changes

### File 1: `chapters/appH-microscopic-proofs.tex` -- insertion only

**Anchor** (occurs exactly once; verified at offset 580010, line 4255, preceded
by a CRLF blank line; quoted verbatim from the live tree):

```
\paragraph{Missing step.}
Either route of the Problem~A item of Section~\ref{sec:ch17-done}:
```

**What is kept.** Every existing sentence of appH is kept byte-identical. The
change is purely additive: the payload is inserted immediately before the anchor.
No existing equation, caveat, status line or label is removed, replaced or
reworded. appH L3560-3562, L3630, L3697, L4018-4026 and L4255-4272 are untouched.

**Payload** (`payload_src_347_r2.tex`, 6,809 B LF, sha1
`01dc4cfbf16c88cf4759b237d9ada5ff97edb007`; 6,919 B after CRLF normalisation,
sha1 `d2f2e5954c720ea3047fef06ad562265b32dc386`):

```latex
\paragraph{Slice generators and relations on nonconstant backgrounds (formal
continuation; bounded).}
This paragraph assembles generators and relations on the slice one-particle
space from the slice, transport and state data of the preceding paragraphs,
rather than supplying a further ingredient. It does not construct the
Presentation-A algebra of Definition~\ref{def:rhoD}: the operators below are
new objects on the slice one-particle space, and their identification with the
first-order lifted momenta and cut recorded above is not established here.
Keep the notation of those paragraphs: the dressed coordinate
\(\sigma_\epsilon^\mu=y^\mu+\sum_{n\ge1}\epsilon^n s_n^\mu\), the slice graph
\(\Gamma_\epsilon(z)=\sum_{n\ge1}\epsilon^nH_n(z)\), the induced density
\(\rho_\epsilon=(1+|\nabla\Gamma_\epsilon|^2)^{1/2}\) of the slice, the dressed
flux \(X_\epsilon^{\mu\beta}=\theta_0^{\alpha\beta}\partial_\alpha\sigma^\mu\),
and the state kernel \(Q_X\) of the paragraph above. Four symbols are new here:
the slice tangent frame \(\mathsf{T}_a\), the lifted momenta
\(\mathsf{\Pi}_a=-i\mathsf{T}_a\), the cutoff multiplier \(M_\chi\) and the
symmetrisation shift \(-\tfrac{i}{2}\partial_\beta\log\rho_\epsilon\). The
material the missing step below names, namely slice, canonical momenta, state
and centre, is presented in four statements, the slice and the momenta together
and the cut as an extra clause. The slice and the cut are exact at every order
in \(\epsilon\); the centre clause is an exact bulk-term identity against the
graph density but does not extend the centre beyond first order; the state
clause is the one that remains formal.

The slice clause is exact. The slice is the graph of \(\Gamma_\epsilon\) over
the slice-transverse coordinates \(z\), so its tangent frame is
\(\mathsf{T}_a=\partial_a+(\partial_a\Gamma_\epsilon)\partial_s\), which
annihilates the graph-defining function \(x^s-\Gamma_\epsilon\), commutes
pairwise, and with the lifted momenta \(\mathsf{\Pi}_a=-i\mathsf{T}_a\) gives
\[
  [z^a,\mathsf{\Pi}_b]=i\,\delta_{ab},
  \qquad
  [\mathsf{\Pi}_a,\mathsf{\Pi}_b]=0,
\]
at every order in \(\epsilon\) and with no remainder. The first-order
restriction recorded earlier as holding ``up to that tilt and the induced
density'' is thereby accounted for: the tilt is exactly the graph tangency,
and the induced density is exactly the weight on the slice one-particle space.

The centre clause is a bulk-term identity against the graph density and is
carried by a single function. Against the graph density \(\rho_\epsilon\) of
the slice one-particle space the bulk term of the density-weighted adjoint is
\(B^\mu=-iX_\epsilon^{\mu\beta}\partial_\beta\log\rho_\epsilon\), with
\(\mathrm{div}\,X_\epsilon^\mu=0\), and the momentum-side object controlled by
the same function is the symmetrisation shift
\(-\tfrac{i}{2}\partial_\beta\log\rho_\epsilon\), which is
\(\mathsf{\Pi}_\beta=\rho_\epsilon^{-1/2}(-i\partial_\beta)\rho_\epsilon^{1/2}\)
and whose formal adjoint for the bilinear pairing
\(\int u\,v\,\rho_\epsilon\) used above is minus itself, with no residual bulk
term, while the plain lift \(-i\partial_\beta\) leaves the residual
\(i\,\partial_\beta\log\rho_\epsilon\). Since
\[
  \log\rho_\epsilon=\tfrac{\epsilon^2}{2}|\nabla H_1|^2
  +\epsilon^3\,\nabla H_1\!\cdot\!\nabla H_2+O(\epsilon^4),
\]
the bulk term vanishes at first order and its second-order term is
\(-\tfrac{i}{2}\theta_0^{\mu\beta}\partial_\beta|\nabla H_1|^2\), the recorded
values, and the momentum shift likewise begins at second order. This is the
Gauss-law side of the identification and it is density-sensitive: against the
cut Jacobian density the recorded bulk term is of order \(\epsilon\) and
generally nonzero, so the second-order Gauss-law centre depends on which
density the smearing uses. The centre identification and the lifted momentum
are thus governed by one computable function of the slice data.

The cut clause is exact and is a projection-valued measure. The dressed cut is
\(P_\epsilon(R)=1_{\sigma_\epsilon^{-1}(R)}(J^Y)\), the constant-block cut with
the region relabelled by the symbol, and \(\sigma_\epsilon\) enters only
through the set map \(y\mapsto\sigma_\epsilon(y)\), so that no further star
product enters the relations among the cut projections, the whole
noncommutativity being carried by \(\sigma_\epsilon\) itself. Hence
\(P_\epsilon(R)P_\epsilon(R')=P_\epsilon(R\cap R')\),
\(P_\epsilon(R)^2=P_\epsilon(R)\) and \(P_\epsilon(R)^*=P_\epsilon(R)\) hold
exactly at every order, and the map \(R\mapsto P_\epsilon(R)\) is the pullback
of the constant-block projection-valued measure along \(\sigma_\epsilon\), hence
a homomorphism of Boolean algebras. It is injective, and therefore an
isomorphism onto its image, only if \(\sigma_\epsilon\) does not identify two
regions that differ on a set of positive spectral measure of \(J^Y\); that
condition is not established here, and it fails outright when the spectral
measure of \(J^Y\) is carried by a finite set.

The cut and the momenta do not commute with each other, and the defect is a
boundary flux whose normal datum differs from that of the recorded transport.
For a cutoff \(\chi\) equal to one on the relabelled region,
\[
  [M_\chi,\mathsf{\Pi}_k]=i\,\partial_k\chi,
\]
the density term cancelling because it is a multiplication, and as \(\chi\)
approaches the indicator of the region this is a unit surface density on the
boundary, with normal datum \(-n_k\) for \(n\) the outward normal. The
recorded first-order boundary transport is a different object with a different
datum: with \(s_1=v_1=\theta_0b\), the \(\epsilon\)-coefficient of the
pulled-back cut integral is \(-\int_{\partial R}\mu\,v_1\cdot n\), a scalar
density, the divergence-theorem form of the first-order boundary term, the
induced Jacobian being load-bearing as soon as \(v_1\) is nonconstant. The two
normal data do not coincide, so the defect is not the transport.

These are formal statements about generators and relations on the slice
one-particle space. They do not establish existence, convergence, positivity
or self-adjointness of any operator; they do not resolve the unresolved
resolvent-series convergence of the state kernel \(Q_X\); they do not
construct the algebra as an operator algebra on the matrix Hilbert-Schmidt
space, nor the algebraic inclusion of the missing step below generated by
\(K_0\) or by \([\hat X,\Phi]\), and they supply neither the reduced state nor
the modular Hamiltonian of Definition~\ref{def:rhoD}; they do not extend the
centre beyond first order; they do not address the identification sub-problem;
and Assumption~\ref{ass:dictionary} is not derived. The slice-generators
paragraph leaves Problem~A OPEN, CRITICAL PATH for the matrix-derived label,
and its completion PROGRAMME CONDITIONAL.
```

### Stale passages elsewhere

Round 1 stated "Stale passages elsewhere: **none**". That was wrong (B3). The
corrected statement:

The insertion creates a **reading** relation, not a conflict, with four
integrated passages, and no edit to any of them is required or made:

- **appH L3560-3562** -- "the Presentation-A algebra of
  `Definition~\ref{def:rhoD}` is constructed on nonconstant backgrounds at first
  order in the background gradient." The round-1 payload read as extending this
  to every order. The round-2 payload says explicitly that it does **not**
  construct that algebra and that the identification of its operators with the
  first-order lifted momenta and cut recorded above is not established here. The
  two statements then concern different objects at different orders and do not
  collide.
- **appH L3630 and L3697** -- "They do not construct ... orders beyond the
  first." The round-2 payload claims nothing beyond first order for the centre
  and disclaims constructing the algebra, so these remain true unamended.
- **appH L4020-4021** -- "The Presentation-A algebra of
  `Definition~\ref{def:rhoD}`, the momenta, the state and the centre are not
  extended beyond first order." The round-2 caveat repeats this for the centre
  ("they do not extend the centre beyond first order") and disclaims the rest.
- **ch06 L162-164** -- untouched. The tier drift between ch06 and appH on the
  first-order algebra is review finding **m10**, pre-existing, not caused by 347,
  and queued for the author; neither passage is edited here.

No other passage in `chapters/` is stale, duplicated or contradicted by the
insertion. Tree-wide greps for the payload's distinctive phrases (literal
substring counts over `chapters/*.tex`) found zero prior occurrences of
`M_\chi`, "Boolean", "unit surface density", "slice algebra",
`\mathsf{T}`, `\mathsf{\Pi}`, "Gauss-law side", "slice-generators",
"symmetrisation" and "the defect is not the transport" before this
insertion.

Two payload phrases are **already corpus vocabulary** and are used
deliberately rather than introduced. "density-sensitive" occurs once, at
appH L3904 ("The centre identification is density-sensitive."), which is
the sentence the centre clause extends; the payload therefore continues an
existing corpus distinction instead of naming a new one. "Gauss-law" occurs
eight times (appH L3688, L3912, L5941, L6932, L7465, L7493, L7636, L7688),
although the compound "Gauss-law side" does not occur. The braced
`\mathsf{T}` and `\mathsf{\Pi}` are new; the unbraced `\mathsf T` is not
(49 occurrences, breakdown in the m2 row). The corpus mixes `symmetrised`
(appH L220, L4814, L10113, L10246) with `symmetrized` (appH L155, L7912,
L10693, L10697); the payload's `symmetrisation` follows the `-ise` form.
`1_{\sigma^{-1}(R)}(J^Y)` occurs 5 times (appH L2289, L3577, L3848,
L4017, L4142) and the payload's use is the same notation at the same
meaning.

### File 2: `bib/namcg.bib` -- no change

No citation is added.

## Verification scripts

All under `proposals/347-presentation-a-algebra-assembly/`. Round-1 artifacts
are unmodified; every round-2 file carries an `r2` name.

| File | What it checks |
|---|---|
| `verify_347_r2.py` | **PIN** repo pins (appH bytes/sha1/CRLF/BOM, anchor uniqueness, offset 580010, line 4255, blank-before) with a perturbation control. **G1** cut is a PVM and the pullback is a Boolean homomorphism, with the non-pullback and noncommuting controls of round 1. **G6** (new, B1) injectivity of `R\|->P_eps(R)`, positive and negative regimes, exhaustive over the full power set: 13 assertions and 2 controls (shrink the support / enlarge the support). **G2** slice CCR over 6 `(d,s,N)` cases. **G3** defect commutator for both lifts, mollified unit flux, `s_1=v_1=theta_0 b`. **G7** (new, B2) normal-data non-coincidence with five controls. **G8** (new, m3) O(`epsilon`) transport with nonconstant `v_1` in d=2 and d=3, faces and Gauss, Jacobian load-bearing. **G4** shared `log rho_eps`, `B_1`, `B_2`, the shift. **G9** (new, m4) truncation order-consistency through `epsilon^2` plus an independent re-derivation of `B_3`. **G5** bilinear formal adjoint. **G10** (new, m5) the pairing, the formal adjoint of the conjugated lift, the plain-lift residual, and the reverse conjugation. |
| `make_payload_347_r2.py` | kit self-test; source hygiene with 7 injected controls; PRE pin with 3 controls; anchor with 4 controls; escape-survival with 2 controls; the 23 kit guards with their positive controls; **34 package-specific guards the kit does not have** (m2 rename, B1/B2/B3 wording, M1 density qualifier, M2 star-product clause, m1 four-statement correspondence, m5 pairing wording, m8 inclusion, no `E_J`, no `\label`, token-count pins) each with an injected control; splice with 3 controls. |
| `payload_src_347_r2.tex` | the payload source, LF-only, ASCII, no BOM, no trailing whitespace. |
| `appH-spliced-347-r2.tex` | PRE with the payload spliced before the anchor; the compile-certificate input. |
| `output_verify_347_r2.txt`, `output_payload_347_r2.txt`, `output_cert_347_r2.txt` | persisted stdout of the three runs. |
| `patch_proposal_347_r2.py` | not a verification script: the nine asserted
  exactly-once edits that took `proposal-r2.md` from its draft to this text
  (filled the two reproduction-pack placeholders with the measured run, and
  corrected the grep claims in "Stale passages elsewhere" and the m2 row).
  Re-running it against the patched file trips its own exactly-once
  assertions and exits nonzero, which is the intended behaviour; it is kept
  so the corrections are auditable rather than invisible. |

### Reproduction pack

Run from the repository root `C:/Users/redgi/Projects/namcg-lab@gpu`.

**(1) Verification pack.**

```
python -I proposals/347-presentation-a-algebra-assembly/verify_347_r2.py
```

Expected invariant output: exit code 0; the script prints its tally and
then the verdict, so the final four lines are (the `elapsed` value varies
with machine load; 209.9s was observed)

```
checks / controls run : 299
failures              : 0
elapsed               : 209.9s
RESULT                : ALL CHECKS AND CONTROLS PASS
```

with exactly 299 result lines, 274 tagged `[PASS]` and 25 tagged
`[CTRL FIRED]`, and zero lines tagged `[FAIL]` or `[CTRL VACUOUS]`.
Per-group tallies, for a faster partial check: PIN 8/3, G1 120/0,
G1b 54/0, G1c 1/1, G1d 1/1, G6 13/2, G2 24/0 plus G2-controls 1/2,
G3 5/2, G3b 1/0, G7 6/5, G8 18/0, G4 9/1, G9 6/2, G5 2/3, G10 5/3
(PASS/CTRL). In particular these must all be present and pass:
`G6-POS  R |-> P_eps(R) is injective when the support exhausts X`,
`G6-NEG  R |-> P_eps(R) is NOT injective when X exceeds the support`,
`G6-NEG  their difference lies entirely off the spectral support`,
`G7c  BOTH slots simultaneously: no solution`,
`G8c  explicit face sum = Gauss ... (d=2)` and `(d=3)`,
`G8d  eps-coefficient of the pulled-back integral = -Int_{dR} mu v_1.n` for both
`d`, `G9a' the truncation DOES change B_3`, `G9b B_3 from the full flux matches
the independent re-derivation`, `G10b <S f,g>_rho + <f,S g>_rho = -i d(rho f g)`,
`G10c the plain lift leaves the residual`.

**(2) Generator / splice.**

```
python -I proposals/347-presentation-a-algebra-assembly/make_payload_347_r2.py
```

Expected invariant output (all observed; persisted in `output_payload_347_r2.txt`):

```
SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)
payload guards: CLEAN
POST arithmetic: 1859491 + 6919 = 1866410  OK
generator controls fired : 53
generator controls dead  : 0
GENERATE OK
```

Exit code 0. `PRE sha1 c83805d5152d5c2c58ecc1c6548cef8b57923af5` (1,859,491 B),
`INS sha1 d2f2e5954c720ea3047fef06ad562265b32dc386` (6,919 B, 109 CRLF),
`POST sha1 959d93ec045cfa4a1e8ab65ee827cb6933182a70` (1,866,410 B), anchor at
PRE line 4255 and POST line 4364, payload occupying POST lines 4255-4363.

**(3) Out-of-repo compile certificate.** The scratch directory must be outside
the repository; the one used is deleted afterwards.

```
python scripts/payload_kit.py cert C:/Users/redgi/AppData/Local/Temp/cert347r2 chapters/appH-microscopic-proofs.tex=proposals/347-presentation-a-algebra-assembly/appH-spliced-347-r2.tex --probe "Slice generators and relations" --probe "homomorphism of Boolean algebras" --probe "the defect is not the transport" --probe "carried by a finite set" --probe "paragraph leaves Problem"
```

Expected invariant output: `CERT PASS`, exit 0, `undefined citations: 0,
undefined references: 0, multiply defined: 0`, `bibtex Warning--: 0`,
`Overfull hbox: total 1, > 2.0pt 0`, five probes with counts 1, 1, 1, 1, 3
`git diff --check rc=0`, and the injected trailing-space control `rc=2 -> FIRED`.

Observed, persisted in `output_cert_347_r2.txt` (exit 0):

```
compile certificate (cert): out-of-repo copy of namcg-book7.tex, chapters/, bib/, figs/, frontmatter/, graphics
959d93ec045cfa4a1e8ab65ee827cb6933182a70 chapters/appH-microscopic-proofs.tex (1866410 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 1, > 2.0pt 0, max 0.245pt
Output written: 728 pages, 5041141 bytes
probe 'Slice generators and relations': 1
probe 'homomorphism of Boolean algebras': 1
probe 'the defect is not the transport': 1
probe 'carried by a finite set': 1
probe 'paragraph leaves Problem': 3
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
control (trailing space injected): git diff --check rc=2 -> FIRED
scratch trees removed: True
CERT PASS
```

The page count is unchanged from the round-1 certificate (728 pages) and the
single Overfull `\hbox` in the whole build is 0.245pt, well under the 2pt
threshold, so the insertion adds no right-margin breach. The fifth probe returns
3 rather than 1 because "paragraph leaves Problem" also occurs in three earlier
integrated paragraphs; it is therefore a presence probe, not an identity probe,
and the identity of this paragraph's status sentence is pinned instead by the
generator's `closer-token` guard, which requires
"paragraph leaves Problem~A OPEN" exactly once in the payload.

**Right-margin discipline.** The certificate scan reports zero Overfull
`\hbox` above 2pt. The longest inline math body in the payload is 76 bytes,
below the kit's `max_inline=90` pin, and no display in the payload is longer
than the corresponding round-1 display that already compiled clean.

### Limitations of the pack (recorded, per m4)

- **G4 truncates the flux.** Round 1's G4 (and this round's G4) sets
  `X_eps -> theta_0` in `B^mu=-iX_eps^{mu beta}d_beta log rho`. G9 shows this is
  order-consistent for `B_1` and `B_2` and that it changes `B_3`. **Any future
  package claiming an `O(epsilon^3)` centre result must not inherit this
  truncation.** G9 supplies the full-flux `B_3` (C16) so that the limitation is
  bounded rather than open.
- **G8 covers the `O(epsilon)` coefficient only.** The inverse map used is
  `G_eps(y)=y-epsilon v_1(y)`, which is the inverse of
  `sigma_eps(y)=y+epsilon v_1(y)+O(epsilon^2)` to `O(epsilon)`; the check is
  therefore an `O(epsilon)` statement, as the payload claims. The residual
  `det D G_eps - (1-epsilon div v_1)` is asserted to be `O(epsilon^2)`, not zero.
- **G6 is a finite model.** It exhibits the two regimes of a set-map/spectral-
  support pair; it says nothing about the corpus's actual `J^Y`, whose spectral
  measure is not computed here.
- **G7 is a witness plus a type argument**, not a classification over all `d`
  and all `b` (§4).
- **No check in this pack establishes existence, convergence, positivity or
  self-adjointness of any operator**, and none is claimed.
- Runtime: 209.9s observed, dominated by G8's symbolic expansions (~175s)
  and G6's `2^18`-region enumeration (~32s); G2 is ~32s and every other
  group under 2s. All of G6, G7 and G8 are exact rational or exact
  polynomial arithmetic; there is no numerical tolerance anywhere in the
  pack. G6 is written in `fractions.Fraction` rather than sympy because the
  sympy form of the same enumeration exhausted memory (>6.8 GB RSS, no
  result in 150s); the assertions are identical, and the rewrite is a
  performance choice, not a weakening.

## Decisions Taken

Binding orchestrator decisions were followed and are not re-litigated: **B3
route (b)**; **m2 rename** to `\mathsf T_a` / `\mathsf\Pi_a` rather than a
disambiguation clause; **B2** deletion of the identification.

Decisions I took myself, all of which change no status, priority, completion
label, Chapter 17 scope, critical-path set or core assumption:

1. **m5 wording corrected against the review's snippet.** The snippet says the
   conjugated shift "is symmetric for the bilinear pairing `∫ u v rho_eps`".
   Under that pairing it is **skew**: `<Sf,g>_rho+<f,Sg>_rho = -i∂(rho f g)`, a
   total derivative, so the formal adjoint is `-S`. The payload states the
   bilinear pairing and the formal-adjoint property that holds for it, and adds
   the plain-lift residual as a contrast. Rejected alternatives: (i) keep
   "symmetric" -- false, and the gatekeeper will re-derive it; (ii) switch to
   the conjugated pairing and say Hermitian -- true but it is a
   self-adjointness claim, excluded by the dispatch, and it would contradict the
   payload's own bilinear centre clause; (iii) rename the object to
   "`rho^{1/2}`-conjugation shift" and state no property -- allowed by m5 but
   weaker, and it would drop a verified identity. Full derivation in §6(a) and
   group G10.
2. **Title.** "Slice generators and relations on nonconstant backgrounds
   (formal continuation; bounded)" rather than the snippet's "Generators and
   relations of the Presentation-A slice algebra ...". Reason in §6(b). The
   first sentence still names the Presentation-A algebra of `def:rhoD` explicitly
   and denies constructing it, so nothing is lost.
3. **Cut notation.** The payload uses the corpus's own
   `1_{\sigma_\epsilon^{-1}(R)}(J^Y)` (appH L3577 and 4 further use sites)
   instead of round 1's `E_J(sigma_eps^{-1}(R))`. `E_J` occurs zero times in
   `chapters/`; the corpus form introduces no new symbol. The phrase "the
   constant-block cut with the region relabelled by the symbol" is verbatim
   appH L3577-3578.
4. **"electric centre" -> "centre" in the caveat.** Round 1's caveat said "they
   do not extend the electric centre beyond first order". The payload's centre
   clause is the **Gauss-law** centre (appH L3688-3689 distinguishes the two), so
   "electric" was the wrong qualifier; appH L4020-4021 itself says "the centre".
5. **m8 implemented as a replacement, not only an addition.** The review's B3
   snippet adds the `def:rhoD` clause after "nor the inclusion generated by the
   cut with the momenta;", while m8 says that phrase mis-describes the corpus
   inclusion. Both are applied: the mis-description is replaced by "the
   algebraic inclusion of the missing step below generated by `K_0` or by
   `[\hat X,\Phi]`" (appH L4268-4270) and the `def:rhoD` clause is added.
6. **m1 dash style.** The review's M1 snippet uses `--` around the four-item
   list; the payload uses "namely", which is shorter and avoids a right-margin
   compound. Same content.
7. **G6 model size.** 16-point spectral support and an 18-point codomain sample,
   exhaustive over the full power set (`2^16` and `2^18` regions). Chosen over a
   smaller model so that the positive case is a bijection rather than an
   accident, and over a larger one for runtime (31 s).
8. **G6 implemented in exact rational arithmetic, not sympy.** The first
   attempt used sympy expressions and exceeded 2.5 minutes and 6.8 GB RSS
   without completing; the `Fraction` version completes the same assertions in
   31 s. This is recorded in the script's own comment so the gatekeeper does not
   read it as a weaker check.
9. **G8 region and integrand.** Unit box, `v_1=theta_0 b` with `b=A-dG` for
   concrete polynomial `A`, `G`, and a concrete nonconstant `mu`, in d=2 and
   d=3, with `div v_1 != 0` asserted so that the induced Jacobian is genuinely
   load-bearing (round 1's constant-`v_1` control had `div v_1 = 0`).
10. **Package guards added to the generator.** The kit lacks guards for the
    round-2 wording corrections, so 34 of them are added in
    `make_payload_347_r2.py` with their own injected positive controls, per
    CLAUDE.md. Six of the first attempts were dead (a `req` control that deleted
    only the first of several occurrences); fixed by deleting every occurrence.
11. **No new label, no new citation, no new number** that does not already
    appear in the repository. The only numerals in the payload are `0,1,2,3,4`
    as subscripts and orders, as in round 1.

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger fires. Trigger 1 (a critical-path step
derived from the matrix theory) does not fire: route-(b) sub-problem 1 remains
open and the package derives no step of it. Trigger 2 (a missing link closed
without new unsupported inputs) does not fire: the two round-1 "linking" claims
were false and are deleted, and no replacement link is supplied. Trigger 3
(`PRIOR-CLAIM-ERROR`) does not fire: the corpus records consumed here
(appH L3560-3562, L3577-3588, L3688-3689, L3904-3913, L3954, L4020-4021,
L4104-4106, L4123-4124, L4264-4272) were re-read and are correct as stated.
Trigger 4 and 5 do not apply. Round 1's assessment ("routine") stands; the
round-2 corrections are restatements with sharper scope plus one verified
identity (C15) and one bounded negative (C14), which is squarely the
"restatements with sharper scope" routine category.

## Status-label recommendation

**None.** The critical-path list re-derived from ch17 `sec:ch17-done`
(L710-752) and the problem-ledger appendix is A, B, C, D1, E, F, G-derived, N,
with H, I, J optional within their stated scopes. Problem A stays
`Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
Completion: PROGRAMME CONDITIONAL.` (appH L16-17). No status, priority or
completion classification is added, removed or changed anywhere in this
package, and the payload's closing sentence restates appH L16-17 without
altering it.

## Author decision needed

**None for the corrections themselves.** One item is queued, not raised:

- **m10** (pre-existing tier drift between ch06 L162-164 and appH L3560-3562 on
  the first-order algebra) is queued for the author per the dispatch and is not
  acted on. Neither passage is edited. If the author resolves it, the resolution
  should be anchored together with whichever of the two tiers is adopted, since
  the round-2 payload is deliberately silent on the tier question: it neither
  extends nor re-dates appH L3560-3562.

No `STRUCTURAL` item is raised. The package changes no definition, assumption,
scope statement or status passage, and spacetime and the metric remain emergent
throughout.

## Remaining open step

What would still be needed to close the original target, "constructing that
algebra on nonconstant backgrounds, with its slice, canonical momenta, state and
centre":

1. **An actual algebra.** A multiplication, closure, involution and an inclusion
   on an operator algebra on the matrix Hilbert-Schmidt space, with the
   generators of this package shown to be its elements. This package produces
   relations only, and says so.
2. **The identification (route (a), queued separately as proposal 348).** Proof
   that `\mathsf T_a`, `\mathsf\Pi_a`, `P_\epsilon` and `B^\mu` **are** the 325
   first-order lifted momenta and cut, and an explicit statement that appH
   L3560-3562 is being extended beyond first order. This is the step that would
   convert the package from a presentation into a derivation-grade advance; it
   requires revising appH L3630, L3697 and L4020-4021 and engages protocol 3(c).
   It was **not** taken here by binding orchestrator decision.
3. **Injectivity of the cut homomorphism** for the corpus's `J^Y` and
   `sigma_eps`, or the precise hypothesis under which it holds (C1i). G6 shows
   both outcomes are possible and exhibits each; it does not decide the corpus
   case.
4. **The cut/momentum cross-relation.** This package shows the two do not
   commute, identifies two boundary fluxes and shows their normal data differ.
   The operator identity relating them is missing and is currently unnamed.
5. **The centre beyond first order**, with the density-dependence of appH
   L3911-3913 settled rather than carried. G9/C16 supplies `B_3` with the full
   flux, which is an input to this step, not the step.
6. **`Q_X` analytic completion** (C11, carried from 346): resolve or bound the
   resolvent-series convergence. This is the only thing keeping the state clause
   formal.
7. **The identification sub-problem** (appH L4268-4272), gated on 2.

## Ranked open avenues after this result

Ranked derivation-first, per the 2026-11-20 author directive: avenues whose
exploration could yield positive derivation-grade data for a named missing step
come first; avenues whose only plausible outcome is the same negative in a
further named class are recorded at the bottom and are **not** proposed as the
next package while anything positive-aimed is open.

1. **Route (a): prove the identification and extend appH L3560-3562 to every
   order (positive-aimed; the single largest advance available).** Success
   criterion: an explicit proof that the payload's `\mathsf T_a`, `\mathsf\Pi_a`,
   `P_\epsilon(R)` and `B^\mu` coincide with the 325 first-order lifted momenta
   and cut, plus the text edits to appH L3630/L3697/L4020-4021. Gated on
   nothing unresolved. This is what would convert C4 from conditional to
   established and would make the package a derivation-grade step on the named
   missing step. Queued separately as proposal 348 by orchestrator decision;
   what transfers from this package is G2 (the chart CCR over six cases), G6
   (the homomorphism half, which route (a) inherits unchanged) and G9/C16 (the
   full-flux `B_3`, which route (a) needs for any every-order centre claim).
2. **Establish injectivity of `R\mapsto P_\epsilon(R)` for the corpus's `J^Y`
   and `sigma_eps`, or state the precise hypothesis (positive-aimed).** Success
   criterion: a proof or a counterexample for the corpus objects, not for a
   model. G6 supplies the exact dichotomy and the two witnesses, so the open
   content is only the spectral measure of `J^Y`, which appH L3573-3576 already
   constrains (one commuting tuple). This is what avenue 1's Boolean part needs;
   it does **not** need inheritance of the Boolean algebra, which round 1 wrongly
   assumed.
3. **Supply the actual cut/momentum cross-relation (positive-aimed; currently
   unnamed).** Success criterion: an operator identity, or a proof that none
   exists in the stated class. G7 bounds what it cannot be: it is not a
   contraction of one normal datum into the other.
4. **`Q_X` resolvent-series convergence (positive-aimed, analytic; independent
   of 1-3, can run in parallel).** Success criterion: convergence or a bound.
   This is the only thing keeping the state clause formal, and it is carried
   from 346.
5. **Centre beyond first order via the `log rho_eps` lever (positive-aimed),
   with the density-dependence of appH L3911-3913 settled rather than carried.**
   Success criterion: `B_3` and beyond computed against a **declared** density,
   with the Gauss-law/electric distinction of appH L3688-3689 respected. G9/C16
   supplies `B_3` with the full flux against the graph density.
6. **The identification sub-problem (appH L4268-4272), gated on 1.**

**On the record, not proposed as the next package:**

7. **(negative-aimed, deprioritized)** Extending the C14 non-coincidence of the
   two normal data from the d=2 unit-circle witness to a classification over all
   `d` and all `b`. The type obstruction (covector versus scalar) is already
   general and is stated as such in the payload; a classification would sharpen
   a statistic of an object the integrated text records as carrying no data for
   the target, and would not move any missing step. Recorded because it arose;
   not proposed.
8. **(negative-aimed, deprioritized)** Pushing the G6 injectivity analysis to
   further finite models. The dichotomy is already exhibited in both directions
   with paired controls; more models add no data for the corpus case, which is
   what avenue 2 asks.

## Special instructions for the gatekeeper

**Scope limits.** This is a presentation-and-bounded-negative package. It must
not be read as, and the integrated text must not say, that the Presentation-A
algebra of `def:rhoD` is constructed, that route-(b) sub-problem 1 is advanced
to a derivation, that the centre is extended beyond first order, or that any
Boolean-algebra isomorphism holds.

**What must not be asserted.** No existence, convergence, positivity or
self-adjointness claim (the payload's caveat says so explicitly and the dispatch
requires it). No identification with the 325 objects. No inheritance of the
Boolean algebra from the constant block. No statement that the defect **is** the
transport, or that the two normal data agree. No claim that ch06 L162-164 or
appH L3560-3562 is stale (m10 is queued for the author).

**Two places where I deviate from the review's corrected snippet.** Please
re-derive both; if you disagree, narrow the payload rather than the argument.

1. **m5 (payload centre clause, and group G10).** I do not write "is symmetric
   for the bilinear pairing". I write that the formal adjoint for that pairing
   is **minus itself**, with no residual bulk term, and that the plain lift
   leaves the residual `i ∂_β log rho_ε`. Derivation in §6(a); check G10b/G10c.
   The relevant identities are
   `<Sf,g>_rho + <f,Sg>_rho = -i ∂(rho f g)` for `S=rho^{-1/2}(-i∂)rho^{1/2}`,
   and `<Pf,g>_rho + <f,Pg>_rho = -i rho ∂(fg)` for `P=-i∂`, whose difference
   from `-i∂(rho fg)` is `i (∂rho) fg`.
2. **Title (payload line 1).** I drop "algebra" from the snippet's title stem.
   Reason in §6(b); guard `ban-algebra-title`.

**What to re-check.**

- G10's three identities and the G10c control (the plain-lift residual). This is
  the only place where I assert a property the review's snippet asserted
  differently.
- G9's `B_3`. I re-derived it independently and it agrees with the datum at
  `scratch/gk347/gk347_d_centre.py` R2d, which I did **not** run or import. If
  your R2d expression differs from C16, C16 is the one to re-check.
- G8's d=3 case, including the assertion that
  `det D G_eps - (1-epsilon div v_1)` is `O(epsilon^2)` rather than zero, and
  that `div v_1 != 0` (round 1's constant-`v_1` control had `div v_1 = 0`, which
  is why m3 was a real gap).
- G6's negative regime: the colliding pair's symmetric difference must lie
  entirely off the spectral support, and the two controls (shrink the support /
  enlarge the support) must both fire.
- The 34 package guards in `make_payload_347_r2.py` and their controls. Six were
  dead on the first run (a `req` control deleting only the first of several
  occurrences); the fix deletes every occurrence. Please confirm none is dead
  now.
- The payload's use of `1_{\sigma_\epsilon^{-1}(R)}(J^Y)` in place of round 1's
  `E_J(...)`: confirm this is the corpus notation at appH L3577 and that no
  reader will take the eps-subscripted form as a new object.
- The m2 rename against the corpus's existing `\mathsf T`. The unbraced
  literal is occupied (21 transpose superscripts `^{\mathsf T}`; 28 in the
  L8793-L8972 equivariant-class block, where `\mathsf T_{ab}{}^c` is the
  torsion). The payload uses the braced, single-subscript `\mathsf{T}_a`
  and declares it new in its own notation list. Please confirm you do not
  block on this as a collision; the naming decision itself is binding and
  is not reopened here, and no disambiguation clause was added because the
  decision ruled that out.

**Mechanical notes.** The round-1 artifacts are unmodified and can be
re-run for comparison. `proposals/344-every-order-dressed-symbol-cut/verify_A_cut.py`
was never run, imported or read. Nothing under `scratch/gk347/` was modified;
its scripts were read for route ideas only and none is imported. No git write
command was run. The compile-certificate scratch directory
`C:/Users/redgi/AppData/Local/Temp/cert347r2` is outside the repository and is
removed by the kit.