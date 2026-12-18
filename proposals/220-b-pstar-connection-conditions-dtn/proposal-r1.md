# Proposal 220-b-pstar-connection-conditions-dtn, round 1

Edge: `B.nonblock-h2-pstar-recompute-connection-conditions-dtn` (Problem B, chain-3 head).
Work date 2026-12-15. Branch `local/gpu` (checked out; no git write commands run).

## Result

The connection-sector first-order invariance conditions and the Dirichlet-to-Neumann (DtN)
comparison are recomputed with the pairing \(P_\ast\) in place of \(P\), using only recorded
inputs. Two exact results:

1. **Conditions (exact, symbolic).** The action-level invariance law for the connection coupling
   \(N^c_{\ nm}=\bar\Theta^{ab}\partial_a\,\delta\Theta^{nm}\) under the pairing
   \((\sigma,L)\) is
   \[
   N^c_{\ n'm'}(y)=P_c\,L_{n'}L_{m'}\,N^c_{\ n'm'}(\sigma y),
   \]
   where \(P_c=\operatorname{diag}(1,-1,1,1)_c\) is the **chart Jacobian** acting on the derivative
   slot \(c\) and \(L\) is the **fluctuation index map** acting on the two \(\delta\Theta\) slots
   \(n',m'\). For \(L=P\) this reproduces exactly the recorded item-144 \(P\)-conditions (control
   C1/C3: identical extracted condition set). For \(L=L_\ast=\operatorname{diag}(-1,1,1,1)\) the
   \(P_\ast\)-condition on a component pair \((n,m)\) differs from the \(P\)-condition by
   \(P_c(P_nP_m-L_{\ast n}L_{\ast m})N^c_{\ nm}(\sigma y)\), whose factor \(P_nP_m-L_{\ast n}
   L_{\ast m}\) vanishes on block components \((n,m\in\{0,1\}\) or both in \(\{2,3\})\) and equals
   \(\pm2\) on mixed components. So the \(P_\ast\)-coupling conditions coincide with the
   \(P\)-conditions on block components and are sign-reversed on mixed components. The two metric
   PDEs are **pairing-independent** (the scalar coefficient \(G^{1\,ab}\) carries no fluctuation
   index, so the pairing acts on it only through the chart reflection). The constant relative
   rescaling of the two blocks satisfies \(\delta\rho=0\) and the full \(P\)- and \(P_\ast\)-systems;
   the recorded "simplest metric-only" direction satisfies \(\delta\rho=0\) and the metric system but
   violates the coupling system for both \(P\) and \(P_\ast\).

2. **DtN comparison (exact, sampled).** Extending item 146's machinery with the \(P_\ast\) flip
   factor \(L_{\ast m}L_{\ast n}\): the constant relative rescaling has \(Q_+=Q_-\circ P\) **and**
   \(Q_+=Q_-\circ P_\ast\) and \(Q_+=Q_-\) (for \(c=-2,1\)); the simplest metric-only direction has
   \(Q_+\neq Q_-\circ P\) and \(Q_+\neq Q_\ast\circ Q_-\) (i.e. \(D_{OS^\ast}\neq0\)) but
   \(Q_+=Q_-\). This fills the gap recorded at appH L2715 ("the comparison for the pairing
   \(P_\ast\) ... is not made here").

**Not established (remaining open step).** Whether the \(P_\ast\)-system forces \(\mathrm d\varpi\)
constant — the \(P_\ast\)-analogue of the recorded \(P\)-uniqueness consequence at appH L2706. The
recompute supplies the \(P_\ast\)-conditions and confirms the constant relative rescaling is
\(P_\ast\)-invariant, but the full solution space of the \(P_\ast\)-system is not determined here.

**No label changes.** Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

- **Problem:** B (replica Ward identity / fixed-volume tensor-block stationarity).
- **Current status (problem-ledger appendix, appH L2203-2205):** `Status: OPEN. Priority: CRITICAL
  PATH. Completion: PROGRAMME CONDITIONAL.` Re-verified at the PRE pin.
- **Original target:** derive from the microscopic dynamics the entanglement-stationarity condition
  \(\delta S_D=0\) for the allowed fixed-volume variations and establish the area contribution and
  its relation to the emergent metric (appH L2225-2234).
- **This edge's target (frontier record):** recompute the connection-sector conditions (appH
  L2702-2706) and the DtN comparison (appH L2715) with \(P_\ast\) in place of \(P\), recorded inputs
  only; state input (I) as a hypothesis; do not re-enter the item-217 class (P) or the item-218
  Lemma O exact no-go.
