# Proposal 229-f-h2-b2-gauge-invariant-completion, round K=1

Target: frontier edge `F.h2-b2-gauge-invariant-completion` (gap F, chain 5, rank 22) — the
gauge-invariant completion of the B₂ channel in the H2-relaxed one-loop condensate-sector
action of Presentation B. This is the direct continuation of item-228 avenue 1
(`proposals/228-f-h2-relax-dynamical-connection/proposal-r2.md` L280-286), with the
review-r2 finding-2 requirement that the package compute the FULL new `ΛUV²(∂σ)²` content
(endomorphism channel + cross-channel first-order part), not the endomorphism channel alone.

## Result

Two decisive results, both within the item-228 hypothesis class (H2 relaxed, algebraic
auxiliary field `a_μ`, pure-trace background `Φ̄=(v+σ)I`, `Ā=0`, flat scaffold, one loop),
both PROGRAMME-CONDITIONAL on Problem A through `ass:dictionary`:

**Part A — the gauge-covariant elimination settles the success criterion: `δW` SURVIVES.**
The coefficient `δW = −ΛUV²(∂σ)²/(π²(v+σ)²)` of item-228 C-r survives a gauge-covariant
elimination; it is not cancelled or shifted. Three independent facts, the first two
machine-checked in `verify229_r1.py` Section E:
1. The a-elimination is a Schur complement of the gauge-invariant quadratic form
   `Tr(W†W)` (`W=D_μΦ` covariant); its residual `−Tr(J†J)/(v+σ)²`, `J=i[(v+σ)dP+(∂σ)P†]`,
   is gauge-invariant because the trace of a conjugated Hermitian norm is. (established,
   structural; the channel content of the residual is machine-checked, B1-B4.)
2. The pure-trace slice completely breaks the gauge symmetry: the stabilizer of `(v+σ)I`
   under `Φ→UΦ` is trivial (E1), the gauge-orbit direction in `Φ` is `i(v+σ)α≠0` (E4), and
   the Faddeev–Popov ghost operator at the background is proportional to `(v+σ)I`, hence a
   `ln(v+σ)` volume term with no `(∂σ)²` (E5). No zero mode and no ghost `(∂σ)²` can cancel
   `δW`.
3. The gauge law is the corrected one of review-r2 finding 1,
   `A→UAU†−i(dU)U†`, infinitesimally `δα=∂α+i[α,A]`, machine-checked as the unique law making
   `D_μΦ=∂_μΦ−iA_μΦ` covariant (E2); the wrong sign breaks covariance (CTRL-2 fires).

**Part B — the full new `ΛUV²(∂σ)²` content is the B₂² endomorphism channel alone; the
cross-channel first-order part contributes ZERO.** Review-r2 finding 2 required the complete
coefficient, because the `2B₁B₂/O_a` cross channel enters the φ-operator as a
first-order-derivative part with coefficient `∂σ/r`, and the recorded endomorphism-linear
mechanism (appH L4946-4954, derived for an operator without a first-order part) does not
cover it; the heat-kernel `a₂` of such an operator generically contains terms quadratic in
the first-order coefficient. That concern is resolved: the cross channel
`−(2∂σ_μ/r)[Tr(U∂_μU)−Tr(W∂_μW)]` is a total derivative (C1-C2), its
integrated-by-parts endomorphism `E_cross=(□σ/r−∂σ²/r²)·diag(T,−T)` is TRACELESS (C3, at
n=2 and n=3), and the one-loop determinant sees only the symmetric part of the fluctuation
operator, so no `b²`-type term arises. Hence the full new `ΛUV²(∂σ)²` content equals the
item-228 B₂² endomorphism value `δW=−ΛUV²(∂σ)²/(π²(v+σ)²)`; finding 2 is discharged.

**Problem F is NOT closed.** Its missing step (appH L4565-4571, L5089-5095) — specify the
gauge-fixed fluctuation/Goldstone/diffeomorphism-ghost/local-Lorentz-ghost operators and
weights, per-sector proper-time limits, the continuation and the counterterm scheme, then
evaluate the weighted `a₁` and curvature-linear `a₂`; and discharge `ass:emergent-op` or
replace it — is untouched. `δW` is a candidate ingredient for that step, not a derivation of
it: it is σ-running (matches the recorded constant induced coefficient only at `σ=0`) and is
not the constant-coefficient induced Einstein–Hilbert term of `ass:emergent-op`. Problem F
remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

**Payload: SHIPS, fully certified** (guards CLEAN + 22 positive controls fired + splice
accounted + backslash-survival clean + out-of-repo compile certificate PASS: overfull hbox
>2pt = 0, undefined refs = 0, probe found). One conditional paragraph inserted beside the
Problem-F missing-step statement; no new `\label`, no `\cite`; σ-running and gauge caveats
carried verbatim. See "Proposed changes".
## Target and status

**Problem.** Problem F, problem-ledger appendix (`chapters/appH-microscopic-proofs.tex`,
`\label{sec:status-F}` L4553). Ledger label read live (L4555-4559): *"Status: OPEN. Priority:
CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. Reduced-scope result: treating
`G_eff` as an input leaves F OPEN and does not satisfy the matrix-derived criterion."*

**Original target.** The Problem-F missing step, read live at two places:
- L4565-4571 (`\paragraph{Missing step.}`): *"Specify the gauge-fixed fluctuation, Goldstone,
  diffeomorphism-ghost, and local-Lorentz-ghost operators and weights; per-sector proper-time
  limits; massive threshold functions if masses are resummed; the continuation; and the
  finite-counterterm scheme. Then evaluate the weighted `a₁` and curvature-linear `a₂`
  contributions in that scheme. Until this is completed, Problem F remains open, and the
  asserted `N_eff=+2` count does not close it."*
