# Proposal 277-b-dirac-curved-boundary, round 2

## Result

Round 2 applies the two required wording corrections of review-r1 (findings 1 and 2) verbatim, records notes 3–5, and re-certifies. No mathematical result of round 1 changes, because δ (the tube width) is free and only the admissible range of κδ moves.

At the constant block, for every smooth closed ∂D ⊂ Π (the item-273 balls included):
- **(R1) Exact.** The Fermi-tube identity K = K_N + K_Σ + W holds, with the normal block exactly K_N and the T-parity selection rule.
- **(R2) Proved, given standard functional analysis.** The covariant less-singular Dirac extension exists. It is skew-adjoint, does not depend on the cut-off or on δ, and propagates at unit speed.
  - **Corrected (finding 1).** The relative bound is ‖χWw‖ ≤ √2 κδ/(1−κδ) ‖K_prod w‖ + C‖w‖. It is less than one for κδ < √2 − 1.
  - The √2 comes from the pointwise Clifford estimate |γ^α X_α| ≤ √2 |X|, which is sharp (f8b_r2.py G1, G2).
  - For umbilic Σ, round spheres and so the item-273 balls included, the sharper constant κδ/(1−κδ) with κδ < ½ holds. This is recorded here only, not in the payload (G5; see §3 below).
- **(R3) Derived within the class, with only sketched trace-norm estimates (finding 2).**

  T_n = (n²−1)/(6n) · A_G(∂D)/(4πs) + O(1),

  with no s^{-1/2} term and no s^{-1} ln s term.
- **(R4) Derived within the class, with only sketched trace-norm estimates.**

  dT_n/dε = (n²−1)/(6n) · δA_G(∂D)/(4πs) + O(1)

  for base-smooth data, and O(s^{-1/2}) for the doubled data with L = 1 − 2N̂N̂ᵀ. This holds at first order about the constant block.

**Effect on item 273 (finding 4 qualifier, kept everywhere).** At first order about the constant block, this supplies the n_D > 0 premise of the Adler–Zee paragraph (appH L3820–3821) for the balls, with the extension constructed and without the local expansion.
- It does **not** supply that premise on the nonconstant backgrounds at finite amplitude that item 273 ultimately uses.
- The ledger and frontier must not record "item-273 premise supplied" without the qualifier "at first order about the constant block".

Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

Unchanged from round 1 and confirmed in review-r1.
- **Problem.** B. Ledger label (appH, sec:status-B), verbatim: `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.`
  - ch17 (Problem B): "CRITICAL PATH; OPEN."
  - The ch17 completion criterion lists A, B, C, D1, E, F, G-derived and N, consistent with CLAUDE.md. I found no discrepancy.
- **Original target (Missing step, appH L2225–2234).** Derive δS_D = 0 from the microscopic dynamics, with the area term and its relation to the emergent metric. This package addresses only a premise of the item-273 chain (L3820–3821), at first order about the constant block.
- **Edge.** `B.dirac-ext.constant-block-curved-closed-boundary-tube-straightening`, from review-275 avenue 1.
- **Dependencies.**
  - item 257 (bounded-region replica);
  - item 274 (Dirac content);
  - item 275 (extension and edge estimate);
  - items 259–261 (the scalar constant-block analogue).
  - Upstream gating (ch17): B is DERIVED only after A. That gating applies to stationarity and matrix-state selection, not to this sub-lemma.
- **Classification.** PROGRAMME-CONDITIONAL (ass:dictionary, ass:emergent-op, ass:lorentzian).
  - R1 is exact.
  - R2 is proved, given standard functional analysis.
  - R3 and R4 are derived within the class, with only sketched trace-norm estimates (tier as set in review-r1, finding 2).

## Source reading

Digest + targeted reads; not a full scan. The payload is one conditional appH paragraph, so protocol 3(c) does not apply (review-r1 concurs).
- **Live PRE, re-hashed this round.** appH sha1 `0c4fe5b56f89299d0db2ec70bf1366f1cf1bf086`, 1,558,052 B. This matches the orchestrator pin and review-r1.
  - For the record: `git hash-object` gives the blob id `7a6ddf7bbec2a829c64856695b22b6c9228eb285`. The pin is the sha1 of the raw file bytes, as `payload_kit.read` checks.
- **Anchor.** `\paragraph{The interface-deformed cone operator (model classification; not closure).}` occurs once, at PRE L4063.
  - It is preceded by the item-275 paragraph, which ends `CONDITIONAL.\r\n\r\n`.
  - The generator re-asserts this.
- **Re-read this round:**
  - review-r1.md in full;
  - proposal-r1.md;
  - payload_src_r1.tex;
  - make_payload_r1.py and its output;
  - fermi_dirac.py (F8/F8b and the gamma conventions);
  - payload_kit.py (`compile_cert` probes).