- **Dependencies:** item 144 (the \(P\)-conditions), item 146 (the DtN machinery), item 218 (Lemma G
  / the \(P_\ast\) index map and input (I)), item 219 (the re-tiering of L2715/L2721).
- **Classification of this package:** PROGRAMME-CONDITIONAL scoped derivation. It does not close
  Problem B; it derives the \(P_\ast\)-recompute of two recorded steps and bounds what remains.

## Source reading

**digest + targeted reads.** Digest status: the working tree is permanently dirty, so
`make_digest --check` is not treated as evidence of freshness; the PRE pin below was re-verified by
hash. Files read in full or in the targeted ranges bearing on every claim:

- `chapters/appH-microscopic-proofs.tex` L2199-2307 (Problem B ledger + the Poisson-limit operator
  paragraphs), L2690-2734 (the rotation-covariant-directions paragraph with the conditions
  L2702-2706, the DtN paragraph L2712-2723 with the \(P_\ast\) gap at L2715, the area-response
  paragraph), and the item-216/217/218 region L2906-2961 (read in the prior round; re-relied on for
  the \(P_\ast\) definition and Lemma G).
- `chapters/ch17-agenda.tex` L650-689 (critical-path order; Problem B at item 5).
- `reports/ledger.md` blocks ## 215-219 (item 218 M3/PRIOR-CLAIM-ERROR record; item 219 re-tiering
  with PRE/POST pins).
- `reports/graph/frontier.yaml` (the edge record, rank 7, chain-3 head).
- `reports/sme-scout-20261214-0446.md` (scout routes; see Research and reasoning).
- `proposals/144-b-nonblock-theta-deltarho0/sym_nonblock_r2.py` (the recorded \(P\)-condition
  machinery; pinned).
- `proposals/146-b-h4-psi-dtn/dtn_r1.py` and `proposal-r1.md` (the DtN machinery; pinned).
- `proposals/218-b-halfspace-conjugation/review-r2.md` (the open-avenue list and the scope of what
  is established).

No file was unreadable. No full scan is claimed.

## Research and reasoning

### Setting (recorded, appH L2690-2699)

Poisson limit, Gaussian order, \(n_D=0\), \(\alpha=1\), constant block
\(\bar\Theta\) (\(\bar\Theta^{12}=\theta_1,\ \bar\Theta^{34}=\theta_2\)),
\(\omega=\bar\omega+\varepsilon\,\mathrm d\varpi\), \(\varpi\) rotation invariant,
\(\varpi=A(x^1\mathrm dx^2-x^2\mathrm dx^1)+C(x^1\mathrm dx^1+x^2\mathrm dx^2)+B_\beta\,\mathrm
dx^\beta\) with \(A,C,B_\beta\) smooth in \((S=r^2,x^3,x^4)\). First order in \(\varepsilon\).

### The pairings (recorded, appH L2944; item 218 Lemma G)

All three pairings act on the chart by \(\sigma:x\mapsto(x^1,-x^2,x^3,x^4)\) (Jacobian
\(P=\operatorname{diag}(1,-1,1,1)\)) and on the fluctuations by
\(a^\mu(x)\mapsto L^\mu{}_\nu a^\nu(\sigma x)\): \(P:L=P\); \(P_\ast:L=L_\ast=\operatorname{diag}(-1,
1,1,1)\); chart alone \(L=1\). **Only the fluctuation index map \(L\) changes between the three; the
chart reflection is common.** This is the structural fact the recompute turns on.

