# Proposal 199-a-rank4-weight-flow-selection, round 1

## Result

Within the rank-4 region of Problem A, on the weight-flow side of the selection
datum (input (a), appH L1374 / L1663), three things are established, all
insert-only and all inside the recorded data class:

1. **Candidate-set reduction (established derivation).** Within the lifted
   multiplication subgroups — whose generators are, by the recorded
   classification (appH L1695, L1698, measurable/a.e. reading), proportional to
   the matrix-fixed generator \(\mathsf L_{\mathrm P}=2\ln(|1+\mathsf q|/|\mathsf q|)\) —
   the candidate one-particle spaces are \(\mathfrak h_{c\mathsf L_{\mathrm P}}\),
   \(c\in\mathbb R\setminus\{0\}\), and \(\{c\mathsf L_{\mathrm P}>0\}=\mathfrak K_>\)
   for \(c>0\) and \(=\{\mathsf L_{\mathrm P}<0\}\) for \(c<0\). The
   weight-flow-side selection therefore reduces exactly to the sign of \(c\): a
   **two-element candidate set** \(\{\mathfrak h_{\mathrm{fl}},\mathfrak h_{-\mathsf L_{\mathrm P}}\}\),
   the second element being the adjoint image of the first (appH L1371: "the
   reversed flow gives the adjoint image").

2. **Adjoint-involution symmetry (established derivation).** The map
   \(\mathsf J:\mathsf e\mapsto\bar{\mathsf e}(-1-\cdot)\) on the multiplicity
   space \(\mathfrak K\) — the \(\mathfrak K\)-factor part of the transport
   adjoint (appH L1348) — is an antiunitary involution; it preserves the planar
   measure \(\mathrm d^2\mathsf q\) (Jacobian \(\mathrm{diag}(-1,-1)\)), it
   preserves the family and the lifted family (the family condition
   \(\varphi(\mathsf q)=\overline{\varphi(-1-\mathsf q)}\) is exactly
   \(\mathsf J\mathsf M_\varphi\mathsf J=\mathsf M_\varphi\)), it sends a
   multiplication multiplier to its complex conjugate composed with
   \(\mathsf q\mapsto-1-\mathsf q\), and — because \(\mathsf L_{\mathrm P}\) is
   **odd** under this map — it **commutes with the recorded flow**
   (\(\mathsf J\mathsf M_{m_t}\mathsf J=\mathsf M_{m_t}\), not
   \(\mathsf M_{m_t}^{-1}\)) while **exchanging the two half-spaces**
   \(\{\mathsf L_{\mathrm P}>0\}\leftrightarrow\{\mathsf L_{\mathrm P}<0\}\) and
   hence the two candidate one-particle spaces. Verified symbolically (sympy)
   and on a finite model (numpy) with counterexample teeth: the oddness of
   \(\mathsf L_{\mathrm P}\) is load-bearing (an even generator would invert the
   flow instead), antiunitarity is load-bearing (the linear pullback fails it),
   and the half-space exchange belongs to the involution, not to the flow (the
   flow preserves support).

3. **No-preference bound (established, bounded conclusion).** Every recorded
   ingredient of the multiplicity-space data — the measure, the flow multipliers,
   the family, the lifted family, the recorded witnesses — is \(\mathsf J\)-invariant,
   and the only candidate-selecting ingredient, the choice of the positive
   spectral subspace \(\mathfrak K_>\), is not. Hence **no functional of the
   recorded multiplicity-space data alone prefers \(\mathfrak h_{\mathrm{fl}}\)
   over its adjoint image**, and the identification of the physical one-particle
   space with the positive spectral subspace of the recorded flow — input (a) —
   is the residual datum that the recorded multiplicity-space data alone does
   not supply.

This is a **bounded** result on head-edge route (i): an exact candidate-set
reduction, an exact symmetry analysis, and an exact location of the missing
ingredient (the flow-direction / positive-spectral-subspace choice on the
\(\mathfrak K\)-factor, equivalently the transport orientation). It does **not**
derive the selection of \(\mathsf j_{\mathrm P}\), does not close anything in
Problem A, and changes no status, priority or completion label. The target
remains **OPEN**.

## Target and status

- **Problem:** `A.map.rank4-stabilizer-symmetry-derivation` (chain-4 HEAD edge,
  rank 3, attempted-open) — the rank-4 selection datum / input (a): the
  assertion that the recorded symmetry selects the physical one-particle space
  (appH L1374, L1663 "the missing assertion").
- **Route:** (i) weight-flow-side selection, ranked (1) in item-198
  review-r2.md and in `reports/ledger.md` ## 198 "Next avenues": "a
  matrix-determined functional of the flow L_P = 2 ln(|1+q|/|q|), {L_P>0} = K_>,
  stationary precisely on the selected h_L (most promising: positive-aimed,
  directly consumes the recorded matrix-fixed generator; the post-120
  weight-flow phrasing constraint applies - no GMA instantiation)".
- **Status (problem-ledger appendix, appH L15-20, re-verified live this
  session):** Problem A — `Status: OPEN. Priority: CRITICAL PATH for the
  matrix-derived label. Completion: PROGRAMME CONDITIONAL.` The general
  matrix-to-modular map remains unproved; a scope-limited Presentation-B model
  may retain Assumption~`ass:dictionary` and claims no derivation from the
  matrix model.
- **Chapter 17 (ch17-agenda.tex L377-382, re-verified live):** "Problem A: the
  infrared dictionary. *OPEN; CRITICAL PATH for the matrix-derived label.*" —
  consistent with the ledger label.
- **Dependencies consumed:** item-195 lifted-subgroup classification (appH
  L1695/L1698), item-197 candidate-one-particle-space characterisation
  (appH L1658-1667), item-191 tensor-factor separation (appH L1605-1617),
  item-198 all-orders invariance and redirect (appH L1731-1755).
  Assumption~`ass:dictionary` is **not** consumed (it stays an ASSUMPTION;
  the dictionary side is route (ii), gated and deprioritized).
- **Classification:** PROGRAMME-CONDITIONAL. This is a bounded advance on an
  OPEN CRITICAL PATH target; it closes nothing.

## Source reading

**digest + targeted reads.** `python scripts/make_digest.py --check` prints
`DIGEST CURRENT`; noting the standing caveat that this check is vacuous on the
permanently-dirty tree, the anchor-critical PRE state was independently
re-verified fail-closed against live bytes by `make199_r1.py`
(sha1 `ae99840c67f39ee2ca5c5077f4b30f727f65bfb0`, 1,197,553 B). Full reads:
appH L15-20 (Problem A ledger label), L1323-1402 (quadratic fluctuations, flow,
\(\mathfrak h_{\mathrm{fl}}\), \(\mathfrak K_>\), input (a), the family),
L1605-1668 (tensor-factor separation, candidate one-particle spaces, matrix
determination of the generator), L1689-1700 (third-order term, lifted cocycle
classification L1695), L1731-1764 (item-198 fourth-order term, the Missing step
anchor); ch17-agenda L377-392 (Problem A criterion);
`reports/graph/frontier.yaml` (HEAD edge, `dispatch_order_post122`,
`post122_note`); `reports/ledger.md` ## 198 (Next avenues, exact route-(i)
phrasing); item-198 `review-r2.md` (ranking), `make198_r1.py` and
`payload_src_r1.tex` (pack conventions). No unreadable files. This is **not** a
full scan; a protocol-3(a) full scan is due at ordinal 123 if this item is
integrated (frontier cadence note), on the split-pass architecture.