- L5089-5095 (paragraph *What the two preceding results imply for Problem F (conditional; not
  closure)*): *"the missing step of Problem F includes discharging
  `Assumption~\ref{ass:emergent-op}`, or replacing it by another derived ingredient. Not
  covered here: integration of the auxiliary `A_μ` in the first result, ... No value or sign
  of `G_eff` follows. Problems B, C, D and F remain open."*

This package addresses exactly the named gap *"integration of the auxiliary `A_μ` in the
first result"* (L5095-5096): the gauge-covariant completion of the dynamical internal
connection channel whose endomorphism term item-228 C-r produced. It is the item-228 avenue-1
target with the review-r2 finding-2 full-content requirement.

**Dependencies / gating.** ch17 L671-676, quoted verbatim: *"Problems A and E are not placed
in this sequence. Each removes a premise (Assumption~\ref{ass:dictionary} and
Assumption~\ref{ass:lorentzian}) that several items above use, so either may be attacked at
any point. A derivation of B or F that still invokes Assumption~\ref{ass:dictionary} is
DERIVED only after Problem A is."* Every positive claim here is PROGRAMME-CONDITIONAL on
this A-gating.

**Classification of the result.** PROGRAMME-CONDITIONAL, NOT DERIVED. `δW` is a candidate
ingredient for the missing step, not a derivation of it (σ-running; not the
constant-coefficient induced EH term of `ass:emergent-op`). No label changes.

**Current critical-path set (re-derived, not assumed).** From ch17 "What `finished` would
mean" (`\label{sec:ch17-done}`, L697-715) and L688-690 (*"Problems H, I, and J are optional
within their stated scopes"*), at the full-GR / matrix-derived scope the critical-path
problems are A, B, C, D1, E, F, G-derived, N; H, I, J optional. This matches the standing
scope statement. Of these, Problem F is the target here and is OPEN / CRITICAL PATH /
PROGRAMME CONDITIONAL (ledger L4555-4559). Discrepancies: none found between the ch17
criterion and the ledger for F.

## Source reading

**digest + targeted reads.** The tree is permanently dirty; per the standing memory note
`make_digest --check` is vacuous on a dirty tree, so the digest was NOT relied on for
freshness. Every anchor below was read against live bytes this round.

Read IN FULL (bounded chunks ≤150 lines):
- `proposals/228-f-h2-relax-dynamical-connection/proposal-r2.md` L255-349 (success criterion
  L280-286, ranked avenues, NO PAYLOAD reasons, payload anchor L335-343).
- `proposals/228-f-h2-relax-dynamical-connection/review-r2.md` L1-60 (verdict, finding 1
  gauge-law sign, finding 2 full-content requirement, task-6 payload adjudication, the
  corrected snippets).
- `chapters/appH-microscopic-proofs.tex` L4553-4595 (`\label{sec:status-F}` ledger label,
  Missing step, Quadratic Hessian paragraph) and L5075-5114 (Problem-F missing-step
  paragraph, the `ass:emergent-op` / "integration of the auxiliary `A_μ`" statement).