### The action-level invariance law (derived)

The first-order connection term is
\(S_1=\int\rho\,\tfrac{c}{2}\,N^b_{\ nm}\,a^n\partial_b a^m\) with
\(N^b_{\ nm}=\bar\Theta^{ab}\partial_a\delta\Theta^{nm}\) (the first-order change of the background
coupling \(\Theta^{ab}\partial_a\Theta^{nm}\); the \(\partial_a\bar\Theta\) piece vanishes for the
constant block). Under \(a\mapsto L\,a\circ\sigma\) with \(\rho\) invariant and the background held
fixed (the connection operator in background gauge), changing variables \(y=\sigma x\) gives the
invariance law
\[
N^c_{\ n'm'}(y)=\bar P^c{}_b\,L^n{}_{n'}L^m{}_{m'}\,N^b_{\ nm}(\sigma y)
\quad\Longleftrightarrow\quad
N^c_{\ n'm'}(y)=P_c\,L_{n'}L_{m'}\,N^c_{\ n'm'}(\sigma y)
\]
for diagonal \(P,L\). The derivative slot \(c\) of \(N\) is a **chart** index (it is the slot of
\(\bar\Theta\) contracted with \(\partial_a\)), so it transforms by the chart Jacobian \(P\); the
\(\delta\Theta\) slots \(n',m'\) are the **fluctuation** indices, so they transform by the index map
\(L\). For \(P\) the two coincide (\(L=P\)); for \(P_\ast\) they do not. This chart-reflection /
fibre-map separation is the content of the recompute and was the source of the initial component
mismatches (all resolved as implementation bugs, not framework failures — see Decisions Taken).

### Control: the law reproduces the recorded \(P\)-conditions

With \(L=P\) the extracted condition set (coefficients in \(x^1,x^2\) monomials) is **identical** to
item 144's `img()`-based \(P\)-image comparison (C1: symmetric difference 0, 22 generating
functions). It contains the recorded \(P\)-conditions: the two metric PDEs
\(\theta_1\partial_3A+\theta_2(2\partial_sB_4-\partial_4C)=0\),
\(\theta_1\partial_4A-\theta_2(2\partial_sB_3-\partial_3C)=0\) (C3 metric) and the coupling
conditions \(\partial_3A=\partial_4A=0\), \(\partial_s(\partial_3B_4-\partial_4B_3)=0\) (C3
coupling). Note the component expressions of the two frameworks differ by the
\(D_x\)-vs-reflection non-commutation on the \(x^2\)-slot (the \(2x_2\partial_S\) term), but the
solution content is identical; this is recorded so the gatekeeper does not read it as a discrepancy.

### The \(P_\ast\)-recompute (derived)

For \(L=L_\ast\): \(d_{P_\ast}-d_P=P_c(P_nP_m-L_{\ast n}L_{\ast m})N^c_{\ nm}(\sigma y)\) (C4
structural, exact). \(P_nP_m-L_{\ast n}L_{\ast m}=0\) on block components and \(=\pm2\) on mixed
components (sign \(=2P_{\text{idx in }\{0,1\}}\)). The \(P_\ast\)-coupling generating functions
(C4 print, \(\theta=(1,3)\)) additionally contain \(\partial_3^2A,\ \partial_4^2A,\ \partial_3
\partial_4A\) and \(\partial_sB_3,\ \partial_sB_4,\ \partial_3C,\ \partial_4C\)-type combinations
absent from the \(P\)-set, because the mixed-component sign reversal changes the invariance
condition rather than merely adding to it.

### The metric conditions are pairing-independent (derived)