- **Not re-read.** The appH and ch17 passages cited in round 1 were not re-read beyond the anchor context the generator pins. The PRE hash is unchanged, so their content is byte-identical to what round 1 and review-r1 read.
- **Unreadable files:** none.

## Research and reasoning

Sections 0–2 and 4–8 of proposal-r1.md (setting, Lemma 1 Fermi tube, Lemma 2 product operator, Proposition 1 gluing, localisation lemmas, Theorems A and B, comparison) carry over unchanged. Review-r1 re-derived them and found no error. Only §3 and the tier wording change.

### 3 (corrected). Lemma 3: tube operator and Kato–Rellich

Write W = γ^α M_α^β ∇_β + W_0, with M = u²𝔨(1−u²𝔨)^{-1} symmetric and W_0 = −½γ^α[(1−u²𝔨)^{-1}]_α^β ∂_β ln J of order zero.

- **Coefficient bound.** The eigenvalues of M are u²k_i/(1−u²k_i), with |k_i| ≤ κ and |u²| < δ. The function x ↦ x/(1−x) is increasing on x < 1, and on [−κδ, κδ] its absolute value is at most κδ/(1−κδ), since κδ/(1+κδ) < κδ/(1−κδ). So |M| ≤ κδ/(1−κδ) (f8b_r2.py G3).
- **Pointwise Clifford step.** For spinor-valued X = (X_3, X_4), the map X ↦ γ³X_3 + γ⁴X_4 is the 4×8 matrix Γ = [γ³ γ⁴]. Since ΓΓ† = γ³γ³† + γ⁴γ⁴† = 2·1, its operator norm is √2, so |γ^α X_α| ≤ √2 |X| (G1).
  - The bound is attained: for X_4 = γ⁴γ³X_3 one gets γ⁴X_4 = γ³X_3, and |2γ³X_3|² = 2(|X_3|² + |X_4|²) (G2).
  - The √2 therefore cannot be removed by a better pointwise step. Tooth T1 shows that the round-1 constant without √2 fails on this vector.
- **Chain.** With X_α = M_α^β ∇_β w, |X| ≤ |M||∇w|. Lichnerowicz on Σ gives ‖∇w‖ ≤ ‖K_Σ w‖ + c_Σ‖w‖. Lemma 2 gives ‖K_Σ w‖ ≤ ‖K_prod w‖, and W_0 is bounded. Hence

  ‖χWw‖ ≤ √2 κδ/(1−κδ) ‖K_prod w‖ + C‖w‖.

- **Threshold.** √2 x/(1−x) < 1 on [0,1) iff x < 1/(1+√2) = √2 − 1 ≈ 0.4142 (G4). Tooth T2: the round-1 threshold κδ < ½ is insufficient for the √2 constant, since κδ = 0.45 gives 1.157 > 1.
- **Umbilic Σ (sharper; proposal only).** Here 𝔨 = κ_0·1, so M = (f−1)·1 with f = 1/(1−u²κ_0) a function of u alone. F8 of fermi_dirac.py gives exactly W = (f−1) × (tangential part at u = 0), and that tangential part is K_Σ, spin connection included.
  - Since f depends only on u and K_Σ acts only on y, ‖χ(f−1)K_Σ w‖ ≤ sup|f−1| ‖K_Σ w‖ ≤ κδ/(1−κδ) ‖K_prod w‖. This is less than one for κδ < ½ (G5).
  - This covers the round spheres, hence the item-273 balls. It does not pass through ∇w, so the √2 of the general chain does not enter.
  - For general Σ the sharper constant holds only up to +η, through a symbol/Gårding argument (review-r1). That is not needed here and not claimed.
- **Existence unaffected.** δ is only required to be less than the normal injectivity radius, and it may be taken as small as needed. The proof of R2 therefore holds with κδ < √2 − 1, and the gluing lemma and the independence of δ are unchanged.

### Tier wording (finding 2)

The manuscript contains no outline of the trace-norm estimates beyond the one clause. The uniform insertion bounds (Lemma U) for the less-singular extension along the curved family are not off-the-shelf. The payload therefore uses the review's wording, "the trace-norm estimates, from finite propagation speed and the local trace ideals of the resolvent, are only sketched here.", and the closer "are sketched, not written out."
- The classification table and this proposal use "sketched" throughout.
- The round-1 description of Lemma L/U as "standard" is withdrawn as a description of the manuscript text.

### Literature