- `chapters/ch17-agenda.tex` L665-715 (A-gating quote L671-676; "What `finished` would
  mean" L697-715; H/I/J optional L688-690).
- `MILESTONE.md` (triggers 1-5, stop conditions).

Targeted reads / greps: `ass:dictionary` use sites in ch17; `sec:status-F`, `ass:emergent-op`,
"integration of the auxiliary" anchors in appH; anchor uniqueness and blank-line context in
appH for the splice; label existence (`eq:Smicro`, `ass:dictionary`, `ass:emergent-op`) and
`\LUV` macro definition (main tex). Presentation-B conventions (`eq:Dmu-Phi` ch03 L214-217,
`eq:Smicro` ch03 L220-228, `eq:V` ch03 L240-245, `eq:Phi-transform` ch03 L279-284) were
verified live in the item-228 review-r2 re-derivation (which quotes them) and re-checked here
by the machine identity E2 (covariance of the left action under the corrected law).

No file was unreadable. No full scan performed (this package changes no definition,
assumption, scope statement or status passage; the payload is a new conditional paragraph).

## Research and reasoning

### Setup (the item-228 class, consumed not re-derived)

Presentation B, `eq:Smicro`: `S=∫d⁴x √(-g⁽⁰⁾) Tr(-g⁽⁰μν (D_μΦ)†D_νΦ - V(Φ†Φ))` with
`D_μΦ=∂_μΦ-iA_μΦ` (LEFT action, ch03 L214-217) and `V=(λ/4)Tr(Φ†Φ-v²I)²` (ch03 L240-245),
Euclidean on the flat scaffold of `ass:aux-metric`. H2 relaxed: the internal connection
`a_μ` (fluctuation of `A_μ`) is dynamical. Background `Φ̄=rI`, `r=v+σ`, `Ā=0`. Write
`Φ=rI+P`, `P=U+iW` (U,W real). Then
`W_μ := D_μΦ = ds_μ·I + d_μP - i r a_μ - i a_μ P`, `ds_μ=∂_μσ` (single slot). Fluctuation
scaling `a→εa`, `P→πP`, `dP→δdP` (`ds`, `r` fixed). This is the item-228 working model; the
truncated-W r1 model appears only as control CTRL-1.

### Section A — the a-elimination residual, three independent ways (verify229_r1.py A0-A4)

`S₂` = degree-2 part of `Tr(W†W)` in `(ε,π,δ)`. Three extractions agree:
- **A2** entry-wise completing-the-square: the a-block is `r²·Σ(X²+Y²)` (A1a: `O_a=r²·1`,
  item-228 C-c); the const part is the bare kinetic `fsq(dU)+fsq(dW)` (A1b); the residual is
  `const - Σ(source)²/(4r²)` with the source extracted as a gradient (valid since `S₂` is
  quadratic in a).
- **A3** complex-source: residual `= const - Tr(J†J)/r²` with `J=i(r·dP+ds·P†)` and
  `Tr(J†J)=fsq(JRe)+fsq(JIm)` the HERMITIAN norm. **A2=A3** exactly (the load-bearing
  cross-check).
- **A1c/A1d** brute-force numeric minimisation at two points (seed 229: `v=3/2,σ=-1/5,ds=2/3`;
  seed 971 off-default: `v=2/5,σ=-3/10,ds=-1/2`) reproducing the symbolic residual.
- **A4** source identity: `Tr(J†a+a†J)=B₁+B₂` with `B₁=2r[⟨dU,Y⟩-⟨dW,X⟩]` (Frobenius
  pairings; `dP†=dU^T-i dW^T`, transposes required) and `B₂=2ds·Im Tr(aP)`.
- Controls A-CTRL1 (bilinear `ΣJ²=Tr(J^T J)`, no conjugation) and A-CTRL2 (holomorphic
  `Tr(JJ)`) both FIRE: the Hermitian norm is the correct one, and the two wrong norms are
  genuinely different.

### Section B — channel decomposition of the residual (verify229_r1.py B1-B4)

`residual = const - Tr(J†J)/r²` splits into three Schur channels (machine-checked exact):
- **B₁² channel** `=-fsq(dP)`: cancels `const=fsq(dP)` exactly — the r1 kinetic cancellation,
  σ-independent, carries no `(∂σ)²` (B2: `J₁†J₁/r²=fsq(dU)+fsq(dW)`, `J₁=ir·dP`).
- **cross channel** `=-(2ds_μ/r)[Tr(U∂_μU)-Tr(W∂_μW)]`: a TRACE pairing (matrix trace
  `Tr(U∂U)=ΣU_ik(∂U)_ki`), NOT the Frobenius pairing. (B1: residual = cross + B₂² exactly.)
  This corrects a transpose slip in an earlier journal route that had the Frobenius form.
- **B₂² channel** `=-(ds²/r²)Tr(P†P)` (B4: `J₂=i·ds·P†`, `J₂†J₂/r²=(ds²/r²)Tr(P†P)`), the
  item-228 H4b endomorphism; B3 reproduces the item-228 H4a completing-the-square identity
  exactly. CTRL-4 fires: the `ds/r` (one power of r) variant is wrong — B₂ carries zero
  powers of r (item-228 G2d), so the `r^{-2}` is structural (two B₂ legs over `O_a=r²`).

### Section C — the cross channel is a total derivative with traceless residue (verify229_r1.py C1-C3)

- **C1** chain rule `d Tr(U²)=2Tr(U∂U)` (coeff of ε in `Tr((U+εdU)²)`).
- **C2** `cross=-(ds_μ/r)·∂_μ[Tr(U²)-Tr(W²)]`: the cross channel is the derivative of a total
  derivative; the only residue in the action is the x-dependence of the coefficient `ds_μ/r`.
- **C3** integrating by parts (using `∂_μr=∂_μσ=ds_μ`, NOT 1, so
  `∂_μ(ds^μ/r)=□σ/r-∂σ²/r²`) leaves the endomorphism
  `E_cross=(□σ/r-∂σ²/r²)·diag(T,-T)`, T the transposition involution on internal indices
  (`(TU)_ik=U_ki`; `T_{(ik),(cd)}=δ_{ck}δ_{di}`; `tr T=n`). Machine-checked `tr T=n` and
  `tr diag(T,-T)=0` at n=2 AND n=3. **`E_cross` is TRACELESS.** CTRL-3 fires: a same-sign
  block `diag(T,+T)` would have trace `2n≠0`, so the tracelessness is structural (the
  relative U/W sign), not vacuous.

### The symmetric-operator argument: why no `b²` term (Part B, resolves review finding 2)

Review finding 2 worried that the cross channel, as a first-order part `b^μ∂_μ` with
`b∝∂σ/r`, feeds `(∂σ)²`-type terms into `a₂` quadratically in `b`, outside the recorded
endomorphism-linear mechanism (appH L4946-4954, derived for an operator WITHOUT a first-order
part). Three facts close this:
1. **The one-loop determinant sees the symmetric operator.** For real φ, the Gaussian integral
   has `φ^T A φ=0` for antisymmetric A, so `W^(1)=(1/2)Tr ln O_S`, `O_S=(O+O^T)/2`. The
   antisymmetric (total-derivative) part of the cross drops.
2. **The symmetric part of a first-order operator is zeroth order.** `(b^μ∂_μ)^T=-∂_μb^μ-b^μ∂_μ`
   (integration by parts), so `(b∂)_S=-(1/2)∂_μb^μ` — an endomorphism, here exactly `E_cross`.
   `b` enters `O_S` only linearly, through `-(1/2)∂_μb^μ`; a `b²` term never appears.
3. **Toy model.** `O=-∂²+2b∂+b'+c` has quadratic form `∫f'²+cf²` (the `2b∂+b'` part is a total
   derivative), symmetric part `-∂²+c`, no `b²`.

Since `tr(E_cross)=0` (C3), the cross channel contributes ZERO to `tr` of the endomorphism at
the order of the recorded mechanism (linear in `tr E`), hence ZERO to the `ΛUV²(∂σ)²`
coefficient. **The full new `ΛUV²(∂σ)²` content is the B₂² endomorphism channel alone.**
(The `□σ` and `∂σ²` pieces of `E_cross` are separately traceless; at the `ln ΛUV`/`a₄` order
`E_cross` could enter through `tr(E_cross²)`, but those are `(∂σ)⁴` and higher, not the
`(∂σ)²` term in scope — noted, not claimed.)

### Section E — the gauge analysis (Part A; verify229_r1.py E1-E5)

- **E1** stabilizer of `rI` trivial: `U(rI)=rI ⇒ rU=rI ⇒ U=I` (`r≠0`), solved symbolically at
  n=2; no residual gauge redundancy in the fluctuation sector.
- **E2** infinitesimal gauge covariance: with `U=1+iεα`, `A'=A+ε(∂α+i[α,A])`,
  `Φ'=Φ+iεαΦ`, the O(ε) part of `D(Φ')-U·D(Φ)` vanishes component-wise — the corrected law of
  review finding 1. CTRL-2 fires: the wrong sign `∂α-i[α,A]` breaks covariance.
- **E3** B₂ gauge-variance (item-228 J1): `a→a+c·1` changes `Tr(aP)` by `c·Tr(P)≠0`. This is
  gauge redundancy, not physics; the gauge-invariant Schur-complement residual is what enters.
- **E4** inhomogeneous Goldstone: at `P=0`, `U(rI)-rI=irα≠0`; the background is not gauge
  invariant, the orbit direction is nonzero, the slice is completely broken (no zero modes).
- **E5** the ghost operator `ir·1` is `ds`-independent (no explicit `∂σ` beyond `r=v+σ`):
  `det(ghost op)` is a `ln(r)` volume term, no `(∂σ)²` (cf. item-228 C-f: the a-determinant
  carries no `(∂σ)²`).

### Sign chain to `δW` (item-228 C-r, consumed not re-derived)

The B₂² residual `-(ds²/r²)Tr(P†P)=φ·[-(ds²/r²)·1]·φ` over the 32 real φ-components is the
endomorphism shift `δE=-(ds²/r²)·1`, `tr δE=-32ds²/r²`. With the recorded mechanism
`W_E^(1)⊃-∫√g⁽⁰⁾[...+(ΛUV²/(32π²))tr((1/6)R[g⁽⁰⁾]-E(Φ̄))+...]` (appH L4946-4954), the outer
minus and `ΛUV²/(32π²)` give
`δW=-∫√g⁽⁰⁾ΛUV²(∂σ)²/(π²r²)`; with `√g⁽⁰⁾=1`, `r=v+σ`: `δW=-ΛUV²(∂σ)²/(π²(v+σ)²)` (C-r).
At `σ=0` this equals the recorded induced term at `N₀=32` (`192/6=32`); the series
`(1+σ/v)^{-2}=1-2σ/v+3σ²/v²-...` shows the σ-running deviation `O(σ/v)` (C-t).

**Part A verdict: `δW` SURVIVES** the gauge-covariant elimination (gauge-invariant residual;
completely-broken slice; volume-term ghosts; corrected gauge law). **Part B verdict: the full
new `ΛUV²(∂σ)²` content is the B₂² endomorphism value; the cross channel contributes zero;
review finding 2 is discharged.**

## Claim classification (rule 6)

| id | claim | class |
|----|-------|-------|
| P-a | a-elimination residual, three extractions agree (A2=A3, A1c, A1d, A4) | established (machine-checked, verify229 A0-A4) |
| P-b | Hermitian norm `Tr(J†J)` is the correct contraction (A-CTRL1/2 fire) | established (machine-checked) |
| P-c | channel decomposition: B₁²=-fsq(dP) cancels const; cross=-(2ds_μ/r)[Tr(U∂U)-Tr(W∂W)] (trace pairing); B₂²=-(ds²/r²)Tr(P†P) | established (machine-checked, B1-B4) |
| P-d | item-228 H4a completing-the-square identity; H4b B₂² residual | established (machine-checked B3/B4; identity consumed from item-228) |
| P-e | cross is a total derivative; IBP endomorphism `E_cross=(□σ/r-∂σ²/r²)diag(T,-T)` is traceless (n=2,3) | established (machine-checked C1-C3) |
| P-f | one-loop determinant sees the symmetric operator; `(b∂)_S=-(1/2)∂b`; no `b²` term | established (structural: Gaussian integral + integration by parts; toy model) |
| P-g | cross-channel `ΛUV²(∂σ)²` content = ZERO; full content = B₂² channel | established (from P-e + P-f; conditional on the item-228 class) |
| P-h | stabilizer of `rI` trivial; orbit direction `irα≠0`; ghost op `ir·1` is a volume term | established (machine-checked E1,E4,E5) |
| P-i | gauge law `A→UAU†-i(dU)U†`, `δα=∂α+i[α,A]`, unique for covariance | established (machine-checked E2; CTRL-2 fires for wrong sign) |
| P-j | B₂ gauge-variant under U(1) shift; residual gauge-invariant | established (E3) for the variance; **structural** (not machine-checked) for the gauge-invariance of `Tr(J†J)` under `J→UJU†` |
| P-k | `δW=-ΛUV²(∂σ)²/(π²(v+σ)²)` survives the gauge-covariant elimination | established (P-a,P-c,P-g,P-h,P-i,P-j) **conditional on the item-228 class** and on the structural gauge-invariance P-j |
| P-l | `δW` equals the recorded induced coefficient at `σ=0`, `N₀=32`; σ-running deviation `O(σ/v)` | established arithmetic (item-228 C-s/C-t, consumed) |
| P-m | `δW` is a candidate ingredient for the Problem-F missing step, NOT a derivation of it; not the constant-coefficient induced EH term of `ass:emergent-op` | **scope statement** (honest limitation) |
| P-n | Problem F remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL; missing step untouched | status (ledger L4555-4559, unchanged) |
| P-o | every positive claim PROGRAMME-CONDITIONAL on Problem A via `ass:dictionary` | input (ch17 L671-676, A-gating) |

Hypothesis class of every positive claim (P-c…P-k): H2 relaxed (dynamical auxiliary `a_μ`
integrated exactly as an algebraic field, `O_a=r²·1`, no principal symbol), pure-trace
background `Φ̄=(v+σ)I`, `Ā=0`, flat scaffold satisfying `ass:aux-metric`, quadratic order in
fluctuations, one loop, the appH L4940-4945 proper-time regulator, the recorded
endomorphism-linear `ΛUV²` mechanism taken as given, pure-trace gauge slice. H1/H3/H4/H5 of
the item-227 table remain open (only H2 relaxed). No given-metric import; AV-4 excluded.

Not independently verified: nothing external is cited. All manuscript anchors (appH
L4553-4595, L5075-5114; ch17 L665-715; ch03 conventions via item-228 review-r2) were read
live this round or verified in the item-228 review's live re-derivation.

## Proposed changes

**One payload, SHIPS, fully certified.** A single new conditional paragraph inserted into
`chapters/appH-microscopic-proofs.tex`, beside the Problem-F missing-step statement. No
existing equation or sentence is removed or replaced; no stale passage elsewhere is altered
(the payload fills the gap the missing-step paragraph itself names — "Not covered here:
integration of the auxiliary `A_μ` in the first result" — so it refines, and contradicts, no
in-scope record). No new `\label`, no `\cite`. σ-running and gauge caveats carried verbatim.

**File.** `chapters/appH-microscopic-proofs.tex` (PRE pinned: sha1
`969868f3808857c3351b1ffa0e6d761311bc0b44`, 1353883 bytes — matches the item-228-verified pin;
the integrator must re-pin against the live tree, which may have moved).

**Splice.** `payload_kit.splice_before(pre, ANCHOR, payload)`, canonical (POST recomputed by
slicing). ANCHOR (occurs exactly once, preceded by a CRLF blank line):

> `\paragraph{Presentation~A in the Poisson limit: the \(\Theta\)-built metric and the connection sector (conditional; not closure).}`

The payload is inserted immediately BEFORE this anchor, i.e. immediately AFTER the
missing-step paragraph, whose closing sentences (quoted, the boundary the payload follows) are:

> `...No value or sign of \(G_{\mathrm{eff}}\)` [line break] `follows. Problems~B, C, D and~F remain open.`

(appH L5097-5098; the sentence `follows. Problems~B, C, D and~F remain open.` is unique.)
POST = PRE + 2492 bytes (the normalised CRLF payload); POST sha1
`5024cff6f3cc94f6e48c5bf1a9044c271da71e06`, 1356375 bytes — the exact bytes the compile
certificate compiled.

**Payload (kept verbatim as spliced; `payload_src_r1.tex`, CRLF-normalised):**

```latex
\paragraph{Gauge-covariant completion of the dynamical auxiliary connection and the full condensate-derivative content (conditional; not closure).}
With the internal connection relaxed to a dynamical field and integrated out exactly as an auxiliary field at the pure-trace background, the one-loop action of \eqref{eq:Smicro} gains the endomorphism-channel term \(\delta W=-\LUV^2(\partial\sigma)^2/[\pi^2(v+\sigma)^2]\), equal to the recorded induced coefficient at \(\sigma=0\). Its gauge-covariant completion is carried out here. The vertex linear in the auxiliary fluctuation and quadratic in the condensate derivative is gauge-variant under the \(U(1)\) shift of the fluctuation, changing by a nonzero trace term; this is gauge redundancy, not a physical deformation. The full quadratic form is gauge-invariant, and its Schur complement on the auxiliary field, the residual \(-\mathrm{Tr}(J^\dagger J)/(v+\sigma)^2\), is gauge-invariant because the trace of a conjugated norm is. The pure-trace slice completely breaks the gauge symmetry: the stabilizer of the background is trivial, the orbit direction in the field is nonzero, and the Faddeev--Popov ghost operator at the background is proportional to the background itself, so its determinant is a volume term with no \((\partial\sigma)^2\). The unique law making the covariant derivative transform covariantly is \(A_\mu\to UA_\mu U^\dagger-\mathrm i(\partial_\mu U)U^\dagger\), infinitesimally \(\delta A_\mu=\partial_\mu\alpha+\mathrm i[\alpha,A_\mu]\). Hence \(\delta W\) survives the gauge-covariant elimination unchanged, and the full new \(\LUV^2(\partial\sigma)^2\) content of this channel is the endomorphism term above: the cross channel between the two auxiliary-field sources is a total derivative whose residual endomorphism is traceless, and the one-loop determinant sees only the symmetric part of the fluctuation operator, so no term quadratic in a first-order coefficient arises. Scope: this is a conditional result within the pure-trace, flat-scaffold, algebraic-auxiliary-field class at one loop, PROGRAMME-CONDITIONAL while \ref{ass:dictionary} is invoked; the coefficient runs with \(\sigma\), matching the recorded constant induced coefficient only at \(\sigma=0\), and is not a derivation of the constant-coefficient induced Einstein--Hilbert term of \ref{ass:emergent-op}. Problem~F remains open and PROGRAMME CONDITIONAL; its missing step, discharging \ref{ass:emergent-op} or replacing it, is untouched.
```

**What is kept.** The missing-step paragraph (appH L5077-5098) is kept byte-for-byte; the
payload is a new paragraph after it. The item-228 C-r coefficient statement is not in the
manuscript (item-228 shipped NO PAYLOAD), so the payload is the first manuscript record of
`δW`; it states the coefficient, its survival, the full-content result, and the caveats.

**Stale passages elsewhere.** None. The payload does not contradict any in-scope record:
`rem:ch8-scaffold-vs-emergent` (ch08) is scoped "with the internal connection held at a
background value", which the payload does not touch; the appH L4946-4954 mechanism is
consumed as given (the payload's cross-channel result shows it applies without a `b²`
correction). The integrator should re-verify the anchor and the PRE pin against the live tree
before splicing.
## Verification scripts

| file | sha1 (first 40) | bytes | what it checks |
|---|---|---|---|
| `verify229_r1.py` | `d25d1a2ab659009e3dbec75568cb74647dde836c` | 21908 | sympy: Sections A-E, 6 controls, SUMMARY, exit code |
| `verify229_r1_output.txt` | `607f9bbe348f84bb5efa9d654d0597214f802d82` | 3374 | byte-identical saved stdout of the above |
| `gen_payload_229_r1.py` | `cd6b1479196b96f30d542cf8149a58b6dc3a84d5` | 2924 | payload generator: pin PRE, guards, splice, write spliced file |
| `gen_payload_229_r1_output.txt` | `37aa384446707af4493579168791b82bed6915b9` | 1158 | saved generator stdout (PRE/INS/POST, guards CLEAN, 22 CTRL-FIRED) |
| `payload_src_r1.tex` | `910377cb91529b8c2da7cd8a64302cdcfab5cd30` | 2487 | the payload source (LF on disk; CRLF-normalised to 2492 by the kit) |
| `appH-spliced.tex` | `5024cff6f3cc94f6e48c5bf1a9044c271da71e06` | 1356375 | POST bytes the compile certificate compiled |
| `cert229_r1_output.txt` | `6c1c9288e0e252f0b034b113b75fced44e81915b` | 707 | saved compile-certificate stdout (CERT PASS) |

### Reproduction pack (exact re-run commands and expected invariant outputs)

All commands run from the repository root `C:\Users\redgi\Projects\namcg-lab@gpu`.

1. **Symbolic verification.**
   `python -I proposals/229-f-h2-b2-gauge-invariant-completion/verify229_r1.py`
   - Expected: exit 0; stdout byte-identical to `verify229_r1_output.txt` (`cmp` clean on
     re-run); final line `SUMMARY  pass=20  fail=0  controls_fired=6`.
   - Invariants: `grep -c '^PASS'`=20, `'^CTRL-FIRED'`=6, `'^FAIL\|^CTRL-FAILED'`=0.
   - Load-bearing identities: `A2 = A3` (entry-wise residual = complex-source residual with
     the Hermitian norm); `B1` residual = cross + B2-squared closed forms; `B4` B2-squared =
     `(ds^2/r^2)Tr(P^dag P)`; `C3` `tr diag(T,-T)=0` at n=2,3; `E2` O(eps) covariance
     residual = 0 component-wise. Parameter coverage: A1c (seed 229, `v=3/2, sigma=-1/5,
     ds=2/3`) and A1d (seed 971, off-default `v=2/5, sigma=-3/10, ds=-1/2`); the symbolic
     checks are exact over the full range (not point-tested). No default-only testing.
2. **Payload guards + splice.**
   `python -I proposals/229-f-h2-b2-gauge-invariant-completion/gen_payload_229_r1.py`
   - Expected: exit 0; `payload guards: CLEAN`; 22 `CTRL-... FIRED` lines (bom, bare-lf,
     bare-cr, control-byte, double-blank, trailing-ws, label, display-balance,
     inline-balance, brace-balance, long-inline, non-ascii, start, closer, closer-count,
     closure-claim, process-language, new-label, escape-tail, inline-split,
     double-backslash-cmd, orphan-name); `BACKSLASH-SURVIVAL ... diff: {}`;
     `PRE ... sha1=969868f3... bytes=1353883`; `POST ... sha1=5024cff6... bytes=1356375
     (PRE 1353883 + payload 2492)`; `GEN-OK`.
   - The PRE pin `969868f3...` must match the live appH file; if the integrator's tree has
     moved, re-pin before splicing.
3. **Compile certificate (out-of-repo).** The kit replaces the repo copy of the appH file
   with the proposal's `appH-spliced.tex`, in a scratch dir OUTSIDE the repository (the kit
   asserts this and removes the scratch trees afterwards). The replacement argument has the
   form `<repo-appH-path>=<proposal-appH-spliced-path>`; the probe string is
   `Gauge-covariant completion of the dynamical auxiliary`.
   - Expected: `CERT PASS`; `sequence: pdflatex; bibtex; pdflatex; pdflatex rc=[0,0,0,0]`;
     `undefined citations: 0, undefined references: 0, multiply defined: 0`;
     `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt` (right-margin discipline: the payload
     adds NO overfull hbox above 2pt); `probe ...: 1` (the payload text appears in the PDF);
     `git diff --check rc=0`; the injected trailing-space control `FIRED`.
   - This was run this round against `appH-spliced.tex` (sha1 `5024cff6...`); see
     `cert229_r1_output.txt`.