The scalar/ghost first-order coefficient \(G^{1\,ab}=\bar\Theta^{\mu a}\delta\Theta^{\mu b}+(a\leftrightarrow
b)\) carries chart indices only (appH L2690, L2954: scalars/ghosts carry no block index). The
pairing acts on it through the chart reflection alone, \(G^{1\,ab}(x)=P_aP_b\,G^{1\,ab}(\sigma x)\),
for every pairing. So the two metric PDEs are unchanged under \(P\mapsto P_\ast\) (C2).

### The DtN recompute (derived, sampled)

Item 146's normal form \(\delta Q(f,g)=\int dk\,\hat f(k)_m\sum_\beta C_\beta^{mn}(k)
(\partial^\beta\hat g_n)(-k)\) is reused verbatim (pinned script). The only change is the reflection
in the comparison: item 146 used the OS flip \(P_mP_n\); here the \(P_\ast\) comparison uses the flip
\(L_{\ast m}L_{\ast n}\). Results (E0-E2, \(c=-2,1\), points \((4,1,0),(7,2,2)\) for \((\theta_1,
\theta_2)=(1,3)\) and \((1,2,2),(2,3,6)\) for \((1,1)\)):

- zeroth order: \(Q_+=Q_-\circ P=Q_-\circ P_\ast=Q_-\) (the zeroth-order kernel is diagonal with
  equal entries, invariant under both index maps);
- constant relative rescaling: \(D_{OS}=0\) (control, item 146 D3) **and** \(D_{OS^\ast}=0\) and
  \(D_{\text{plain}}=0\);
- simplest metric-only direction: \(D_{OS}\neq0\) and \(D_{\text{plain}}=0\) (control, item 146 D3),
  and \(D_{OS^\ast}\neq0\) (e.g. entry \(((0,0,0),0,2)=4i/5\) at \(c=-2\), \(-2i/5\) at \(c=1\) for
  \((1,3)\)).

### Input (I) — stated as a hypothesis

The recompute computes the first-order invariance conditions and DtN comparison **for the pairing
\(P_\ast\)** as a mathematical object. It does **not** require input (I). The *interpretation* — that
\(P_\ast\) is the conjugate of the half-space state, i.e. that \(\rho_D\) with \(P_\ast\) is the
reduced density matrix for the whole content in the doubled-integral sense — is the Osterwalder-
Schrader reconstruction hypothesis (I) of item 218. Per the gatekeeper advisories, (I) is stated
explicitly as a hypothesis in the proposed payload and is **not** used to derive anything here. The
payload concludes no more than the computed conditions/comparison support.

### Literature / scout routes

The latest scout report (`reports/sme-scout-20261214-0446.md`) was read. None of its routes supplies
derivation-grade input for this recompute: Route 1 (polyhomogeneous expansions) presumes a locality
assumption outside the recorded class and targets a different edge; Route 2 (Dirac bookkeeping) is
item-217 territory; Route 6 (OS reconstruction) appears as a snippet and was not independently
verified. **No scout route was used.** No external citation is introduced; every input is a recorded
repository object (items 144, 146, 218, 219) or the manuscript passages above.

### Comparison with the original target

The original Problem B target (\(\delta S_D=0\) from microscopic dynamics + the area contribution) is
**not** addressed or closed by this package. This package derives the \(P_\ast\)-recompute of two
recorded sub-steps (the connection-sector conditions and the DtN comparison) and bounds the remaining
open step (the \(P_\ast\)-uniqueness consequence). It is a scoped positive derivation, not closure.

## Claim classification