None cited; no bib change (unchanged from round 1).

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | Fermi-tube identity: normal block exactly K_N; W formula; W skew, no ∂_u, vanishing at u = 0; coefficient matrices commute with γ¹γ² | established (exact) |
| C2 | Product operator: skew-adjoint, norm identity, product heat operator, locality | established |
| C3 | Pointwise \|γ^αX_α\| ≤ √2\|X\| (sharp); relative bound √2κδ/(1−κδ); Kato–Rellich for κδ < √2−1 | established (f8b_r2 G1–G4) |
| C3u | Umbilic Σ (incl. balls): relative bound κδ/(1−κδ), κδ < ½ | established (F8 + G5); proposal only |
| C4 | Global covariant less-singular extension: skew-adjoint, independent of χ and δ, unit speed, frozen domain at each y | established |
| C5 | Lemma L / Lemma U trace-norm and insertion bounds | sketched, not written out (unresolved as a written proof) |
| C6 | T_n = (n²−1)/(6n)·A_G/(4πs) + O(1), no s^{-1/2} term (the parity part is exact) | conditional on C5 |
| C7 | Extension at small amplitude; dT_n/dε formula; O(1) for base-smooth data, O(s^{-1/2}) for L = 1−2N̂N̂ᵀ | conditional on C5 |
| C8 | Supplies the item-273 n_D > 0 premise on the balls **at first order about the constant block** (transition matrix / L = 1−2N̂N̂ᵀ), without H_loc | conditional (C6, C7; PROGRAMME-CONDITIONAL) |
| C9 | Nonconstant backgrounds at finite amplitude; matrix-state selection; P / L_0 with a jump; s⁰; second order; edge modes; Moyal; ass:EE | unresolved |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex` only. Pure insertion. Nothing is replaced and no existing sentence changes.

**Anchor.** Insert immediately before `\paragraph{The interface-deformed cone operator (model classification; not closure).}`. It occurs once (PRE L4063, POST L4169), and the item-275 paragraph precedes it.

**Changes relative to round 1.** These are the three review-r1 snippets. `make_payload_r2.py` extracts each from review-r1.md and asserts it byte-equal in the r2 source, with drift controls.
1. In *The extension*:
   - `, so for a cut-off` becomes `, and` + newline + `\(\lvert\gamma^\alpha X_\alpha\rvert\le\sqrt2\,\lvert X\rvert\) pointwise, so for a cut-off`;
   - the display constant becomes `\frac{\sqrt2\,\kappa\delta}{1-\kappa\delta}`;
   - the threshold becomes `\(\kappa\delta<\sqrt2-1\)`.
2. In *Coefficient of s^{-1}*, `... are the standard ones from the local trace ideals of the resolvent and are outlined, not written out, here.` becomes `..., from finite propagation speed and the local trace ideals of the resolvent, are only` + newline + `sketched here.`
3. In the closer, `are outlined, not written out.` becomes `are sketched, not written out.`

No reflow was needed: the snippets keep the source line breaks. In the review's snippet, X in the pointwise clause is a generic tangential spinor-valued covector; it is kept verbatim.

**Stale-text check (finding 5).** The item-275 closer ("not established here"), item 273 L3821 and item 274 L3961–3962 each remain true of their own paragraphs, so none is edited. Item 259's scalar O(|ln s|) does not conflict with the Dirac O(1), which rests on the sketched bounds.

**Labels and citations.** Referenced: ass:dictionary, ass:emergent-op, ass:lorentzian, ass:EE, all existing (unchanged from round 1; the cert reports 0 undefined). No new label and no `\cite`.

**Payload (LF source `payload_src_r2.tex`; the integrator uses the CRLF `payload_r2_crlf.tex`, which is this text in CRLF plus one trailing CRLF):**

```latex
\paragraph{The Dirac relative heat trace for a curved closed boundary at the constant block, and its first variation (derivation within the class; not closure).}
The preceding paragraph does not treat a surface \(\partial D\) curved at the constant block, such as the boundaries of
the balls of the paragraph on the Adler--Zee split. At the constant block a linear map carries \(G\) to the Euclidean
metric and \(\Pi\) to a hyperplane, and the Dirac fields of the paragraph on the local expansion with the Dirac sectors
act as \(K=\gamma^a\partial_a\) on the copies with holonomy \(e^{2\pi\mathrm ia_k}\) about \(\Sigma=\partial D\), a
smooth closed surface in \(\Pi\). Let \(e_\perp\) be the unit normal of \(\Pi\), \(\nu\) that of \(\Sigma\) in \(\Pi\),
\(\mathfrak h\) the induced metric and \(\mathfrak k\) the shape operator of \(\Sigma\), with
\(\lvert\mathfrak k\rvert\le\kappa\), and let \(\delta\) be less than the normal injectivity radius of \(\Sigma\).