## Research and reasoning

**Step 1 — candidate set.** Recorded (appH L1660-1661): a one-parameter subgroup
of the family acting on \(\mathfrak K\) by multiplication has multiplier
\(e^{\mathrm is\mathsf L}\), \(\mathsf L\) real, obeying the family condition
\(\varphi(\mathsf q)=\overline{\varphi(-1-\mathsf q)}\); the positive complex
structure places its \(\mathrm i\)-eigenspace in the positive spectral subspace
of its generator, so the candidate one-particle spaces are
\(\mathfrak h_{\mathsf L}=\mathcal Y(\mathcal H\otimes L^2(\{\mathsf L>0\}))\).
Recorded (appH L1695, L1698): a one-parameter subgroup has **all** members
lifted exactly when \(\mathsf L\) satisfies the additive cocycle
\(\mathsf L(\mathsf q_1)+\mathsf L(\mathsf q_2)=\mathsf L(\mathsf q_3)\); its
measurable solutions are \(\mathsf L=c\ln(|\mathsf q|/|1+\mathsf q|)=-\tfrac{c}{2}\mathsf L_{\mathrm P}\),
i.e. proportional to \(\mathsf L_{\mathrm P}\) (measurable/a.e. reading — the
item-196 note records that the pointwise reading is false; the half-spaces
\(\{c\mathsf L_{\mathrm P}>0\}\) are a.e.-determined). Hence the candidates
within the lifted multiplication subgroups are \(\mathfrak h_{c\mathsf L_{\mathrm P}}\),
\(c\in\mathbb R\setminus\{0\}\) (\(c=0\) gives the trivial subgroup and an empty
positive set — excluded; verify tooth C2). Since \(\mathsf L_{\mathrm P}\) is
real, \(\{c\mathsf L_{\mathrm P}>0\}=\mathfrak K_>\) for \(c>0\) and
\(=\{\mathsf L_{\mathrm P}<0\}\) for \(c<0\) (verify C1 at
\(c\in\{1.0,0.3,2.5,-0.7,-3.0\}\)). The selection therefore reduces exactly to
\(\operatorname{sign}(c)\): the two-element candidate set
\(\{\mathfrak h_{\mathrm{fl}},\mathfrak h_{-\mathsf L_{\mathrm P}}\}\). The
second candidate is the adjoint image: appH L1371 records "the reversed flow
gives the adjoint image", and reversal sends \(\mathsf L_{\mathrm P}\mapsto-\mathsf L_{\mathrm P}\).

**Step 2 — adjoint involution.** \(\mathsf J:\mathfrak K\to\mathfrak K\),
\(\mathsf J\mathsf e(\mathsf q)=\overline{\mathsf e(-1-\mathsf q)}\) (the
\(\mathfrak K\)-factor part of the transport adjoint, appH L1348). Claims and
verifications:

- \(\mathsf J^2=\mathrm{id}\) (verify B1a).
- Antiunitary: \(\langle\mathsf J\mathsf e_1,\mathsf J\mathsf e_2\rangle=\langle\mathsf e_2,\mathsf e_1\rangle\)
  (verify B1b), because \(\mathsf q\mapsto-1-\mathsf q\) preserves
  \(\mathrm d^2\mathsf q\) (Jacobian \(\mathrm{diag}(-1,-1)\), \(|\det|=1\);
  verify A3) and conjugation swaps the inner product. Consequence (observation,
  not separately payload-claimed): \(\mathsf J\) is an isometry of the real
  inner product \(\operatorname{Re}\langle\cdot,\cdot\rangle\), hence a symmetry
  of the recorded trace form. Tooth B1c: the linear pullback
  \(\mathsf e\mapsto\mathsf e(-1-\cdot)\) fails antiunitarity.
- Preserves the family: \(\mathsf J\mathsf M_f\mathsf J=\mathsf M_{\overline{f\circ\mathrm{inv}}}\);
  the family condition \(\varphi(\mathsf q)=\overline{\varphi(-1-\mathsf q)}\)
  is exactly \(\mathsf J\mathsf M_\varphi\mathsf J=\mathsf M_\varphi\). For
  lifted characters \(\varphi=|r|^{\mathrm i\alpha}e^{\mathrm in\arg r}\),
  \(r=(1+\mathsf q)/\mathsf q\), the condition reduces to
  \(r(-1-\mathsf q)=1/r(\mathsf q)\) (verify A4/A5). The recorded witness
  \(\varphi=e^{\mathrm is\operatorname{Im}\mathsf q}\) is in the family, hence
  \(\mathsf J\)-invariant (\(\operatorname{Im}(-1-\mathsf q)=-\operatorname{Im}\mathsf q\)).
- **Commutes with the flow:** \(\mathsf J\mathsf M_{m_t}\mathsf J=\mathsf M_{\overline{m_t\circ\mathrm{inv}}}\);
  with \(m_t=e^{\mathrm it\mathsf L_{\mathrm P}}\) and \(\mathsf L_{\mathrm P}\)
  **odd** (verify A1: \(\mathsf L_{\mathrm P}(-1-\mathsf q)+\mathsf L_{\mathrm P}(\mathsf q)=0\)),
  \(m_t\circ\mathrm{inv}=m_t^{-1}\) and \(\overline{m_t^{-1}}=m_t\) since
  \(|m_t|=1\); hence \(\mathsf J\mathsf M_{m_t}\mathsf J=\mathsf M_{m_t}\)
  (verify B2a at \(t\in\{0.7,-1.3,2.0,0.05\}\); tooth B2b: \(\neq\mathsf M_{m_t}^{-1}\)).
  At generator level \(\mathsf J(\mathrm i\mathsf L_{\mathrm P})\mathsf J=\mathrm i\mathsf L_{\mathrm P}\)
  while \(\mathsf J\mathsf L_{\mathrm P}\mathsf J=-\mathsf L_{\mathrm P}\): the
  involution is a symmetry of the flow group that flips the sign of the
  self-adjoint generator. Tooth B2c: an **even** generator would satisfy
  \(\mathsf J\mathsf M\mathsf J=\mathsf M^{-1}\) — oddness of \(\mathsf L_{\mathrm P}\)
  is load-bearing.
- **Exchanges the half-spaces:** \(\mathsf L_{\mathrm P}\circ\mathrm{inv}=-\mathsf L_{\mathrm P}\)
  gives \(\mathrm{inv}(\{\mathsf L_{\mathrm P}>0\})=\{\mathsf L_{\mathrm P}<0\}\)
  (verify B3a/B3b); tooth B3c: the flow multiplier preserves support, so the
  exchange is the involution's, not the flow's.

Coherence check: \(\mathsf J\) is **not** time reversal \(t\mapsto-t\) (which
inverts the flow group); it is a separate \(\mathbb Z/2\) symmetry commuting
with the flow, and it realises the "adjoint image" map of appH L1371 at the
level of the one-particle spaces (\(\mathsf h_{\mathrm{fl}}\mapsto\mathfrak h_{-\mathsf L_{\mathrm P}}\)).

**Step 3 — no-preference.** The recorded multiplicity-space ingredients are:
the planar measure (\(\mathsf J\)-invariant), the flow multipliers
(\(\mathsf J\)-invariant, Step 2), the family and lifted family
(\(\mathsf J\)-invariant), the recorded witnesses (\(\mathsf J\)-invariant). The
only ingredient that can select a candidate is the choice of the positive
spectral subspace \(\mathfrak K_>\) of the flow generator, and \(\mathsf J\) maps
\(\mathfrak K_>\) onto its complement \(\{\mathsf L_{\mathrm P}<0\}\). Hence any
functional built from the recorded \(\mathsf J\)-invariant ingredients is
\(\mathsf J\)-invariant and assigns equal value to the two candidates: the
recorded multiplicity-space data does not prefer \(\mathfrak h_{\mathrm{fl}}\)
over its adjoint image. This is exact, not heuristic — the exchange is an exact
antiunitary symmetry of the recorded data.