| Statement | Class |
|---|---|
| Action-level invariance law \(N^c=P_cL_{n'}L_{m'}N^c(\sigma y)\) (chart Jacobian on \(c\), index map on \(n',m'\)) | established derivation (C1/C3 control) |
| \(L=P\) reproduces the recorded item-144 \(P\)-conditions (identical condition set) | established (C1, C3) |
| \(P_\ast\)-coupling conditions = \(P\)-conditions on block components, sign-reversed on mixed | established (C4 structural, exact) |
| Two metric PDEs pairing-independent | established (C2, structural) |
| Constant relative rescaling satisfies \(\delta\rho=0\) and the \(P\)- and \(P_\ast\)-systems | established (C5 teeth) |
| Simplest metric-only direction violates the coupling system for \(P\) and \(P_\ast\) | established (C5 teeth) |
| DtN: constant rescaling \(Q_+=Q_-\circ P=Q_-\circ P_\ast=Q_-\); simplest \(D_{OS^\ast}\neq0\), \(D_{\text{plain}}=0\) | established (E0-E2, exact at sampled points/directions) |
| \(P_\ast\) selects the conjugate of the half-space state / \(\rho_D\) with \(P_\ast\) is the reduced density matrix | **input (I), hypothesis** (item 218); not used to derive anything here |
| The \(P_\ast\)-system forces \(\mathrm d\varpi\) constant (\(P_\ast\)-uniqueness) | **unresolved** (remaining open step) |
| Fixed-volume stationarity \(\delta S_D=0\); area term; Assumption ass:EE | unresolved (Problem B target; not touched) |

## Proposed changes

One insert-only conditional paragraph in `chapters/appH-microscopic-proofs.tex`, placed immediately
before the unique anchor

> `\paragraph{Order \(\LUV^2\): locality of the coupling on the replica cover and the Gauss-law edge sector of the connection sector (conditional; not closure).}`

(appH L2725; verified to occur exactly once). This is directly after the DtN paragraph that ends at
L2723 with `Problem~B remains open and PROGRAMME CONDITIONAL.`, and it fills the gap recorded at
L2715 (`the comparison for the pairing \(P_\ast\) ... is not made here.`). No existing sentence is
removed or replaced. The paragraph closes with one scoped status sentence and uses no process
language.

**DRAFT payload (not for integration until a normal proposal round and a gatekeeper ACCEPT):**

```latex
\paragraph{The pairing \(P_\ast\) in the connection-sector conditions and the Dirichlet-to-Neumann comparison (conditional; not closure).}
Keep the setting of the paragraphs on the rotation-covariant directions with \(\delta\rho=0\) and on the Dirichlet-to-Neumann data: the Poisson limit, the Gaussian order, \(n_D=0\), \(\alpha=1\), first order in \(\varepsilon\) about the constant block \(\bar\Theta\), and the rotation-invariant \(\varpi\). The pairing \(P_\ast\) acts on the chart by \(x^2\mapsto-x^2\), as \(P\) does, and on the fluctuations by the index map \(L_\ast=\operatorname{diag}(-1,1,1,1)\) in place of \(P\). The first-order invariance of the connection coupling \(N^c_{\ nm}=\bar\Theta^{ab}\partial_a\delta\Theta^{nm}\) is the action-level law
\[
  N^c_{\ n'm'}(y)=P_c\,L_{n'}L_{m'}\,N^c_{\ n'm'}(\sigma y),
\]
in which the chart Jacobian \(P_c\) acts on the derivative slot \(c\) and the index map \(L\) on the two \(\delta\Theta\) slots. For \(L=P\) this is the comparison of the paragraph on the rotation-covariant directions; for \(L=L_\ast\) the condition on a component pair \((n,m)\) carries the factor \(P_nP_m-L_{\ast n}L_{\ast m}\), which vanishes when \(n,m\) lie in the same block and equals \(\pm2\) otherwise. The \(P_\ast\) coupling conditions therefore coincide with the \(P\) conditions on block components and are sign-reversed on mixed components, while the two metric conditions are unchanged, since \(G^{1\,ab}\) carries no fluctuation index and transforms by the chart reflection alone. The constant relative rescaling of the two blocks satisfies the \(P_\ast\) system and has \(Q_+=Q_-\circ P_\ast\); the simplest metric-only direction of the Dirichlet-to-Neumann paragraph violates the \(P_\ast\) coupling and has \(Q_+\neq Q_-\circ P_\ast\). These computations take as hypothesis the selection of \(P_\ast\) as the conjugate of the half-space state by the Osterwalder-Schrader reconstruction; they do not establish that reconstruction, do not determine the full solution space of the \(P_\ast\) system, in particular not whether \(\mathrm d\varpi\) is forced constant, and do not treat second order, Dirac fields, edge modes or the measure of the matrix integral. Problem~B remains open and PROGRAMME CONDITIONAL.
```