\emph{Fermi tube.} The map \((y,u)\mapsto y+u^1e_\perp+u^2\nu(y)\) is a chart of the tube \(\lvert u\rvert<\delta\), with
the metric \(\mathrm du^2+\mathfrak h(\mathcal L\,\cdot\,,\mathcal L\,\cdot\,)\), \(\mathcal L=1-u^2\mathfrak k\), the form of the
paragraph on the relative heat trace at the constant block, and the frame \((e_\perp,\nu,e_3,e_4)\), with \(e_3,e_4\)
orthonormal along \(\Sigma\), is constant along each normal plane. Rotating the spinors to this frame and including the
square root of \(J=\det(1-u^2\mathfrak k)\) is a unitary map onto spinors on \(\{\lvert u\rvert<\delta\}\times\Sigma\) with
the measure \(\mathrm d^2u\,\mathrm dA_{\mathfrak h}\), under which
\[
  K=K_N+K_\Sigma+W,\qquad
  W=\gamma^\alpha\bigl[u^2\mathfrak k(1-u^2\mathfrak k)^{-1}\bigr]_\alpha{}^\beta\nabla_\beta
  -\tfrac12\gamma^\alpha\bigl[(1-u^2\mathfrak k)^{-1}\bigr]_\alpha{}^\beta\partial_\beta\ln J ,
\]
with \(K_N=\gamma^1\partial_{u^1}+\gamma^2\partial_{u^2}\), \(\alpha,\beta\in\{3,4\}\), \(\nabla\) the spin connection of
\((\Sigma,\mathfrak h)\) and \(K_\Sigma=\gamma^\alpha\nabla_\alpha\). The coefficients of the normal derivatives are
exactly \(\gamma^1\) and \(\gamma^2\): the term of the spin connection in the mean curvature cancels against the
half-density, so there is no shear of the normal plane to straighten. \(W\) is skew-symmetric, has no normal
derivative, and its coefficients vanish at \(u=0\). Every coefficient matrix of \(K_\Sigma\) and \(W\) commutes with
\(\gamma^1\gamma^2\), which anticommutes with \(\gamma^1\) and \(\gamma^2\), so under \(u\mapsto-u\), lifted by
\(\gamma^1\gamma^2\), \(K_N+K_\Sigma\) is invariant and the part of \(W\) odd in \(u^2\) is odd. These statements were
checked in exact arithmetic on surfaces of revolution with an arbitrary profile.

\emph{The extension.} On \(\mathbb R^2\times\Sigma\), with the holonomy about \(u=0\), \(K_N\) anticommutes with
\(K_\Sigma\), and \(K_{\mathrm{prod}}=K_N+K_\Sigma\), with the less singular extension of \(K_N\) on each eigenspace of
\(K_\Sigma^2\), is skew-adjoint, with \(\lVert K_{\mathrm{prod}}w\rVert^2=\lVert K_Nw\rVert^2+\lVert K_\Sigma w\rVert^2\);
its heat operator is the product of those of the normal plane and of \(\Sigma\), and its domain is kept by
multiplication by functions smooth on \(\mathbb R^2\times\Sigma\). By the Lichnerowicz formula on \(\Sigma\),
\(\lVert\nabla w\rVert\le\lVert K_\Sigma w\rVert+c_\Sigma\lVert w\rVert\), and
\(\lvert\gamma^\alpha X_\alpha\rvert\le\sqrt2\,\lvert X\rvert\) pointwise, so for a cut-off \(\chi(\lvert u\rvert)\)
supported in the tube
\[
  \lVert\chi Ww\rVert\le\frac{\sqrt2\,\kappa\delta}{1-\kappa\delta}\,\lVert K_{\mathrm{prod}}w\rVert+C\lVert w\rVert .
\]
For \(\kappa\delta<\sqrt2-1\) the relative bound is less than one, and by the Kato--Rellich theorem
\(K_{\mathrm{prod}}+\chi W\) is skew-adjoint on the domain of \(K_{\mathrm{prod}}\), with an equivalent graph norm.
Define the extension of \(K\) by this domain near \(\Sigma\), through the unitary map, and by \(H^1\) away from
\(\Sigma\). Since both local domains are kept by multiplication by smooth functions, with the Clifford multiplication
by the gradient as commutator, the operator so defined is skew-adjoint, does not depend on the cut-off or on
\(\delta\), and propagates with unit speed by the energy estimate. At each point of \(\Sigma\) its domain is the less
singular extension of the frozen model there: the normal coordinates are orthonormal for \(G\), so the maps of the
normal plane that are not conformal, which move that domain, do not occur. The covariant less singular extension
therefore exists at the constant block for every smooth closed \(\partial D\), without the straightening of the
preceding paragraph.