**Step 4 — avenues explored before recording the bound (author directive
2026-11-20).**

- (a) **KMS / modular state import:** blocked by the recorded obstruction
  (appH L1141-1142: \(\varphi_{\mathrm P}\) is not a state; no faithful normal
  state has \(\sigma^{\mathrm P}\) as its modular group) — re-verified current
  this session. This blocks the literal-state / GMA instantiation; it means no
  recorded state data can break the \(\mathsf J\)-exchange via modular structure.
- (b) **Quasi-free ground state** \(\Psi_{\mathrm F}\) (appH L1381): built from
  \(\mathfrak h_{\mathrm{fl}}\), so using it to select \(\mathfrak h_{\mathrm{fl}}\)
  is circular.
- (c) **Variational / spectral-overlap functionals** on the recorded data: all
  \(\mathsf J\)-invariant by Step 3 — cannot prefer.
- (d) **Rotations** \(r\mapsto e^{\mathrm i\theta}r\) and **dilations**
  \(W_c\) on \(\mathfrak K\): not in the family (they do not commute with
  \(r\mapsto1/r\); \(W_c\) for \(c\neq1\) violates the family condition), so they
  enlarge neither the candidate set nor the symmetry of the recorded data. The
  \(n\)-direction (\(\arg r\)) is discrete — no one-parameter subgroup within the
  lifted multiplication class beyond \(\propto\mathsf L_{\mathrm P}\).
- (e) **Sign structure \(w_k\) / time index on \(E_2\) or \(E_3\)** (H-factor):
  appH L1356 records \(a=\pm1\) for the time index; the sign / time-index choice
  is H-factor data on which \(\mathsf J\) acts trivially. Whether the matrix
  integral fixes a transport orientation correlated with the
  \(\mathfrak K\)-factor half-space is **unresolved** — ranked avenue 1.
- (f) **Full family beyond multiplication:** deprioritized under rule 2a
  (review-r2 ranking (iii); the frontier already ranks
  `A.map.rank4-candidate-family-full-characterization` low); the plausible
  outcome is the same bounded no-go in a further named class, so it is recorded
  at the bottom and not proposed as the next package.

**Ranked open avenues (derivation-first).**

1. **Transport-orientation datum (H-factor / matrix-integral side).** Determine
   from the matrix integral whether the orientation of the transport
   \(\mathcal Y\) (equivalently the choice of \(\mathfrak K_>\) over its
   \(\mathsf J\)-image, equivalently the flow direction on the
   \(\mathfrak K\)-factor) is fixed by the recorded matrix data — e.g. by the
   sign structure of the Plancherel density \(h_{\mathrm P}\), the time-index
   choice on \(E_2\) vs \(E_3\), the signs \(w_k\), or the raising
   characterisation (appH L1372) — and derive the selection of
   \(\mathsf j_{\mathrm P}\) / \(\mathfrak h_{\mathrm{fl}}\) from it. Success
   criterion: a matrix-determined argument breaking the \(\mathsf J\)-exchange,
   yielding input (a) as a derivation. This is the only avenue whose plausible
   outcome is a **positive derivation** of the named missing step.
2. **Dictionary-side selection (route (ii)).** A consequence of
   `ass:dictionary` breaking the \(\alpha/n\) degeneracy — gated on
   `ass:dictionary`, which stays an ASSUMPTION; deprioritized by the dispatch.
   Transfers to the front only if avenue 1 shows the H-factor data cannot break
   the exchange.
3. **Regulated-trace / finite-dimensional route.** Item-192 records (appH
   L1619-1635) that a regulated trace breaks the recorded degeneracy only by
   importing multiplicity data; a relaxation would have to derive that
   multiplicity data from the matrix integral. Plausible outcome is a further
   bounded no-go unless the multiplicity data is derived.
4. **Full family beyond multiplication** — bottom of the record (rule 2a);
   plausible outcome is the same bounded no-go in a further named class.

**Comparison with the original target.** The original target is to *positively
select* \(\mathsf j_{\mathrm P}\) / \(\mathfrak h_{\mathrm{fl}}\) (input (a)).
This package does not achieve that; it proves that the weight-flow-side
functional described in route (i) **cannot be built from the recorded
multiplicity-space data alone** (every candidate is \(\mathsf J\)-invariant), and
it exactly locates the residual ingredient. The target remains OPEN.

## Claim classification