**Edit table.**

| Field | Value |
|---|---|
| File | `chapters/appH-microscopic-proofs.tex` |
| Operation | insert-only (splice before anchor) |
| Anchor | `\paragraph{Order \(\LUV^2\): locality of the coupling on the replica cover and the Gauss-law edge sector of the connection sector (conditional; not closure).}` (count = 1, verified) |
| Insertion point | after appH L2723 (`...Problem~B remains open and PROGRAMME CONDITIONAL.`), before the anchor |
| Kept | every existing sentence; the L2715 gap sentence is **not** edited (the new paragraph supplies the comparison it defers) |
| Status sentence | one, at the end: `Problem~B remains open and PROGRAMME CONDITIONAL.` |
| Label changes | none |
| PRE pin | sha1 `c3c1be54ee170af1ac6170a4666a02143a440f48`, 1335270 B, 6721 CRLF lines (re-verified) |
| POST pin | sha1 `3f7c099ffbae130675450651a73239d2b54e95ff`, 1337535 B (delta +2265 = payload) |
| Payload source | `payload_src_r1.tex` (authoritative insertion text; identical to the DRAFT block above) |
| Generator | `splice220_r1.py` (payload_kit splice_before; guards CLEAN, 22 positive controls fired) -> `appH-spliced-r1.tex`, `splice-r1.txt` |
| Pin test | `test_pins_r1.py` -> PINS220 PASS |
| Compile cert | `cert220_r1.py <scratch-outside-repo>` -> CERT220 PASS (0 overfull hbox >2pt, 0 undefined refs, 571 pages, 7/7 probes) |

**Stale passages elsewhere.** None. The new paragraph is additive; the L2715 clause
`the comparison for the pairing \(P_\ast\) ... is not made here` remains true as a statement about
that paragraph (the comparison is made in the new paragraph, not in L2715), so no replacement is
required. If the gatekeeper prefers, the clause could be narrowed, but that would be a replacement of
existing text and is **not** proposed.

## Verification scripts

All under `proposals/220-b-pstar-connection-conditions-dtn/`. Sympy, exact arithmetic. Run from the
repo root.

| Script | Checks | Output file |
|---|---|---|
| `pstar_conditions.py` | C0 block-class control; C1 direct law = item-144 condition set; C2 metric L-independence; C3 \(P\) reproduces recorded conditions; C4 \(P_\ast\)-conditions + structural relation; C5 teeth | `pstar_conditions_output.txt` |
| `pstar_dtn.py` | E0 zeroth order both index maps; E1 constant rescaling \(D_{OS}=D_{OS^\ast}=D_{\text{plain}}=0\); E2 simplest direction \(D_{OS}\neq0\), \(D_{\text{plain}}=0\), \(D_{OS^\ast}\neq0\) | `pstar_dtn_output.txt` |
| `splice220_r1.py` | insert-only splice before the L2725 anchor; guards + 22 positive controls; POST accounting | `splice220_r1-output.txt`, `splice-r1.txt`, `appH-spliced-r1.tex` |
| `test_pins_r1.py` | PRE/POST pins, byte accounting, anchor/payload counts, CRLF, status-sentence count | `test_pins_r1-output.txt` |
| `cert220_r1.py` | out-of-repo pdflatex of the spliced appH; 7 new-wording probes + present-control + absent-probes | `cert220_r1-output.txt` |

**Reproduction pack.**