4. **Label/cite hygiene.** `python scripts/label_index.py ass:emergent-op` and
   `... ass:dictionary` confirm the two `\ref` targets are defined labels (both exist; the
   kit's label guard already checked them against `chapter_labels()`). No new `\cite`;
   `citecheck.py` is vacuous (no new bib entry).

Tool output is a check, not a proof; the reasoning is in "Research and reasoning" above.

## Decisions Taken

Decisions that change no status/priority/completion label, Chapter 17 scope, critical-path
set or core assumption; all favour the NAMCG infrared / full-GR derivation.

1. **Payload: SHIP, fully certified (not deferred, not NO PAYLOAD).** The dispatch rule is
   "a payload ships ONLY if the gauge completion settles the coefficient." It does (Part A:
   `δW` survives; Part B: the full content is the B₂² channel). Item-228's NO PAYLOAD reason 1
   (gauge completion unresolved, C-u) is discharged by this package; reason 2 (σ-running) is
   not a blocker but a caveat the dispatch requires be carried verbatim, and it is. Rejected
   alternatives: (a) NO PAYLOAD on the σ-running caveat — rejected because the dispatch frames
   that caveat as a required payload annotation, not a shipping bar, and because leaving a
   settled, certified coefficient unrecorded would waste the result; (b) shipping without the
   compile certificate — rejected because the dispatch requires the full pipeline and the
   certificate was run and PASSED (overfull >2pt = 0, undefined refs = 0, probe found).
2. **Cross-channel route: the TRACE pairing is correct; the Frobenius route is wrong.** An
   earlier journal route had the cross as a Frobenius pairing `(2ds_μ/r)[Tr(W^T∂W)-Tr(U^T∂U)]`
   (a transpose slip). The machine arbiter `A2=A3` (entry-wise completing-the-square =
   complex-source Hermitian-norm residual) and the source identity A4 settle it: the cross is
   `-(2ds_μ/r)[Tr(U∂_μU)-Tr(W∂_μW)]`, a matrix-trace pairing. The journal entry recording the
   Frobenius form is explicitly superseded.
3. **Mid-derivation cancellation hypothesis: SUPERSEDED.** A journal entry had hypothesized
   that the cross after IBP would cancel the B₂² channel (giving `δO=-(∂²σ)/r`, no `(∂σ)²`).
   With the correct trace pairing, `Tr(U∂U)=(1/2)∂Tr(U²)` gives `E_cross=(□σ/r-∂σ²/r²)
   diag(T,-T)`, which is TRACELESS; the `(∂σ²/r²)` pieces do NOT cancel, and B₂² survives with
   the item-228 value. The supersession is recorded in the journal; the machine checks C1-C3,
   B1-B4 are the evidence.
4. **The `b²` heat-kernel question: resolved by the symmetric-operator argument, not by the
   toy model alone.** The toy model (`O=-∂²+2b∂+b'+c`) is corroborating; the load-bearing
   facts are (i) the one-loop determinant sees `O_S=(O+O^T)/2` and (ii) `(b∂)_S=-(1/2)∂_μb^μ`
   is zeroth order, here traceless. This is what discharges review finding 2's "not excluded".
5. **Route: within-core, positive-aimed (item-228 avenue 1), derivation-first.** Pursued the
   gauge-invariant completion of the B₂ channel rather than avenue 2 (genuine kinetic term for
   the connection, GATED on Problem A and changing the outcome class) or avenues 3-4 (further
   named classes). Spacetime and the metric stay emergent throughout; AV-4 (given-metric
   literature route) is EXCLUDED outright and not sketched. No RESEARCHER-DECISION flag was
   open in the incoming material (review-r2 findings 1-2 were mechanical corrections, both
   applied: finding 1 via E2/CTRL-2, finding 2 via Part B).

## Milestone assessment

**Candidate: MILESTONE trigger 1** (derives an important remaining step for a critical-path
problem — "specified heat-kernel coefficients (F)"), **deferred to the gatekeeper**, with the
honest limits stated.

Basis. The item-228 review-r2 pre-stated the criterion for this exact package: *"Not
BREAKTHROUGH: a reversed no-go plus a conditional σ-running datum whose #1 gating step is open
is a genuine advance but not 'a decisive resolution' — the datum may still cancel under gauge
completion. If avenue 1 proves survival in a gauge-covariant treatment, that package is the
breakthrough candidate; I state this criterion now so the loop does not flag prematurely."*
Avenue 1 is this package, and it proves survival: `δW` is the gauge-invariant Schur-complement
residue of a gauge-invariant quadratic form, the slice is completely broken (trivial
stabilizer, nonzero orbit, volume-term ghosts), and the full new `ΛUV²(∂σ)²` content is
computed (the B₂² channel; the cross channel is zero). The named missing link item-228 left
open (C-u, the gauge completion) is closed without new unsupported inputs, and the
review-r2 finding-2 full-content requirement is discharged.

Limits that keep this a candidate, not a confirmed milestone (do not inflate):
- `δW` is a **candidate ingredient** for the Problem-F missing step, **not a derivation of
  it** (item-228 review's own distinction). It is σ-running — it matches the recorded constant
  induced coefficient only at `σ=0` — and is **not** the constant-coefficient induced
  Einstein–Hilbert term of `ass:emergent-op`.
- It does **not** specify the full gauge-fixed operator set the missing step names
  (diffeomorphism ghost, local-Lorentz ghost, per-sector proper-time limits, continuation,
  counterterm scheme), and does not discharge `ass:emergent-op`.
- It is **PROGRAMME-CONDITIONAL** on Problem A via `ass:dictionary` (ch17 L671-676); it is not
  DERIVED in the Chapter-17 sense.
- Problem F remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL; no label changes.

Triggers 2-5 do not apply: no new no-go (the opposite — a survival); no already-merged or
accepted claim found wrong (item-228 r1 was rejected, never merged, and its no-go was already
retracted there); no status/priority/completion-label change proposed; no structural change to
the NAMCG core and no scope change making a critical-path dependency optional. The payload is
a new conditional paragraph, not a core change.

## Status-label recommendation

**NONE.** The current critical-path set, re-derived from ch17 "What `finished` would mean"
(L697-715) and L688-690, is A, B, C, D1, E, F, G-derived, N (H, I, J optional). Problem F is
OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL (ledger L4555-4559) and stays so. This package
produces no evidence warranting any label change: `δW` is a candidate ingredient, not a
derivation of the missing step, and does not discharge `ass:emergent-op`. No status, priority
or completion-classification edit is made in the payload or anywhere else. The payload's
closing sentence restates the existing status ("Problem~F remains open and PROGRAMME
CONDITIONAL"), it does not change it.

## Author decision needed

**None.** The payload decision (ship, certified), the cross-channel route (trace pairing), the
supersession of the cancellation hypothesis, and the `b²` resolution are all within-core
research decisions recorded under "Decisions Taken"; none changes a label, the Chapter 17
scope, the critical-path set, or a core assumption. No structural change is proposed. Spacetime
and the metric stay emergent; no given-metric route is taken.

## Remaining open step

To close the ORIGINAL target of Problem F (its missing step, appH L4565-4571 and
L5089-5095), what is still needed beyond this package:
1. **Discharge `ass:emergent-op` or replace it** with a derived ingredient that ties derivative
   indices to tangent indices on the emergent background — the step the missing-step paragraph
   names explicitly. This package's `δW` is a candidate ingredient for the `ΛUV²(∂σ)²`
   structure but does not itself tie those indices.
2. **Resolve the σ-running**: derive the constant-coefficient induced Einstein–Hilbert term
   (the `1/v²` structure at general σ, not only at `σ=0`), or establish whether the
   `(v+σ)^{-2}` running is the correct full coefficient. Until then `δW` is not the target
   coefficient.
3. **Complete the gauge-fixed operator set** the missing step names: diffeomorphism-ghost and
   local-Lorentz-ghost operators and weights, per-sector proper-time limits, massive threshold
   functions if masses are resummed, the continuation, and the finite-counterterm scheme; then
   evaluate the weighted `a₁` and curvature-linear `a₂` in that scheme.
4. **Problem A** (gate): a DERIVED label for B or F requires `ass:dictionary` to be discharged
   or the chains re-derived without it (ch17 L671-676, L704-707).

Avenues still open after this package, ranked derivation-first (author directive 2026-11-20):
(1) **[positive-aimed, within-core]** extend the gauge-completed B₂ computation toward the
constant-coefficient induced term (resolve the σ-running) and toward the full gauge-fixed
operator set — the direct continuation, success criterion: a coefficient equal to the recorded
constant induced value at general σ, or a derivation of the running. (2) **[GATED on Problem A]**
a genuine kinetic term for the internal connection (changes the outcome class: `O_a` gains a
principal symbol, a genuine Seeley–DeWitt expansion); the only route that changes the outcome
class, but gated. (3) **[open, recorded, not proposed]** relaxing H3 (non-trace condensate) —
its near-term outcome is a further named class. (4) **[open, recorded, not proposed]** H4
(non-flat scaffold) / H5 (higher loops) — whether they modify the B₂-channel coefficient is
open. (5) AV-4 EXCLUDED (non-emergence hazard). Avenues (3)-(4) are listed at the bottom per
the derivation-first rule: their only plausible near-term outcome is a further named class, so
they are not proposed as the next package while (1) is open and positive-aimed.

## Special instructions for the gatekeeper

Scope limits and what must NOT be asserted:
- **Do not read `δW` survival as closure of Problem F.** The payload says "Problem~F remains
  open and PROGRAMME CONDITIONAL"; the missing step (discharging `ass:emergent-op`) is
  untouched. No closure language is in the payload and none may be added.
- **`δW` is σ-running.** It equals the recorded constant induced coefficient only at `σ=0`
  (`N₀=32`); it is NOT a derivation of the constant-coefficient induced Einstein–Hilbert term
  of `ass:emergent-op`. The payload carries this verbatim; re-check that no integration drops
  it.
- **The full-content claim (Part B) is within the item-228 class.** The cross channel is zero
  because `tr(E_cross)=0` and the determinant sees the symmetric operator; this relies on the
  recorded endomorphism-linear mechanism (appH L4946-4954) being applicable without a `b²`
  correction. Re-derive the symmetric-part identity `(b∂)_S=-(1/2)∂_μb^μ` and the tracelessness
  of `E_cross` (C3) independently; check the `ln ΛUV`/`a₄` order is NOT claimed (the payload
  and this proposal claim only the `ΛUV²` order).
- **The structural gauge-invariance P-j** (`Tr(J†J)` invariant under `J→UJU†`) is NOT
  machine-checked; only the channel content (B1-B4), the tracelessness (C3) and the gauge
  structure (E1-E5) are. Re-derive P-j or mark it conditional.
- **Re-run the reproduction pack** (commands above). Expected: `SUMMARY pass=20 fail=0
  controls_fired=6`, exit 0, byte-identical stdout; generator `GEN-OK` with PRE pin
  `969868f3...` (re-pin if the live appH moved) and 22 CTRL-FIRED; compile certificate `CERT
  PASS` with overfull >2pt = 0 and probe = 1.
- **Verify the PRE pin and the anchor against the live tree before splicing.** The payload was
  certified against appH sha1 `969868f3...` (the item-228-verified pin); if another chain has
  since integrated into appH, the anchor and pin must be re-verified and the certificate
  re-run.
- **A-gating:** every positive claim is PROGRAMME-CONDITIONAL on Problem A (ch17 L671-676,
  quoted verbatim in "Target and status"). No DERIVED claim is made anywhere.
- The payload adds no new `\label` and no `\cite`; the only `\ref`/`\eqref` targets are
  `eq:Smicro`, `ass:dictionary`, `ass:emergent-op` (all verified to exist). The compile
  certificate reports undefined references = 0 and multiply-defined = 0.

## Artifacts (round r1, frozen)

All under `proposals/229-f-h2-b2-gauge-invariant-completion/`. sha1 (first 40 hex) and byte
size; the JOURNAL r1 head is frozen once this proposal is final.

| file | sha1 | bytes |
|---|---|---|
| `proposal-r1.md` | (this file; pinned in JOURNAL after write) | — |
| `verify229_r1.py` | `d25d1a2ab659009e3dbec75568cb74647dde836c` | 21908 |
| `verify229_r1_output.txt` | `607f9bbe348f84bb5efa9d654d0597214f802d82` | 3374 |
| `gen_payload_229_r1.py` | `cd6b1479196b96f30d542cf8149a58b6dc3a84d5` | 2924 |
| `gen_payload_229_r1_output.txt` | `37aa384446707af4493579168791b82bed6915b9` | 1158 |
| `payload_src_r1.tex` | `910377cb91529b8c2da7cd8a64302cdcfab5cd30` | 2487 |
| `appH-spliced.tex` | `5024cff6f3cc94f6e48c5bf1a9044c271da71e06` | 1356375 |
| `cert229_r1_output.txt` | `6c1c9288e0e252f0b034b113b75fced44e81915b` | 707 |
| `JOURNAL.md` | (frozen head pinned after final append) | — |

No file outside this `proposals/` folder was created, modified, deleted, staged or committed.
No git write command was run. The compile certificate's scratch dir was outside the repository
and was removed by the kit.