| # | Claim | Class |
|---|-------|-------|
| 1 | Candidate-set reduction to \(\operatorname{sign}(c)\); two-element candidate set \(\{\mathfrak h_{\mathrm{fl}},\mathfrak h_{-\mathsf L_{\mathrm P}}\}\) | **established** (derivation consuming the recorded lifted-subgroup classification L1695/L1698 in its measurable/a.e. reading, and the recorded candidate-space characterisation L1661) |
| 2 | \(\mathsf J\) is an antiunitary involution preserving \(\mathrm d^2\mathsf q\), the family and the lifted family; \(\mathsf J\mathsf M_f\mathsf J=\mathsf M_{\overline{f\circ\mathrm{inv}}}\) | **established** (derivation; symbolic + numerical verification with teeth) |
| 3 | \(\mathsf J\) commutes with the recorded flow (oddness of \(\mathsf L_{\mathrm P}\)) and exchanges the two half-spaces, hence the two candidates | **established** (derivation; numerical verification with teeth; oddness load-bearing) |
| 4 | The recorded multiplicity-space data does not by itself prefer \(\mathfrak h_{\mathrm{fl}}\) over its adjoint image; the positive-spectral-subspace identification is the residual datum | **established, bounded** (exact symmetry argument on the recorded-ingredient class; exact hypothesis class below) |
| 5 | The KMS / modular-state route is blocked | **established** (recorded obstruction appH L1141-1142, re-verified current) |
| 6 | The transport orientation is fixed by the matrix integral | **unresolved** (ranked avenue 1) |
| 7 | No closure; spacetime remains emergent | scope statement |