\emph{Coefficient of \(s^{-1}\).} Finite propagation speed localises \(e^{-s\mathcal O_f}\) on the tube, up to terms of
order \(e^{-\delta^2/Cs}\) in trace norm, and identifies the copies with and without holonomy away from \(\Sigma\) up to a
phase; the trace-norm estimates, from finite propagation speed and the local trace ideals of the resolvent, are only
sketched here. On the product operator the relative trace of the normal plane is \(a_k^2\) per two-component
block, as in the preceding paragraph, and on the tangential spinors
\(\operatorname{Tr}e^{sK_\Sigma^2}=2A_G(\partial D)/(4\pi s)+O(1)\), so
\[
  T_n^{\mathrm{prod}}=\sum_ka_k^2\operatorname{Tr}e^{sK_\Sigma^2}=\frac{n^2-1}{6n}\,\frac{A_G(\partial D)}{4\pi s}+O(1).
\]
Along \(K_{\mathrm{prod}}+\tau\chi W\) the Duhamel formula gives the derivative
\(2s\operatorname{Tr}_{\mathrm{rel}}(\chi WK_\tau e^{sK_\tau^2})\). At \(\tau=0\) the odd part of \(W\) does not contribute, since \(u\mapsto-u\) keeps the gluing
and the extension, the singular functions being eigenvectors of the rotations of the normal plane; the even part
has coefficients of order \(\kappa^2\lvert u\rvert^2\) on the tangential derivatives and of order
\(\kappa\lvert\nabla\mathfrak k\rvert\lvert u\rvert^2\) on the terms of order zero, and the remainder is of second order in
\(W\). In units with \(s=1\) the curvature is \(\kappa\sqrt s\) and the area is \(A_G/s\), and these terms are of order
\(\kappa^2A_G\) or smaller, so
\[
  \operatorname{Tr}e^{-s\mathcal O_f}\big|_n-n\operatorname{Tr}e^{-s\mathcal O_f}\big|_1
  =\frac{n^2-1}{6n}\,\frac{A_G(\partial D)}{4\pi s}+O(1),
\]
the value that the paragraph on the local expansion with the Dirac sectors obtains under that expansion, here at the
constant block for every smooth closed \(\partial D\), with the extension constructed, without a term in \(s^{-1/2}\) or
in \(s^{-1}\ln s\).

\emph{First variation.} Perturb the frame, the weight and the connection at first order as in the preceding paragraph,
with data smooth near \(\bar D\), build its straightening \(U_\varepsilon\) in the coordinates above, cut off on the
tube, and take the covariant extension as \(U_\varepsilon^{-1}\) applied to the domain above. The edge
estimate of the preceding paragraph holds for \(K_{\mathrm{prod}}\) on each eigenspace of \(K_\Sigma^2\), hence for the
extension above by the equivalence of graph norms, so the perturbation is bounded relative to the operator above, the
Kato--Rellich theorem gives the extension at small amplitude, and the Duhamel formula gives
\(\mathrm dT_n/\mathrm d\varepsilon\) as \(2s\operatorname{Tr}_{\mathrm{rel}}(\hat VKe^{-s\mathcal O_f})\). On the product
operator each pairing is the product of a normal factor, that of the frozen model, and of a value on the diagonal of
\(e^{sK_\Sigma^2}\), of \(K_\Sigma e^{sK_\Sigma^2}\) or of their derivatives, whose expansions in integer powers of \(s\)
begin with the values for the plane; the pairings are therefore those of the preceding paragraph, with the data at
the point of \(\Sigma\), up to a relative order \(s\). The odd part of \(W\) does not pair with the terms of \(\hat V\)
with two derivatives, which are even, and the other terms with \(W\) carry \(\kappa^2\), \(\lvert\nabla\mathfrak k\rvert\)
or a datum of dimension one of \(\hat V\). Hence, for data smooth on the base,
\[
  \frac{\mathrm dT_n}{\mathrm d\varepsilon}=\frac{n^2-1}{6n}\,\frac{\delta A_G(\partial D)}{4\pi s}+O(1),
\]
and, for the doubled data with \(L=1-2\hat N\hat N^{\mathrm T}\), the same with remainder \(O(s^{-1/2})\). For the balls
of the paragraph on the Adler--Zee split, at first order about the constant block, this is the value that paragraph
takes for \(n_D>0\), here with the extension constructed and without the local expansion.