```
# conditions (expected: final line "ALL PASS"; C1/C3 reproduce the recorded P-conditions;
#  C4 prints the P_* generating functions; C5 teeth all PASS)
python proposals/220-b-pstar-connection-conditions-dtn/pstar_conditions.py
# invariant outputs to confirm:
#   PASS C1 ... SAME extracted condition set
#   PASS C3 L=Pbar: ... metric conditions ... / coupling conditions contain d3 A = 0, d4 A = 0, dS(curl_par B) = 0
#   PASS C4 structural: ... zero on block components ... nonzero (sign flip) on mixed components
#   final line: ALL PASS

# DtN (expected: final line "ALL PASS"; summary (OS-zero, OS*-zero, plain-zero)):
python proposals/220-b-pstar-connection-conditions-dtn/pstar_dtn.py
#   (1,3,'constant rescaling (full P)') (True, True, True)
#   (1,3,'simplest metric-only')        (False, False, True)
#   (1,1,'constant rescaling (full P)') (True, True, True)
#   (1,1,'simplest metric-only')        (False, False, True)
#   final line: ALL PASS

# pins (expected values):
sha1sum proposals/146-b-h4-psi-dtn/dtn_r1.py            # 0dfd521dd044dc23f9da23917962dba0ecb8735d
sha1sum proposals/144-b-nonblock-theta-deltarho0/sym_nonblock_r2.py  # dd14b450c2c0f46d25fa574d9f9dfd9ffe71e124
sha1sum chapters/appH-microscopic-proofs.tex            # c3c1be54ee170af1ac6170a4666a02143a440f48
```

The `pstar_dtn.py` script reuses item 146's `normal_form` verbatim (pinned above); the only functional
change is `diff_forms_flip`, which parametrises the flip vector (`P4` for the \(P\) OS comparison,
`L4` for the \(P_\ast\) comparison, `None` for plain).

## Decisions Taken

1. **Object of the recompute: the direct (fixed-background) action-level law, not item 144's
   reflected-background image.** Both give the identical \(P\)-condition set (C1), but the direct law
   is parametrised by \(L\) and therefore extends cleanly to \(P_\ast\); item 144's `img(M,R)`
   conflates the index map with the coordinate reflection when \(R\neq P\) (for \(P_\ast\),
   \(R=L_\ast\) but the chart reflection is \(P\)), so it does not extend without re-derivation.
   Rejected alternative: extending `img()` to \(P_\ast\) — would require separating the chart
   reflection from the index map, which the direct law already does.
2. **Chart-reflection / fibre-map separation: derivative slot \(c\) by the Jacobian \(P\), the two
   \(\delta\Theta\) slots by the index map \(L\).** This is forced by the tensor structure of \(N\)
   (the \(c\)-slot is the \(\bar\Theta\)-slot contracted with \(\partial_a\), a chart index). It was
   the source of an initial false "structural relation" failure (the check wrongly put \(L_\ast\) on
   the \(c\)-slot); corrected and recorded. Rejected alternative: putting \(L\) on all three slots —
   that would make the metric condition \(L\)-dependent, contradicting the chart-tensor structure.
3. **C1 compares extracted condition sets, not component expressions.** The two frameworks' component
   expressions differ by the \(D_x\)-vs-reflection non-commutation on the \(x^2\)-slot; their solution
   content is identical. Comparing sets is the faithful control. Rejected: forcing component-wise
   equality (false and not meaningful).