**Exact hypothesis class of claim 4 (the bounded no-go).** The no-preference
conclusion holds for functionals of the recorded multiplicity-space data — the
planar measure, the flow multipliers, the family, the lifted family, the recorded
witnesses — at the rank-4 recorded background with the recorded transport
\(\mathcal Y\). It does **not** exclude selection by: H-factor /
transport-orientation data (the matrix integral's fixing of the flow direction),
state data, interacting actions, regulated traces, higher-degree symbols, the
full (non-multiplication) family, or the \(H_D\)/\(U_{\mathrm{ent}}\)
identification. All of these are disclaimed by the payload closer.

## Proposed changes

One insert-only paragraph in `chapters/appH-microscopic-proofs.tex`, placed
immediately before the unique two-line "Missing step." anchor. No existing text
is replaced or removed; no stale passages elsewhere require correction (the
payload refines the weight-flow side of the redirect recorded at appH L1753 and
is consistent with the "missing assertion" recorded at appH L1663).

**Anchor (quoted, occurs exactly once; the single-line heading
`\paragraph{Missing step.}` occurs 9 times and is never the anchor):**

```latex
\paragraph{Missing step.}
An error-controlled identification of the algebraic inclusion generated
```

(first sentence `\paragraph{Missing step.}`, first line of the anchor body
`An error-controlled identification of the algebraic inclusion generated`;
confirmed unique by byte search in `make199_r1.py`, PRE line 1757).

**Payload (inserted before the anchor; `payload_src_r1.tex`, LF on disk, spliced
as CRLF):**

```latex
\paragraph{The weight-flow-side selection reduces to the sign of the generator, and the adjoint involution exchanges the two candidate one-particle spaces.}
Keep the background with its signs \(w_k\), the realization on \(\mathcal H=L^2(\mathbb R^2,\mathrm d^2\zeta)\), the unitary \(\mathcal Y\), the multiplicity space \(\mathfrak K=L^2(\mathbb C,\mathrm d^2\mathsf q)\) with \(\mathsf q=\zeta'/(\zeta-\zeta')\), the subspace \(\mathfrak K_>=\{\operatorname{Re}\mathsf q>-\tfrac12\}\) and the one-particle space \(\mathfrak h_{\mathrm{fl}}=\mathcal Y(\mathcal H\otimes\mathfrak K_>)\), the flow \(\operatorname{Ad}h_{\mathrm P}^{\mathrm it}\) with kernel multiplier \((|1+\mathsf q|/|\mathsf q|)^{2\mathrm it}=\mathrm e^{\mathrm it\mathsf L_{\mathrm P}}\) and generator \(\mathsf L_{\mathrm P}=2\ln(|1+\mathsf q|/|\mathsf q|)\), the family \(\mathcal Y(1\otimes\mathsf V)\mathcal Y^*\) and the candidate one-particle spaces \(\mathfrak h_{\mathsf L}\) of the preceding paragraphs.
The one-parameter subgroups all of whose members are lifted have generator proportional to \(\mathsf L_{\mathrm P}\), so within the lifted multiplication subgroups the candidate one-particle spaces are \(\mathfrak h_{c\mathsf L_{\mathrm P}}\) with \(c\in\mathbb R\setminus\{0\}\), and \(\{c\mathsf L_{\mathrm P}>0\}=\mathfrak K_>\) for \(c>0\) and \(=\{\mathsf L_{\mathrm P}<0\}\) for \(c<0\); the weight-flow-side selection therefore reduces exactly to the sign of \(c\), a two-element candidate set \(\{\mathfrak h_{\mathrm{fl}},\mathfrak h_{-\mathsf L_{\mathrm P}}\}\).
The adjoint of the transport is \(\mathsf e\mapsto\bar{\mathsf e}(-1-\cdot)\) on \(\mathfrak K\); it is an antiunitary involution, it preserves the planar measure \(\mathrm d^2\mathsf q\), it preserves the family and the lifted family, and it sends a multiplication multiplier to its complex conjugate composed with \(\mathsf q\mapsto-1-\mathsf q\).
Since \(\mathsf L_{\mathrm P}\) is odd under this map, that composition returns the flow multiplier itself, so the involution commutes with the flow, while it exchanges the two half-spaces \(\{\mathsf L_{\mathrm P}>0\}\) and \(\{\mathsf L_{\mathrm P}<0\}\) and hence the two candidate one-particle spaces \(\mathfrak h_{\mathrm{fl}}\) and \(\mathfrak h_{-\mathsf L_{\mathrm P}}\).
The recorded multiplicity-space data is therefore invariant under the adjoint involution, which commutes with the flow and exchanges the two candidates, so the recorded data does not by itself prefer \(\mathfrak h_{\mathrm{fl}}\) over its adjoint image, and the identification of the physical one-particle space with the positive spectral subspace of the recorded flow is the residual datum that the recorded multiplicity-space data alone does not supply.
These are an exact determination of the candidate-set reduction within the lifted multiplication subgroups and an exact symmetry analysis of the adjoint involution on the recorded multiplicity-space data.
They do not derive the selection of \(\mathsf j_{\mathrm P}\), elevate the symmetry input to a derivation from the matrix integral, prove that the stated symmetry class is the full symmetry group of the action, resolve the reading of a background fixed when the flow shifts \(X_0\), treat a regulated trace, interactions or symbols of higher degree, identify \(-\mathrm iK_0\) or \(\mathrm d\Gamma_{\mathrm F}(k)\) with \(H_D\) of Definition~\ref{def:rhoD} or with \(U_{\mathrm{ent}}\) of Definition~\ref{def:Uent}, derive the dictionary assumption, and close nothing in Problem~A.
```

**Scoped status sentence.** The paragraph closes with the
"These are ... / They do not ... and close nothing in Problem~A." pair, matching
the convention of the preceding integrated paragraphs (appH L1754-1755); the
`They do not ...` sentence is the one scoped status sentence. No `Status:` line
is added (the payload carries zero status tokens, verified by the generator).

**References.** `\ref{def:rhoD}` and `\ref{def:Uent}` are the only `\ref`s in the
payload; both labels exist and are unique (verified via
`python scripts/label_index.py`: `def:rhoD` defined in
`chapters/ch06-entanglement-equilibrium.tex:133`, `def:Uent` defined in
`chapters/ch06-entanglement-equilibrium.tex:293`). No `\label`, no `\cite`, no
duplicate labels introduced.

**Right-margin discipline.** The compile certificate reports `Overfull hbox:
total 0, > 2.0pt 0, max 0.000pt` — the payload adds no Overfull \hbox above 2pt.

## Verification scripts

All scripts live in `proposals/199-a-rank4-weight-flow-selection/`.

- **`verify199_r1.py`** (+ saved output `verify199_r1_output.txt`, `VERIFY PASS`,
  `NFAIL = 0`). Part A (sympy, continuous identities): A1 \(\mathsf L_{\mathrm P}\)
  odd; A2 flow-multiplier inversion under the involution; A3 \(|\mathrm{Jacobian}|=1\);
  A4 \(r(-1-\mathsf q)=1/r(\mathsf q)\); A5 lifted-family condition reduces to A4.
  Part B (numpy finite model, grid symmetric about \(-1/2\), singular points
  \(\mathsf q=0,-1\) skipped): B0 involution permutations for \(N\in\{39,40,41,60\}\);
  B1a \(\mathsf J^2=\mathrm{id}\); B1b antiunitarity; B1c TOOTH (linear pullback
  not antiunitary); B2a/B2b \(\mathsf J\mathsf M\mathsf J=\mathsf M\) and
  \(\neq\mathsf M^{-1}\) for \(t\in\{0.7,-1.3,2.0,0.05\}\); B2c TOOTH (even
  generator \(\Rightarrow\) inverts — oddness load-bearing); B3a/B3b half-space
  exchange; B3c TOOTH (flow preserves support). Part C: C1 sign reduction for
  \(c\in\{1.0,0.3,2.5,-0.7,-3.0\}\); C2 TOOTH (\(c=0\) empty); C3 two-element set.
- **`make199_r1.py`** (canonical generator). Kit selftest first; PRE pin
  fail-closed (`ae99840c...`/1,197,553 B); anchor two-line unique + heading 9×;
  SRC pin (`febc4335...`/3,529 B); INS pin (`fe802504...`/3,540 B, CRLF=9);
  independent CRLF re-derivation; escape-survival guard + control (item 144);
  nine content pins each with mutation teeth; negative pins (no closure
  language, no labels, no cites, no status tokens); kit guards + `check_payload`
  (all 23 kit positive controls fire); six CTRL controls (status-token, label,
  anchor-uniqueness, wrong-anchor, blank-line-join, idempotence); splice + byte
  accounting (POST 1,201,093 B) + insert-only slice check (POST minus INS == PRE
  byte-exact); output content pin; writes `appH-spliced-r1.tex` and `splice-r1.txt`.
- **`test_pins_r1.py`** — needle constructions against the payload source;
  expected 9× `OK`, `ALL PINS MATCH`, exit 0.
- **`cert199_r1.py`** (+ saved output `cert199_r1_output.txt`, `CERT PASS`).
  Out-of-repo compile certificate via `payload_kit.compile_cert`: three pdflatex
  passes + bibtex, rc=[0,0,0,0]; 0 undefined citations / references /
  multiply-defined; **0 Overfull \hbox > 2.0pt (total 0)**; **535 pages**
  (baseline unchanged); five unique hyphen-free probes ×1 and the shared closer
  ×19 (18+1); `git diff --check` clean with the trailing-space control FIRED;
  scratch tree outside the repo and removed.

**Reproduction pack (exact re-run commands and expected invariant outputs).**
Run from the repository root `C:\Users\redgi\Projects\namcg-lab@gpu`:

```
python -I proposals/199-a-rank4-weight-flow-selection/verify199_r1.py
    # expected: every line PASS, "NFAIL = 0", "VERIFY PASS", exit 0
python -X utf8 proposals/199-a-rank4-weight-flow-selection/test_pins_r1.py
    # expected: 9 lines "OK", "ALL PINS MATCH", exit 0
python -I proposals/199-a-rank4-weight-flow-selection/make199_r1.py
    # expected: "SELFTEST PASS (23 positive controls fired ...)",
    #   "PRE    sha1 ae99840c67f39ee2ca5c5077f4b30f727f65bfb0  1197553 B",
    #   "POST   sha1 3a17db313ab9844cf7978d14d1758f18e043fa27  1201093 B  (PRE + 3540 B)",
    #   all GUARD/CTRL lines present, exit 0
python -X utf8 proposals/199-a-rank4-weight-flow-selection/cert199_r1.py
    # expected: "CERT PASS"; "Overfull hbox: total 0, > 2.0pt 0";
    #   "Output written: 535 pages"; probes 1,1,1,1,1,19; exit 0
```

Kit lines to paste into the review record (from the saved outputs):
`SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`;
`payload guards: CLEAN`; `CTRL-FIRED` ×23; `CERT PASS`;
`Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`;
`Output written: 535 pages, 3858211 bytes`.

## Decisions Taken

- **D1 (slug).** Kept `199-a-rank4-weight-flow-selection` (dispatch prefix
  `199-`; the slug names route (i), the dispatched target). Rejected: renaming.
- **D2 (bounded package vs forced positive functional).** Delivered a bounded
  package (candidate-set reduction + involution symmetry + no-preference) rather
  than force a positive selection functional. Reason: the exhaustive search
  within the recorded multiplicity-space data class (Step 4 (a)-(d)) shows every
  candidate functional is \(\mathsf J\)-invariant; a "selection" would require
  importing an underived orientation datum, violating the post-116
  no-assumed-datum constraint. This favours NAMCG by locating the exact missing
  ingredient and ranking the positive-aimed avenue (transport orientation)
  first. Rejected: asserting a selection functional (unsupported); abandoning
  the route (the no-go is bounded by its hypotheses and forks to avenue 1).
- **D3 (a.e. / measurable reading).** The candidate-set reduction consumes the
  lifted-subgroup classification (appH L1695/L1698) in its measurable/a.e.
  reading, per the item-196 note (pointwise reading false). The payload's
  phrasing "generator proportional to \(\mathsf L_{\mathrm P}\)" matches the
  recorded L1698 wording; the half-spaces are a.e.-determined. Rejected: a
  pointwise-uniqueness reading (would overclaim).
- **D4 (corrected involution algebra).** An earlier session's belief that the
  involution "inverts the flow" (\(\mathsf J\sigma_t\mathsf J=\sigma_{-t}\)) was
  an error. The correct computation is \(\mathsf J\mathsf M_f\mathsf J=\mathsf M_{\overline{f\circ\mathrm{inv}}}\);
  for odd \(\mathsf L_{\mathrm P}\) this returns \(\mathsf M_f\), not
  \(\mathsf M_f^{-1}\). The payload and verifier encode the corrected result;
  the earlier finite-model discrepancy (\(\mathsf{JMJ}\neq\mathsf M\) and
  \(\neq\mathsf M^{-1}\)) was traced to grid points at the singular
  \(\mathsf q=0,-1\) where \(\mathsf L_{\mathrm P}\) diverges, fixed by skipping
  singular indices (clean grid confirms \(\mathsf{JMJ}=\mathsf M\) to \(7\times10^{-16}\)).
- **D5 (no GMA instantiation).** The payload instantiates no GMA and cites no
  modular-theory literature (post-120 weight-flow phrasing constraint). Rejected:
  importing a modular-theory result (blocked by L1141-1142 for the state route
  and unnecessary here).
- **D6 (probe set).** Five unique hyphen-free probes (tree count 0, payload
  count 1 each) plus the shared closer (expected 19 = 18+1), verified before
  pinning. Rejected: hyphenated probes (hyphenation-removal in the kit's text
  flattening could break the match).
- **No `RESEARCHER-DECISION` flags** were outstanding (this is a new item, round
  1); no prior-round questions to resolve.

## Milestone assessment

**Routine.** No MILESTONE.md trigger fires: no critical-path step is derived
(input (a) is not derived; the selection is not derived), and no milestone
verdict is available. The result is a bounded advance on an OPEN CRITICAL PATH
target with an exact redirect to the transport-orientation datum. This is not a
candidate breakthrough under the milestone bar (a critical-path step derived
from the matrix theory, or a missing link closed without new unsupported
inputs).

## Status-label recommendation

Critical-path list derived this session from the problem-ledger appendix
(appH ledger labels, L15-20 et al.) and Chapter 17: Problem A (OPEN, CRITICAL
PATH for the matrix-derived label, PROGRAMME CONDITIONAL), B (OPEN, CRITICAL
PATH, PROGRAMME CONDITIONAL), C (OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL), D
(OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL; D1 in the matrix-derived scope), E
(OPEN, CRITICAL PATH for the matrix-derived label, PROGRAMME CONDITIONAL), F
(OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL), G (OPEN, CRITICAL PATH,
PROGRAMME CONDITIONAL; G-derived), N (OPEN, CRITICAL PATH for the matrix-derived
label, PROGRAMME CONDITIONAL); H, I, J OPTIONAL within their stated scopes. This
matches the CLAUDE.md scope statement (A, B, C, D1, E, F, G-derived, N).
**Affected labels: none.** This proposal changes no status, priority or
completion label anywhere; Problem A remains `Status: OPEN. Priority: CRITICAL
PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.`

## Author decision needed

**None.** The package changes no definition, assumption, scope statement, or
core structure; the candidate-set reduction and the involution symmetry are
derived within the recorded class; the bounded conclusion narrows the
hypothesis class of the weight-flow-side attack without changing any label and
without making any critical-path dependency optional.

## Remaining open step

To close the original target (the selection datum / input (a), appH L1374):
derive from the matrix integral that the transport / flow orientation is fixed —
i.e. a matrix-determined argument (via the sign structure of \(h_{\mathrm P}\),
the time-index / \(w_k\) choice, the raising characterisation, or another
recorded H-factor datum) that **breaks the adjoint-involution exchange** and
selects \(\mathfrak K_>\) over \(\{\mathsf L_{\mathrm P}<0\}\), hence
\(\mathsf j_{\mathrm P}\) and \(\mathfrak h_{\mathrm{fl}}\), with error control.
Equivalently: close ranked avenue 1 (transport-orientation datum). Until then,
input (a) remains a datum; the Missing step (error-controlled identification of
\(K_0\) or \([\hat X,\Phi]\) with \(H_D\) / \(U_{\mathrm{ent}}\), appH
L1757-1764) remains open; Problem A remains OPEN.

## Special instructions for the gatekeeper

- **Scope limits (must not be over-read).** The no-preference conclusion (claim
  4) is exact **only** for functionals of the recorded multiplicity-space data
  (measure, flow multipliers, family, lifted family, recorded witnesses) at the
  rank-4 recorded background with the recorded transport \(\mathcal Y\). Do not
  assert it as excluding selection by H-factor / transport-orientation data,
  state data, interacting actions, regulated traces, higher-degree symbols, the
  full (non-multiplication) family, or the \(H_D\)/\(U_{\mathrm{ent}}\)
  identification — the payload closer disclaims all of these. Do not present the
  bounded no-go as closing the weight-flow direction beyond its hypotheses; it
  forks to ranked avenue 1.
- **a.e. / measurable reading.** The candidate-set reduction consumes the
  lifted-subgroup classification at appH L1695/L1698 in its measurable/a.e.
  reading (item-196 note: the pointwise reading is false). Check that the
  payload's "generator proportional to \(\mathsf L_{\mathrm P}\)" is not read as
  a pointwise-uniqueness claim.
- **Re-check the corrected involution algebra.** \(\mathsf J\mathsf M_f\mathsf J=\mathsf M_{\overline{f\circ\mathrm{inv}}}\);
  for odd \(\mathsf L_{\mathrm P}\) the involution **commutes** with the flow
  (it does **not** invert it). The verifier teeth B2c (even generator inverts)
  and B2b (\(\neq\mathsf M^{-1}\)) guard this. An earlier session's opposite
  claim was an error, now corrected (Decisions Taken D4). Re-derive independently.
- **Anchor / splice.** Insert-only before the **two-line** anchor; the
  heading-only `\paragraph{Missing step.}` occurs 9 times and is never the
  anchor. PRE pin `ae99840c...`/1,197,553 B was verified fail-closed against
  live bytes this session. POST `3a17db31...`/1,201,093 B; insert-only proved by
  the slice check POST minus INS == PRE byte-exact.
- **No closure.** Input (a) is not derived; Problem A remains OPEN; no label is
  changed; spacetime remains emergent (matrix fluctuations and the
  multiplicity-space family; no fundamental metric introduced).
- **If integrated:** ORDINAL 123; protocol-3(a) FULL SCAN DUE (split-pass per
  the frontier cadence note); protocol-3(c) does **not** fire (insert-only
  proven byte-exact; zero Status / CRITICAL PATH / PROGRAMME CONDITIONAL tokens
  on the edit; no definition / assumption / scope / status-passage change).
- **Page count / margin.** Certificate: 535 pages (baseline unchanged), 0
  Overfull \hbox. If the tree has moved since this run, re-run the reproduction
  pack; the PRE pin will fail closed rather than splice stale bytes.
- **Re-verify, do not trust:** the five unique probes and the closer count (19)
  in `cert199_r1_output.txt`; the nine content pins and their teeth in
  `make199_r1.py`; the a.e.-reading caveat above.