These statements are for the constant block and first order about it, a smooth closed \(\partial D\subset\Pi\), the
Dirac fields without Yukawa couplings, the antiperiodic gluing at integer \(n\) with its twists, the less singular
extension, the pairing \(L=1-2\hat N\hat N^{\mathrm T}\) or the transition matrix, and constant proper-time limits; the
trace-norm estimates of the localisation and of the remainders of the Duhamel expansion are sketched, not written out.
They do not treat second order, the terms of order \(s^0\), the term in \(s^{-1/2}\) of the doubled data, the reflection
\(P\) or \(L_0\) with a jump, fermion edge modes or Moyal corrections, and do not show that the matrix state selects
this replica, this pairing or this extension. They use Assumptions~\ref{ass:dictionary}, \ref{ass:emergent-op}
and~\ref{ass:lorentzian} as the preceding paragraph does, give no value or sign of \(G_{\mathrm{eff}}\), and do not
derive Assumption~\ref{ass:EE}.
Problem~B remains open and PROGRAMME CONDITIONAL.
```

## Verification scripts

| File | Checks |
|---|---|
| `f8b_r2.py` → `f8b_r2_out.txt` (new) | G0 Clifford relations with hermitian gammas (same matrices as fermi_dirac.py); G1 ΓΓ† = 2·1, so the pointwise √2; G2 √2 attained; G3 \|M\| ≤ κδ/(1−κδ); G4 √2x/(1−x) < 1 ⇔ x < √2−1; G5 umbilic sharper constant, κδ < ½; G6 400 random non-umbilic 𝔨 and spinors (mpmath, 40 digits), ratio ≤ √2. Teeth: T1 the ∇-chain without √2 is exceeded on the G2 vector; T2 κδ = 0.45 gives 1.157 > 1; T3 a non-unitary γ⁴ breaks G1. ALL PASS |
| `make_payload_r2.py` → `make_payload_r2_out.txt` (new) | pins PRE and the r1 source (sha1 347b4a30…, 9,436 B); extracts the 3 fenced + 3 inline snippets from review-r1.md and asserts them byte-equal in the r2 source, with the r1 olds absent (CTRL-FIRED snippet-drift ×3); the full payload_kit guard set with 23 positive controls; html-entity guard (literal `<`, CTRL-FIRED); r1-only wording absent (`outlined`, `\(\kappa\delta<\tfrac12\)`, the old `\frac`, "are the standard ones…"), CTRL-FIRED ×4; backslash survival (269 commands; CTRL-FIRED \rVert→CR, \frac→FF, \sqrt→lost backslash, \rho→CR synthetic); quote-check of 10 quotes against the saved outputs, F8b backing now from f8b_r2 G1/G3/G4 (CTRL-FIRED: restoring the r1 threshold loses its backing); splice and independent POST by slicing |
| `cert_r2_out.txt` (new) | out-of-repo compile certificate with 4 PDF-text probes |
| `fermi_dirac.py`, `product_parity.py` (r1, unchanged, not re-run) | as in round 1; review-r1 re-ran both: byte-identical, ALL PASS |

**F8b note.** The round-1 line `PASS F8b sup_{|u|<delta}|f - 1| = kappa delta/(1 - kappa delta) < 1 iff kappa delta < 1/2` of fermi_dirac.py stays correct as written. It is the round-sphere function sup|f−1|, which is the umbilic constant (G5). The r1 script is pinned and not edited; the general-Σ backing is the new f8b_r2.py.

### Reproduction pack

Run from the repository root:

```
python proposals/277-b-dirac-curved-boundary/f8b_r2.py
python proposals/277-b-dirac-curved-boundary/make_payload_r2.py
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/277-b-dirac-curved-boundary/appH-spliced-r2.tex --probe "are only sketched here" --probe "pointwise, so for a cut-off" --probe "are sketched, not written out" --probe "the relative bound is less than one, and by the Kato"
```

**Expected invariants for f8b_r2.py:**
- the G4 interval `Interval.Ropen(0, -1 + sqrt(2))`;
- the G5 interval `Interval.Ropen(0, 1/2)`;
- G6 max ratio `0.894828764163` (seed 277) ≤ √2;
- T2 `1.1570838`;
- `ALL PASS`.

**Kit lines, verbatim from `make_payload_r2_out.txt`:**
```
review snippets extracted: 3 fenced + 3 inline; sha1 3c839e4196ce d3ea918b8043 e240c3e12731 89569e2902aa e10a2521469a
snippets byte-equal in r2 source: 3 new present once, r1 olds absent; CTRL-FIRED snippet-drift x3
SRC r2 b2280088b5a18e6fedc948d60122c0d13b524fb7 9515
payload guards: CLEAN
CTRL-FIRED bom / bare-lf / bare-cr / control-byte / double-blank / trailing-ws / label:no-such-label-kit / display-balance / inline-balance / brace-balance / long-inline / non-ascii / start / closer / closer-count / closure-claim / process-language / cite:NoSuchKeyKit1999 / new-label / escape-tail / inline-split / double-backslash-cmd / orphan-name   (23 lines in the file)
own guard html-entity: CLEAN (literal '<' present); CTRL-FIRED html-entity
own guard r1-only wording absent: CLEAN; CTRL-FIRED r1-wording x4
backslash survival: OK 269 commands; CTRL-FIRED (\rVert -> CR); CTRL-FIRED (\frac -> form feed); CTRL-FIRED (\sqrt -> lost backslash); CTRL-FIRED (\rho -> CR, synthetic)
quote-check: 10 quotes present and backed; CTRL-FIRED quote-check (r1 threshold restored has no backing)
PRE   sha1 0c4fe5b56f89299d0db2ec70bf1366f1cf1bf086  1558052 B
INS   sha1 b6f4ef57502ae95c2f5eda62e949638b3702f94c  9622 B  CRLF=106
POST  sha1 c2bc9e9f45bbe4480d0aa74c5e59d8960c5b0ca5  1567674 B
anchor PRE line 4063, POST line 4169
payload POST lines 4063-4168
POST recomputed by slicing: OK c2bc9e9f45bbe4480d0aa74c5e59d8960c5b0ca5 1567674
```

**Note on the command count (finding 3).** The round-1 pack quoted "257 commands", but make_payload_r1_out.txt prints 259. The correct round-1 figure is 259. The r2 payload has 269, from the added `\lvert`, `\gamma`, `\alpha`, `\rvert`, `\sqrt` and similar commands.

**Certificate lines, verbatim from `cert_r2_out.txt`:**
```
c2bc9e9f45bbe4480d0aa74c5e59d8960c5b0ca5 chapters/appH-microscopic-proofs.tex (1567674 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 637 pages, 4496387 bytes
probe 'are only sketched here': 1
probe 'pointwise, so for a cut-off': 1
probe 'are sketched, not written out': 1
probe 'the relative bound is less than one, and by the Kato': 1
control (trailing space injected): git diff --check rc=2 -> FIRED
scratch trees removed: True
CERT PASS
```
The probe "are only sketched here" matches across the source line break `only\nsketched`, because pdftotext whitespace is flattened. The √2 clause and the display are covered by the "pointwise, so for a cut-off" and "the relative bound is less than one" probes, and the margin scan shows 0 Overfull boxes.

### Artefact hashes (sha1)

- **New in r2:**
  - f8b_r2.py `8b222ffec8391518dcf64f40547cb35f9707b5ec`
  - f8b_r2_out.txt `f5a6229786ffeeec816cab1e2be2534ce722031d`
  - make_payload_r2.py `f40798e4ff17a8d04f8d6931da4d9a160e50c0ac`
  - make_payload_r2_out.txt `bd9450385c2adba9272c6022b47da7e810c1f795`
  - payload_src_r2.tex `b2280088b5a18e6fedc948d60122c0d13b524fb7` (9,515 B)
  - payload_r2_crlf.tex `b6f4ef57502ae95c2f5eda62e949638b3702f94c` (9,622 B, 106 CRLF)
  - appH-spliced-r2.tex `c2bc9e9f45bbe4480d0aa74c5e59d8960c5b0ca5` (1,567,674 B)
  - cert_r2_out.txt `0b4a88a33c509f9271cac17a77a098ef99bc4454`
- **r1, untouched:**
  - payload_src_r1.tex `347b4a30e622b544de9290d54b0517a4ee46b017`
  - fermi_dirac.py `e63d0f582e8f116e47382977588824c9aba2bbbb`
  - fermi_dirac_out.txt `08727f7797e2d1afb4470d7167c0cc8b27e9aafb`
  - product_parity.py `4d22bf77f30fab5108b760a6ce579a057115a362`
  - product_parity_out.txt `f2ca50f427484dc33b2b3b2c108921c1905fde62`
- **review-r1.md** `c213d478c69fbeb67c47dad4a7cab2d701f8f1b2`
- payload_r1_crlf.tex and appH-spliced-r1.tex are superseded.

## Decisions Taken

Response to each review-r1 finding:
1. **Finding 1 (relative bound): applied verbatim.** The general constant is √2κδ/(1−κδ), with κδ < √2 − 1.
   - I keep the umbilic sharpening in the proposal only, as the review directed. It is worth recording for the item-273 balls.
   - *Rejected:* stating the sharper constant for general Σ via Gårding with +η. It is not needed, since δ is free, and it would add an unwritten argument.
2. **Finding 2 (tier wording): applied verbatim.** "Only sketched here" and "sketched, not written out". I accept the review's tier, which needs no downgrade.
3. **Finding 3 (257 → 259):** corrected in this proposal's pack note. The r2 count is 269.
4. **Finding 4 (item-273 qualifier):** "at first order about the constant block" is kept in the payload (unchanged sentence) and in every mention in this proposal: Result, C8, Remaining open step, and the gatekeeper instructions. For the ledger/frontier wording see "Special instructions".
5. **Finding 5 (stale text):** no edit to items 259/273/274/275, as in the review-275 precedent.

The round-1 decisions 1–5 (Fermi-tube route, T-symmetry, O(1) claim, no numerical curved heat trace, placement) stand.

## Milestone assessment

Routine; milestone code: none. This supplies a sub-premise of a PROGRAMME-CONDITIONAL chain, at first order about the constant block, and constructs the extension. It is not the stationarity step of B.

## Status-label recommendation

None. The critical-path set is A, B, C, D1, E, F, G-derived and N (ch17 completion criterion). Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Author decision needed

None.

## Remaining open step

**Scope of what is established** (review-r1, recorded verbatim in substance):
- **Exact:**
  - R1 for every smooth closed Σ in a hyperplane at the constant block, including the extrinsic/half-density cancellation;
  - the T-parity selection rule.
- **Proved, given standard functional analysis:**
  - the product operator;
  - Kato–Rellich for small κδ, with the corrected constant (√2κδ/(1−κδ), κδ < √2 − 1);
  - the gluing lemma, giving existence, independence of the choices and unit speed;
  - the domain equals the frozen less-singular domain at each y.

  The C9 obstruction does not arise for curved closed ∂D at the constant block.
- **Derived within the class, with sketched trace-norm estimates:**
  - R3, with no s^{-1/2} term (the parity part is exact) and an O(1) remainder;
  - R4 for the transition matrix and L = 1 − 2N̂N̂ᵀ, with constant proper-time limits.
- **Not established:**
  - nonconstant backgrounds at finite amplitude (what item 273 ultimately uses);
  - second order and the s⁰ terms;
  - the Dirac s^{-1/2} kink coefficient;
  - P, or L₀ with a jump;
  - edge modes and Moyal corrections;
  - matrix-state selection;
  - deriving ass:EE.

**Ranked avenues** (review-r1 order, derivation-first):
1. **Finite-amplitude nonconstant backgrounds for the item-273 class.** The R1/R2 machinery with the item-275 straightening is the natural route. It is positive-aimed, and it is the step between "at first order about the constant block" and what item 273 uses.
2. **The Dirac kink coefficient c_{-1/2} for L = 1 − 2N̂N̂ᵀ,** using the product reduction.
3. **Write out Lemma U (and L) in full,** which would remove "sketched".
4. **Matrix-state selection of replica, pairing and extension.** This is gated by A (ch17: B is DERIVED only after A). What transfers: the extension constructed here is the object that selection would have to pick.
5. **Second order and s⁰.**
6. **P, or L₀ with a jump** (bottom).

**Problem B itself.** The Missing step (appH L2225–2234) is untouched: δS_D = 0 from the microscopic dynamics, ass:EE, and the emergent-metric map.

## Special instructions for the gatekeeper

- **Check the diff against r1.** It should consist exactly of the three review snippets (`diff payload_src_r1.tex payload_src_r2.tex`: 4 hunks, all within the snippets). The generator asserts byte equality against review-r1.md.
- **Re-check §3 (corrected):**
  - ΓΓ† = 2·1 with hermitian unitary gammas;
  - the attainment vector X_4 = γ⁴γ³X_3;
  - the threshold √2 − 1;
  - the umbilic sharpening, which uses that f depends on u only and that K_Σ acts on y only. It must not appear in the payload.
- **Must not be asserted:**
  - closure of B, or any status change;
  - that the item-273 defect is cancelled;
  - the premise on nonconstant backgrounds at finite amplitude;
  - P / L₀ with a jump; matrix-state selection; second order; s⁰.
- **Ledger and frontier wording (finding 4).** Any ledger or frontier line must read "item-273 n_D > 0 Dirac premise supplied **at first order about the constant block** (balls; transition matrix / L = 1 − 2N̂N̂ᵀ; extension constructed, no H_loc; trace-norm estimates sketched)". It must never read an unqualified "premise supplied".
- **Integration (if ACCEPT).** This is ordinal 191, a pure insertion before the anchor.
  - PRE appH `0c4fe5b56f89299d0db2ec70bf1366f1cf1bf086` / 1,558,052 B.
  - INS `b6f4ef57502ae95c2f5eda62e949638b3702f94c` / 9,622 B.
  - POST `c2bc9e9f45bbe4480d0aa74c5e59d8960c5b0ca5` / 1,567,674 B.
  - bib untouched; `build_check.py` afterwards.