4. **C3 verified at numeric \(\theta=(1,3)\)** (matching item 144's verification), not symbolic
   \(\theta\); the symbolic run made the `contains` factor test fail for bookkeeping reasons, not
   mathematics. The recorded conditions are \(\theta\)-dependent; the numeric control is the same one
   item 144 used.
5. **Input (I) stated as a hypothesis, never used to derive.** Per the item-218 r1 failure mode (M3
   flag), the payload states (I) explicitly and concludes only the computed conditions/comparison.
6. **Payload placement: before the unique L2725 anchor** (after the DtN paragraph), not in the ledger
   label block (L2199-2234). The result is a derivation result filling the L2715 gap; the ledger block
   records status, which is unchanged. Rejected: inserting in the ledger block (would separate the
   result from the DtN paragraph it completes).

## Milestone assessment

**Routine.** No MILESTONE.md trigger fires. This is a scoped positive derivation of two recorded
sub-steps; it does not close a critical-path problem, does not derive a missing step of the original
Problem B target, and introduces no new core structure. Problem B remains OPEN.

## Status-label recommendation

Current critical-path list re-derived from ch17-agenda L650-689 and the problem-ledger appendix:
A, B, C, D1, E, F, G-derived, N. **Affected labels: none.** Problem B stays
OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label edit is made or recommended.

## Author decision needed

**None.** The package stays within the recorded core; no structural change, no scope change, no label
change. Input (I) is stated as a hypothesis, not asserted.

## Remaining open step

To advance toward the recorded \(P\)-uniqueness consequence (appH L2706) for \(P_\ast\): determine
the **full solution space of the \(P_\ast\)-system** (\(\delta\rho=0\) + the two metric PDEs + the
\(P_\ast\)-coupling conditions) and decide whether it forces \(\mathrm d\varpi\) constant, i.e.
whether the constant relative rescaling is the unique first-order direction with \(\delta\rho=0\) for
which the scalar, connection and ghost operators are all \(P_\ast\)-invariant. The recompute supplies
the \(P_\ast\)-coupling generating functions (C4) and confirms the constant rescaling is a solution.
The P_*-system is linear in the jet variables, like the P-system: \(N=\bar\Theta\,\partial\,\delta\Theta\) with \(\delta\Theta=-\bar\Theta\,\mathrm d\varpi\,\bar\Theta\) is linear in the second jets of \(\varpi\), and the coupling residuals, the two metric PDEs and \(\delta\rho=0\) are all linear differential conditions on \(A,C,B_3,B_4\). The obstruction to transferring the recorded \(P\)-uniqueness consequence is therefore not nonlinearity but that the \(P_*\)-coupling conditions are different equations (sign-reversed on mixed components), so the recorded implication chain does not apply; the solution space of the linear \(P_*\)-system must be computed. A jet-space (or polynomial-profile with degree control) linear analysis of the \(P_*\)-system is the next step. This is gated on nothing upstream; it is
a direct continuation of this edge.

## Special instructions for the gatekeeper

- **Scope limits.** The package derives the \(P_\ast\)-recompute of the connection-sector conditions
  and the DtN comparison. It does **not** assert: that the \(P_\ast\)-system forces \(\mathrm
d\varpi\) constant (unresolved); input (I) (hypothesis only); closure of Problem B; any label change;
  any result for the emergent metric, the area term, or ass:EE.
- **Do not re-enter** the item-217 class (P) no-go or the item-218 Lemma O exact no-go; this package
  does not.
- **Re-check:** (i) the chart-reflection / fibre-map separation in the invariance law (the \(c\)-slot
  by the Jacobian, the \(n',m'\)-slots by \(L\)) — this is the load-bearing structural claim and the
  site of the earlier bug; (ii) that C1's set-equality control genuinely reproduces the recorded
  \(P\)-conditions (not just "contains" them); (iii) that the DtN flip for \(P_\ast\) is \(L_{\ast
  m}L_{\ast n}\) and that the chart reflection (tau=\(\pm1\)) is unchanged; (iv) the pins above;
  (v) that the payload states input (I) as a hypothesis and concludes no more.
- **Parameter coverage:** the DtN results are at the sampled points/directions of item 146 (two
  \((\theta_1,\theta_2)\), two data points each, \(c=-2,1\)); they are exact at those samples, not a
  general theorem. The conditions results are symbolic in \(A,C,B_3,B_4\) (general functions) and
  numeric in \(\theta=(1,3)\) for the C3 control and C4 print.
- **The C1 component-expression caveat** (the \(D_x\)-vs-reflection non-commutation) is real and is
  why C1 compares sets; it is not a discrepancy in the solution content.