# Proposal 192-a-rank4-fluct-noninvariant-regulated-trace, round 1

## Result

A bounded negative with a structural dividend on the regulated-trace route for the rank-4
fluctuation space.

**The negative (exact hypothesis class stated below).** On the rank-4 background with the
recorded tensor realization, a regulated trace on the Hermitian Hilbert--Schmidt fluctuations
— a linear functional \(\mathsf a\mapsto\operatorname{Tr}(\Lambda\mathsf a)\) with \(\Lambda\)
fixed such that \(\Lambda\mathsf a\) is trace class for every Hermitian Hilbert--Schmidt
fluctuation — is invariant under the complex-structure family
\(\{\mathcal Y(1\otimes\mathsf V)\mathcal Y^*\}\) **if and only if** the kernel \(\Lambda\)
commutes with the family (cyclicity plus self-duality of the fluctuations under the trace
pairing). Every kernel built from the recorded operators acts on the \(\mathcal H\) factor
alone and therefore commutes with the family: **every recorded-data regulated trace is
family-invariant**. The ordinary traces are the identity-kernel case — invariant by cyclicity
but not trace class — which is exactly why they diverge. The divergence is located exactly in
the multiplicity factor: the regulated trace of a transferred operator with a recorded-form
kernel factors as \(\operatorname{Tr}(gA)\dim\mathfrak K\), and the product is not trace class
whenever \(gA\) is nonzero because \(\dim\mathfrak K=\infty\); no kernel acting on the
\(\mathcal H\) factor alone tames it. The recorded multiplicity-factor structures do not
supply a finite breaking regulator: the conjugation is antiunitary, the projection onto
\(\mathfrak K_>\) has infinite trace, and the vector \(\mathsf e\) is not selected. A finite
family-breaking regulated trace is therefore definable **only by importing a multiplicity
regulator** — a finite-rank projection, a trace-class density or a vector state, all three
exhibited explicitly — none of which is determined by the recorded data. The imported
regulator carries the breaking: the functional is invariant exactly on the stabilizer of the
regulator, and the recorded selection runs through the flow, whose positive spectral subspace
is \(\mathfrak K_>\) and which is itself a family member; a regulated trace therefore either
commutes with the flow, leaving the selection to the symmetry input, or breaks the flow, in
which case it is not invariant under the symmetry that fixes the background and its breaking
pattern is a property of the imported regulator, not of the matrix theory. **No regulated
trace derives the selection of a complex-structure-family member; the route trades the
symmetry input for a regulator input.**

**The structural dividend (derivation-grade sub-lemma).** The cyclicity criterion converts the
selection question from an analysis-of-traces question into an exact algebraic commutation
condition \(\mathsf U_{\mathsf V}^*\Lambda\,\mathsf U_{\mathsf V}=\Lambda\), verified
symbolically and in an exact finite tensor model with mutation controls (24 checks, 13
controls, 0 failures). This criterion is the object the stabilizer-symmetry derivation
(review-191-r2 avenue (2)) consumes: any derived symmetry statement must specify whether its
datum commutes with the family (criterion applies, no selection) or breaks it (breaking-pattern
analysis as above).

**Rule-2a honesty statement.** The headline extends the accepted item-191 bounded no-go to a
wider class (regulated traces, not only weights/measures/functionals of the recorded data).
Per the derivation-first directive of 2026-11-20 this is deprioritized relative to
positive-aimed avenues and may be filtered. It is submitted because it discharges every
obligation of the dispatched frontier edge (definition with the non-conjugation-invariance
criterion stated; non-existence of a recorded-data version; the selection answer; the
item-155 measure-class escape; the honest hypothesis class), and because the criterion is
positive derivation-grade data for the next avenue rather than a sharpening of a no-data
statistic.

## Target and status

- **Frontier edge:** `A.map.rank4-fluct-noninvariant-regulated-trace` (rank 3, chain-4 HEAD,
  dispatch order post-115), `reports/graph/frontier.yaml` L1884-1901 (re-read live this
  round). Minted from review-191-r2 ranked avenue (1).
- **Edge obligations (verbatim, L1899):** "define the regulated trace with its
  non-conjugation-invariance stated, or prove its non-existence; state whether the resulting
  functional selects a member of {Y(1 (x) V)Y*}; state why it escapes the item-155
  measure-triple class; a negative is reported honestly with its hypothesis class (rule 6)."
  Plus the prohibition: "Do NOT bundle the consistency-check object, o, the vacuum, the
  dictionary assumption, the interacting action or higher-degree symbols."
- **Problem A (the target's problem):** Status: OPEN. Priority: CRITICAL PATH for the
  matrix-derived label. Completion: PROGRAMME CONDITIONAL (live appH L15-20, re-read this
  round). The general matrix-to-modular map remains unproved.
- **Original target of this edge:** the selection of \(\mathsf j_{\mathrm P}\) currently rests
  on symmetry input (a) ("a symmetry of the action that fixes the background", appH L1374 via
  the integrated item-191 paragraph L1607); the edge asks whether a non-conjugation-invariant
  regulated trace can replace or elevate that input.
- **Dependencies:** item-191 (integrated, appH L1605-1617: the C2/C3 degeneracy and the
  trace divergence); item-155 measure class (appH L376-399); the Missing step (appH
  L1619-1626). PROGRAMME-CONDITIONAL.
- **Ch17 gating (live, L671-676):** "A derivation of B or F that still invokes
  Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is." This package changes no
  gating relation.

## Source reading

**Digest + targeted reads** (not a full scan). The digest entry for
`chapters/appH-microscopic-proofs.tex` is stale: its recorded hash `6a288923d5d1` matches no
normalization of the live bytes (raw `068856a96b40…`, LF-normalized `572016af75dd…`), the same
stale condition recorded in item 191's reviews. Neutralised by re-hashing every pin live and
reading every relied-upon passage from the live tree.

Read in full this round (live tree, hashes re-verified):
- appH L13-20 (Problem A ledger label), L376-399 (matrix-measure bounded class), L1323-1394
  (quadratic fluctuations: family L1374, flow L1363, \(\mathfrak K_>\) L1367-1369,
  \(\mathsf e\) not selected L1393), L1498-1521 (two traces, Tr_HS factorization L1502-1506),
  L1523-1547 (factorwise calculus, \(M_g\) bounded negative L1544), L1562-1569 (lifting rule),
  L1600-1626 (item-191 payload L1605-1617; Missing step L1619-1626 with the two-line anchor);
- `chapters/ch17-agenda.tex` L665-756 (sequence, gating L671-676, completion criterion
  L693-756);
- `reports/graph/frontier.yaml` L1884-1901 (edge record, obligations, rank reason);
- `proposals/191-a-rank4-fluct-weight-selects-j/review-r2.md` (ranked avenues L54,
  disposition), `review-r1.md` (rule-2a filter), `proposal-r2.md`, `make191_r2.py`,
  `cert191_r1.py` + output (precedent and byte-chain format);
- `reports/sme-scout-20261210-1436.md` (triage: no regulated-trace route among the 9 ranked
  routes);
- `scripts/payload_kit.py` (full API: guards, positive controls, splice, compile_cert,
  selftest);
- the 14 live appH "regulated trace" occurrences (all negative records; re-verified this
  round).

## Research and reasoning

### Setup (all anchors live-verified)

Fluctuations: Hermitian Hilbert--Schmidt operators on \(\mathcal H\otimes\mathfrak K\),
\(\mathcal H=L^2(\mathbb R^2,\mathrm d^2\zeta)\), \(\mathfrak K=L^2(\mathbb C,\mathrm
d^2\mathsf q)\), \(\dim\mathfrak K=\infty\) (appH L1506). Family:
\(\mathsf U_{\mathsf V}=\mathcal Y(1\otimes\mathsf V)\mathcal Y^*\) for every unitary
\(\mathsf V\) of \(\mathfrak K\) commuting with the conjugation-shift
\(\mathsf e\mapsto\bar{\mathsf e}(-1-\cdot)\) (appH L1374). Recorded operators act on the
\(\mathcal H\) factor alone (appH L1610-1611, integrated item-191). Flow:
\(\mathcal Y(1\otimes|1+\mathsf q|^{2\mathrm it}|\mathsf q|^{-2\mathrm it})\mathcal
Y^*\) (appH L1363), whose generator's positive spectral subspace is
\(\mathfrak K_>=L^2(\{\operatorname{Re}\mathsf q>-\tfrac12\})\) (appH L1367-1369; the
positive spectral set of \(2\log(|1+\mathsf q|/|\mathsf q|)\) is \(\{|1+\mathsf q|>|\mathsf
q|\}=\{\operatorname{Re}\mathsf q>-\tfrac12\}\), verified).

### C1 — the cyclicity criterion (established)

\(T[\mathsf a]=\operatorname{Tr}(\Lambda\mathsf a)\). By cyclicity,
\(T[\mathsf U_{\mathsf V}\mathsf a\,\mathsf U_{\mathsf V}^*]=\operatorname{Tr}((\mathsf
U_{\mathsf V}^*\Lambda\,\mathsf U_{\mathsf V})\mathsf a)\). The Hermitian Hilbert--Schmidt
fluctuations are self-dual under the trace pairing (the pairing separates them; take
\(\mathsf a=\mathsf U_{\mathsf V}^*\Lambda\,\mathsf U_{\mathsf V}-\Lambda\) itself as the
witness), so \(T\) is family-invariant **iff** \(\mathsf U_{\mathsf V}^*\Lambda\,\mathsf
U_{\mathsf V}=\Lambda\). Verified: symbolic cyclicity identity (C8, including the component
criterion failing for a mutated kernel) and the finite tensor model (C1: recorded-form kernel
invariant; non-commuting K-kernel breaks with a witness found; scalar-phase K-kernel
invariant — the criterion distinguishes; breaking witness passes the family test; random
unitary rejected by the family test).

### C2 — recorded kernels commute (established)

Recorded operators are transported as \(B\otimes1\)-type objects (appH L1610-1611); the
family acts as \(1\otimes\mathsf V\); the factors commute, so every kernel built from the
recorded operators commutes with the family, and by C1 every recorded-data regulated trace is
family-invariant. The ordinary traces are \(\Lambda=1\): formally invariant by cyclicity, but
\(1\cdot\mathsf a=\mathsf a\) is not trace class for general Hilbert--Schmidt \(\mathsf a\),
so they are not regulated traces — this is the manuscript's recorded divergence
(appH L1502-1506). Verified in the model (C2: recorded kernel commutes with a unitary family
member; non-unitary mutation breaks commutation).

### C3 — the divergence is located in the multiplicity factor (established)

For a transferred operator \(A\otimes1\) and a recorded-form kernel \(g\otimes1\),
\((g\otimes1)(A\otimes1)=(gA)\otimes1\) and
\(\operatorname{Tr}((gA)\otimes1)=\operatorname{Tr}(gA)\dim\mathfrak K\) (exact factorization,
verified symbolically). The product is trace class only if \(gA=0\) (the multiplicity trace is
\(\dim\mathfrak K=\infty\), appH L1506). With a K-factor regulator \(R\) trace class on
\(\mathfrak K\): \((1\otimes R)(A\otimes1)=A\otimes R\) is trace class and
\(\operatorname{Tr}(A\otimes R)=\operatorname{Tr}(A)\operatorname{Tr}(R)\) (verified,
including \(\operatorname{Tr}(R)\neq\operatorname{Tr}(1)\) for an exhibited trace-class
regulator and linear growth in \(\dim\mathfrak K\)). Conclusion: finiteness requires a
kernel with multiplicity-factor structure; no \(\mathcal H\)-factor kernel tames the
divergence.

### C4 — no recorded multiplicity regulator; imported ones exist (established)

The recorded multiplicity-factor structures fail: the conjugation \(\mathsf e\mapsto
\bar{\mathsf e}(-1-\cdot)\) is antiunitary (not a linear kernel at all); the projection onto
\(\mathfrak K_>\) has infinite trace (\(\mathfrak K_>\) has infinite Lebesgue measure, appH
L1369); the vector \(\mathsf e\) is not selected by the recorded data (appH L1393). Three
constructions are exhibited explicitly and computed: a finite-rank subspace projection
(\(\operatorname{Tr}=m r\), finite; breaks under an exhibited family member; witness is a
family member), a trace-class density (finite; invariant under the diagonal phase subfamily —
multiplications commute — but breaks under a non-diagonal family member), and a vector state
(\(\operatorname{Tr}=m\), finite; breaks). A scalar-phase regulator stays invariant (breaking
not vacuous) and a random unitary is rejected (family test not vacuous). None of the three
imported structures is determined by the recorded data.

### C5 — the flow is a family member (established)

The flow multiplier \(\phi_t=(|1+\mathsf q|/|\mathsf q|)^{2\mathrm it}\) is unimodular with
\(\phi_t(-1-\mathsf q)=\phi_t(\mathsf q)^{-1}\) (odd logarithm under \(\mathsf q\mapsto-1-\mathsf
q\)), which is exactly the family condition \(\phi(\mathsf q)=\overline{\phi(-1-\mathsf q)}\)
for unimodular multipliers. Verified symbolically/numerically (C5: involution pairs
\(\mathsf q\) with \(-1-\mathsf q\); oddness; non-odd mutation rejected).

### C6 — the flow dichotomy (established)

If \(\Lambda\) commutes with the flow multiplier, \(T\) is flow-invariant and the selection
remains symmetry input (a). If not, \(T\) breaks the flow: \(T\) is not invariant under the
symmetry that fixes the background (the flow is that symmetry, appH L1359/L1374), and any
member \(T\) distinguishes is distinguished by the breaking pattern of \(\Lambda\), not by the
recorded selection mechanism (the uniqueness theorem of appH L1364-1371 is a statement about
complex structures commuting with the flow and is unaffected; what fails is using \(T\) as a
flow-based selector). Verified (C6: diagonal regulator commutes with the flow; projection
regulator breaks it; flow witness is a family member; non-commuting regulator breaks — the
dichotomy is not vacuous).

### C7 — the stabilizer is imported (established)

\(T\) is invariant exactly on \(\operatorname{stab}(\Lambda)=\{\mathsf V:\mathsf
U_{\mathsf V}^*\Lambda\,\mathsf U_{\mathsf V}=\Lambda\}\). Two imported vectors give different
regulators, both break under the same exhibited family member, and the two breaking patterns
differ — the breaking is import-determined. Structural control: the phase subfamily lies
entirely in \(\operatorname{stab}(\mathsf e_0\text{-import})\) but not in the generic
import (30 trials).

### C8 — symbolic cyclicity (established)

\(\operatorname{Tr}(\Lambda\,\mathsf U\mathsf a\,\mathsf U^*)-\operatorname{Tr}(\Lambda\mathsf
a)=\operatorname{Tr}((\mathsf U^*\Lambda\,\mathsf U-\Lambda)\mathsf a)\) symbolically; the
component criterion \(\mathsf U^*\Lambda\,\mathsf U=\Lambda\) fails for a mutated kernel.

### Why it escapes the item-155 class (edge obligation 3)

The item-155 bounded class (appH L376-399) concerns self-adjoint extensions of a chart-side
symmetric operator \(S\) and a measure blind to the extension parameter \(U\); its non-existence
statement is "a matrix-side measure that selects self-adjoint extensions of \(S\) does not
exist" on that background and density. A regulated trace on the fluctuation space is a
different object (a functional on the Hermitian Hilbert--Schmidt fluctuations of the matrix
integral, not a measure on chart-side extension data). The proposed paragraph states this
explicitly and neither extends nor contracts the item-155 class.

### Comparison with the original target

Obligation 1 (definition + non-invariance OR non-existence): delivered in both halves — the
precise definition with the exact invariance criterion (C1), the non-existence of any
recorded-data family-breaking version (C2+C3+C4), and the exhibited imported-regulator
constructions showing exactly where the missing input sits. Obligation 2 (selection):
answered — no member is selected; the functional is invariant exactly on the regulator's
stabilizer (C7). Obligation 3 (measure-class escape): stated (above). Obligation 4 (honest
negative with hypothesis class): delivered (below). No bundled objects (no consistency check,
\(\mathsf o\), vacuum, dictionary assumption, interactions, higher-degree symbols).

### Exact hypothesis class of the negative

The negative holds for: (i) linear trace functionals \(\mathsf a\mapsto\operatorname{Tr}(\Lambda\mathsf
a)\) with \(\Lambda\) fixed and \(\Lambda\mathsf a\) trace class for all Hermitian
Hilbert--Schmidt \(\mathsf a\) (the manuscript's notion of regulated trace); (ii) the
complex-structure family of appH L1374 on the rank-4 background with the recorded tensor
realization; (iii) selection of a family member (equivalently, of \(\mathsf j_{\mathrm P}\)
via input (a)). It does **not** extend to: nonlinear weights; weights on other sectors or
backgrounds; the interacting action; states or functionals beyond trace pairings; finite-\(N\)
regularizations not of trace-functional form. Within the class, the statements are exact.

### Literature

No new citations: the payload contains no `\cite` and no BibTeX entry is added (citecheck not
applicable). The mechanisms used (cyclicity of the trace, Hilbert--Schmidt self-duality under
the trace pairing, trace-class duality, stabilizers of group actions) are standard functional
analysis and are derived here, not imported. The SME scout report of 2026-12-10 was checked:
none of its 9 ranked routes concerns regulated traces (R1 quasi-free rigidity, R5 relative
entropy as Noether charge, R7 adjoining the modular Hamiltonian target the Missing-step side,
not this edge). Nothing in this package is a literature result.

## Claim classification

| Claim | Class |
|---|---|
| C1 cyclicity criterion (invariance \(\iff\) kernel commutes with family) | established (derivation; symbolic + finite-model verified) |
| C2 every recorded-data regulated trace family-invariant; ordinary traces excluded (not trace class) | established (cited factor separation L1610-1611 + verified commutation) |
| C3 divergence factorization \(\operatorname{Tr}(gA)\dim\mathfrak K\); K-regulator factorization | established (exact identity; symbolic verification; \(\dim\mathfrak K=\infty\) cited L1506) |
| C4 recorded K-structures supply no finite breaking regulator (\(\mathsf J\) antiunitary; \(P_>\) infinite trace; \(\mathsf e\) unselected) | established (antiunitarity and \(\mathsf e\)-unselectedness cited L1374/L1393; infinite trace from infinite Lebesgue measure L1369) |
| C4 exhibited constructions (projection, density, vector state) finite and breaking | established (finite-dimensional computations; family-breaking is regulator-dependent, stated as such) |
| C5 flow is a family member (odd multiplier) | established (exact identity) |
| C6 flow dichotomy | established (exact alternative; the recorded uniqueness theorem is unaffected — stated precisely) |
| C7 stabilizer-is-imported; breaking pattern is a regulator property | established (exact characterization + finite model) |
| "No regulated trace derives the selection; the route trades input (a) for a regulator input" | established **within the exact hypothesis class above**; not established beyond it |
| No Missing-step feed (the Missing step is an identification lemma, not a weight) | established (appH L1619-1626) |
| The criterion is the object the stabilizer derivation consumes | conditional (a routing statement about avenue (2), not a derivation) |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex` (the problem-ledger appendix; prints last).
PRE pinned live: sha1 `068856a96b40b2618e7d4c11cbcccf3605100635`, 1,167,023 B.

**Anchor (quoted, occurs exactly once, at PRE line 1619, preceded by the CRLF blank line at
L1618):**

```latex
\paragraph{Missing step.}
An error-controlled identification of the algebraic inclusion generated
```

The single-line heading `\paragraph{Missing step.}` occurs 9 times in PRE and is **never** the
anchor (generator control: splicing on the heading alone fires the uniqueness assertion).

**Hunk:** insert-only, immediately before the anchor, consuming the anchor's preceding blank
line per the canonical join (the payload ends CRLF CRLF). No existing sentence is edited,
removed or replaced; there are no stale passages elsewhere to update. The new paragraph is
placed next to Problem A's ledger section, after the integrated item-191 paragraph and before
the Missing step, closing with the one scoped status sentence "…and close nothing in
Problem~A."

**Byte chain (all machine-verified):**

- LF source `payload_src_r1.tex`: sha1 `e17def12abb2975ba7dc460290c95e96b7a89162`, 4,439 B,
  16 lines, CRLF 0.
- CRLF INS (the bytes actually spliced): sha1 `71557b47da793a614fc2a059db6d39004b229f15`,
  4,458 B, CRLF 17.
- POST `appH-spliced-r1.tex`: sha1 `26d74cf07a5a7fdd987a2acdf846d7d3cfe1c985`, 1,171,481 B
  \(=\) PRE \(+\) INS exactly; insert-only proved by slicing (POST minus the INS slice equals
  PRE byte-exact); anchor moves from PRE line 1619 to POST line 1636; the payload occupies
  POST lines 1619-1635.

**Payload (full text, LF form on disk):**

```latex
\paragraph{A regulated trace on the fluctuation space breaks the recorded degeneracy only by importing multiplicity data, and selects no member.}
Keep the background with its signs \(w_k\), the realization on \(\mathcal H=L^2(\mathbb R^2,\mathrm d^2\zeta)\), the unitary \(\mathcal Y\), the multiplicity space \(\mathfrak K\), the subspace \(\mathfrak K_>\) and the one-particle space \(\mathfrak h_{\mathrm{fl}}=\mathcal Y(\mathcal H\otimes\mathfrak K_>)\), the Hessian \(\mathsf D\) and the quadratic form \(S_2\) of the paragraph on quadratic fluctuations of the rank-\(4\) point, the two traces of the paragraph on the two readings of the input list, and the tensor-factor separation of the preceding paragraph.
A regulated trace on the fluctuations is a linear functional \(\mathsf a\mapsto\operatorname{Tr}(\Lambda\mathsf a)\), with \(\Lambda\) a fixed operator such that \(\Lambda\mathsf a\) is trace class for every Hermitian Hilbert--Schmidt fluctuation \(\mathsf a\); write \(\mathsf U_{\mathsf V}=\mathcal Y(1\otimes\mathsf V)\mathcal Y^*\) for a member of the family.
By cyclicity the functional transforms by conjugating the kernel,
\[
\operatorname{Tr}(\Lambda\,\mathsf U_{\mathsf V}\mathsf a\,\mathsf U_{\mathsf V}^*)=\operatorname{Tr}((\mathsf U_{\mathsf V}^*\Lambda\,\mathsf U_{\mathsf V})\mathsf a),
\]
and since the Hermitian Hilbert--Schmidt fluctuations are self-dual under the trace pairing, the functional is invariant under the family conjugation if and only if the kernel commutes with the family.
The recorded operators - the transported coordinates, the Hessian and the charge built from them - act on the \(\mathcal H\) factor alone, and the family acts on the \(\mathfrak K\) factor alone, so every kernel built from the recorded operators commutes with the family and every recorded-data regulated trace is family-invariant; the ordinary traces are the case of the identity kernel, invariant by cyclicity but not trace class, which is why they diverge.
The same factorization locates the obstruction: the regulated trace of a transferred operator with a recorded-form kernel factors as \(\operatorname{Tr}(gA)\dim\mathfrak K\), and the product is not trace class whenever \(gA\) is nonzero, because the multiplicity trace is \(\dim\mathfrak K=\infty\); no kernel acting on the \(\mathcal H\) factor alone tames it, so a finite regulated trace requires a kernel with multiplicity-factor structure.
The recorded multiplicity-factor structures do not supply such a kernel: the conjugation is antiunitary, the projection onto \(\mathfrak K_>\) has infinite trace, and the vector \(\mathsf e\) is not selected; a finite family-breaking regulated trace is therefore definable only by importing a multiplicity regulator - a finite-rank projection, a trace-class density or a vector state - none of which is determined by the recorded data.
The imported regulator carries the breaking: the functional is invariant exactly on the stabilizer of the regulator, and the selected member is recorded only through the flow, whose positive spectral subspace is \(\mathfrak K_>\) and which is itself a member of the family; a regulated trace therefore either commutes with the flow, leaving the selection to the symmetry input, or breaks the flow, in which case the trace is not invariant under the symmetry that fixes the background, and the breaking pattern it exhibits is a property of the imported regulator, not of the matrix theory.
No regulated trace derives the selection; the route trades the symmetry input for a regulator input.
The bounded class of the paragraph on the matrix measure concerns self-adjoint extensions of a chart-side operator and a measure blind to the extension parameter; a regulated trace is a different object, and this paragraph neither extends nor contracts that class.
These are an exact cyclicity criterion for the family-invariance of a regulated trace, an exact factorization locating the trace divergence in the multiplicity factor, and exact finite-dimensional tensor-model computations.
They do not derive the selection of the complex structure, remove the symmetry input, define a regulated trace on the fluctuation space from the recorded data alone, identify \(-\mathrm iK_0\) or \(\mathrm d\Gamma_{\mathrm F}(k)\) with \(H_D\) of Definition~\ref{def:rhoD} or with \(U_{\mathrm{ent}}\) of Definition~\ref{def:Uent}, derive the dictionary assumption, and close nothing in Problem~A.
```

**Labels:** the only `\ref`s are `def:rhoD` and `def:Uent`, both defined in
`chapters/ch06-entanglement-equilibrium.tex` (L133 and L293; re-verified via
`scripts/label_index.py` this round). No new labels, no `\cite`, no BibTeX changes.

**Guards:** kit payload guards CLEAN (598 labels checked); kit positive controls all fired
(22 with this configuration; 23 in the selftest configuration); generator controls all fired
(escape-survival, closer-presence, status-token, label, anchor-uniqueness, wrong-anchor,
blank-line-join, idempotence); 10 content pins present exactly once, each with a mutation
control; negative pins (no closure language, no labels, no cites, no status tokens);
independent CRLF re-derivation; escape-survival backslash-multiset check (item 144).

**Out-of-repo compile certificate:** `cert192_r1.py` — pdflatex/bibtex/pdflatex/pdflatex on a
copy of the full document outside the repository with the spliced appH: rc `[0,0,0,0]`, 0
undefined citations, 0 undefined references, 0 multiply defined, 0 bibtex warnings, **0
Overfull \hbox above 2pt** (total 0), 527 pages, probes 1/1/1/12 (the shared closer count 12
= the item-191 baseline 11 + this payload's 1, exactly as predicted), throwaway-repo `git
diff --check` rc 0 with the injected trailing-space control FIRED, scratch removed. **CERT
PASS.**

## Verification scripts

All in this folder. Reproduction pack (re-run commands and expected invariant outputs):

1. **`s192_trace.py`** (sha1 `1cec2c8533a3e15b4c6f524d5f7e2bc864396e36`, 22,014 B) +
   **`s192_trace-out.txt`** (sha1 `355acd7db5ce3004e7ed25ec89ef3e7802edf1c1`, 2,578 B).
   - Run: `python -X utf8 proposals/192-a-rank4-fluct-noninvariant-regulated-trace/s192_trace.py`
   - Expected invariant output: the 40-line enumeration ending in
     `checks run: 24   controls: 13   failures: 0` and `ALL CHECKS PASS`; every line prefixed
     `OK` or `CTRL-FIRED`; zero `FAIL`/`CTRL-DEAD` lines.
   - Checks C1-C8 as classified above; 13 mutation controls with real teeth (item-190 F1
     lesson): recorded-form invariance, non-commuting kernel breaks, scalar-phase invariance,
     family-test rejections, non-unitary mutation, trace-class regulator \(\neq\) identity,
     linear growth in \(\dim\mathfrak K\), projection/density/vector breaking witnesses,
     oddness mutation, flow witnesses, structural stabilizer difference, mutated kernel.
   - The script was patched once before submission to print each check (OK/CTRL-FIRED lines);
     the mathematics is unchanged; the pre-patch hash was
     `a3096fb5f8f5cd238545a634537c7e5d5b0a65fa` (21,830 B) with the same 24/13/0 result.

2. **`make192_r1.py`** (sha1 `96a058a9f68dc47596a74f3ef1e2e02596604a77`, 12,272 B) +
   **`make192_r1-out.txt`** (sha1 `6042f5787123081c803a1bcacbcada59b9269b8c`, 2,407 B).
   - Run: `python proposals/192-a-rank4-fluct-noninvariant-regulated-trace/make192_r1.py`
   - Expected invariant outputs: `SELFTEST PASS (23 positive controls fired; …)`;
     `PRE sha1 068856a96b40… 1167023 B`; payload pins;
     `POST sha1 26d74cf07a5a… 1171481 B (PRE + 4458 B)`;
     `POST minus payload == PRE byte-exact (insert-only)`; all `CTRL` lines FIRED, zero DEAD.
   - Produces `appH-spliced-r1.tex` and `splice-r1.txt`.

3. **`cert192_r1.py`** (sha1 `243128dffd06cbe4bce413401ba6b86e114ec7cf`, 2,183 B) +
   **`cert192_r1-out.txt`** (sha1 `a7c99afb1a5c8b8fadf37869914c03f6d6991baf`, 1,156 B).
   - Run: `python -X utf8 proposals/192-a-rank4-fluct-noninvariant-regulated-trace/cert192_r1.py`
   - Expected invariant output: final line `CERT PASS` (details above). Scratch is created
     outside the repository by the kit and removed.

4. **`splice-r1.txt`** (sha1 `2a14e2cecd96521a1c69016b2224db8075659315`, 1,184 B): the pin
   block — PRE/INS/POST sha1+bytes, both payload forms (LF source and CRLF INS), byte delta,
   anchor description (two-line form; heading occurs 9 times, never the anchor), insert-only
   proof, selftest line, guard summary.

5. **`appH-spliced-r1.tex`** (sha1 `26d74cf07a5a7fdd987a2acdf846d7d3cfe1c985`, 1,171,481 B):
   the spliced POST, for the certificate and for gatekeeper re-verification. Nothing outside
   this folder was written (the label-index tool wrote only to git-ignored `scratch/`, whose
   timestamp predates this session; the repository tree is untouched).

6. **Pre-submission audit trail (Decision 9):** `payload_src_r1-v1.tex`,
   `make192_r1-out-v1.txt`, `cert192_r1-out-v1.txt` — the superseded line-12 draft and its
   run outputs, byte-preserved; not referenced by any canonical artifact.

## Decisions Taken

1. **Anchor:** the two-line anchor (heading + first sentence line), occurring exactly once at
   PRE L1619. Rejected: the heading alone (9 raw occurrences; a generator control proves the
   splice assertion fires on it).
2. **Payload form:** one new `\paragraph` block inserted before the Missing step, in the
   item-191 neighbourhood, following the integrated item-191 paragraph's keep-list style.
   Rejected: rewriting the item-191 paragraph (minimal-insertion rule; its text is correct);
   a separate subsection (the ledger appendix records problem-level evidence as paragraphs).
3. **Hypothesis class of the negative:** linear trace functionals with trace-class products,
   the appH L1374 family, the rank-4 recorded realization, family-member selection. Rejected
   as out of scope (recorded, not explored): nonlinear weights, other sectors/backgrounds,
   the interacting action, non-trace-pairing states — extending beyond the class would leave
   the verified object and enter the unrecorded interacting-action territory the edge
   forbids bundling.
4. **Deliver both halves of obligation 1** (definition + criterion AND non-existence of a
   recorded-data version AND exhibited imported-regulator constructions) rather than only the
   non-existence: the criterion is the derivation-grade part (it converts the question to an
   algebraic commutation condition), and the constructions locate the exact missing input (a
   multiplicity regulator). This favours the stabilizer avenue (2), which consumes the
   criterion.
5. **Rule-2a filterability stated plainly** in the Result section: the headline extends an
   accepted bounded no-go to a wider class and may be filtered; the package is submitted
   because it discharges the edge obligations and supplies derivation-grade data (the
   criterion) for the next avenue. No inflation: nothing is claimed as a derivation of the
   selection or of any Missing-step step.
6. **No citations, no new labels, no BibTeX changes** (the result is self-contained
   functional analysis derived here); citecheck not applicable.
7. **`s192_trace.py` patched to enumerate checks** (OK/CTRL-FIRED prints) so the reproduction
   pack shows every check individually; mathematics unchanged; both hashes recorded.
8. **Closer probe count predicted before running** (12 = item-191 baseline 11 + 1) and
   confirmed by the certificate — recorded here so the gatekeeper can check the prediction
   was made, not fitted.
9. **Line-12 correction before submission (self-caught, pre-review).** The original payload
   line 12 ended "…or breaks the flow, in which case the recorded selection mechanism is
   itself broken and the breaking pattern is a property of the imported regulator, not of the
   matrix theory." Read literally that asserts the recorded uniqueness theorem (appH
   L1364-1371) fails, which a flow-breaking trace does not do: the theorem is a statement
   about complex structures commuting with the flow and is unaffected. The corrected wording
   states what is true and what the gatekeeper instructions say: a flow-breaking trace "is not
   invariant under the symmetry that fixes the background, and the breaking pattern it exhibits
   is a property of the imported regulator, not of the matrix theory." The correction is
   within one sentence; all 24 verification checks, the generator guards and the certificate
   were re-run on the corrected bytes. Audit trail: the superseded pre-submission draft is
   preserved byte-exact as `payload_src_r1-v1.tex` (sha1
   `eaa4c25b525d0753366c06d52b52ebf2c412725e`, 4,404 B) together with its run outputs
   `make192_r1-out-v1.txt` and `cert192_r1-out-v1.txt` (v1 POST sha1
   `8c6ab13da95c1e78c233a39bc256cbfbc154a6af`, 1,171,446 B). No reviewed round existed;
   this is a pre-submission correction within round 1.

## Milestone assessment

**Routine — no MILESTONE.md trigger applies.** No critical-path step is derived; the result is
a bounded negative extending an accepted no-go to a wider class, plus a sub-lemma (the
cyclicity criterion) that is an object the stabilizer avenue consumes but does not itself
close a Missing step. No label change, no scope closure, insert-only. This matches the
gatekeeper's own assessment of item 191 ("Milestone: none"). The gatekeeper decides.

## Status-label recommendation

Critical-path list re-derived from the live sources this round: `chapters/ch17-agenda.tex`
L703-735 requires **A, B, C, D1, E, F, G-derived, N** (H, I, J optional within their stated
scopes, L688/L747-750); the problem-ledger appendix records the same set. Problem A:
**OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL** (live appH L15-20) — unchanged. **No label
changes are recommended and none were made** anywhere in this package.

## Author decision needed

None. (The rule-2a filterability is a planner/orchestrator disposition, stated plainly in the
Result section, not an author decision.)

## Remaining open step

**For this edge:** nothing — all five obligations are discharged (definition + criterion;
non-existence of a recorded-data version; selection answer; measure-class escape; honest
hypothesis class). The edge's `closable_now` condition is met.

**For Problem A's selection step (ranked, derivation-first, filtered through the 2026-11-20
directive):**

1. **Stabilizer-symmetry derivation** (review-191-r2 avenue (2)): elevate symmetry input (a) —
   the symmetry of the action that fixes the background selecting \(\mathsf j_{\mathrm P}\) —
   to a derivation from the matrix integral. Queue-eligible, derivation-grade, directly
   aligned with Problem A completion. **This package's C1 criterion transfers directly:** a
   derived symmetry datum either commutes with the family (criterion applies, no selection
   follows) or breaks it (the C6/C7 breaking-pattern analysis applies). This is the top open
   avenue.
2. **Transport-relation / transfer-identity derivation** (review-189-r1 avenue 3): the
   Missing step is gated upstream on the transfer identity and the one-particle content; per
   the frontier gating notes, upstream gating problems are attacked before dependent edges.
   Unrouted lead; highest value if a derivation-grade transport relation can be extracted.
3. **Interacting action** (review-191-r2 avenue (3)): the mixed background-fluctuation terms
   are the only recorded-form objects not family-invariant — but unrecorded and major;
   positive-aimed in principle, far.

Record-only at the bottom (not proposed while anything positive-aimed is open): state/defect
data (avenue (4) — imports data the measure triple does not carry, appH L438-441); C8 of
item 191 (trace-form \(S_2\) vs tensor-inner-product identification — would upgrade cited C1
to derived); C9 (comparison RHS member-dependence).

## Special instructions for the gatekeeper

- **Scope limits.** The negative is bounded to the hypothesis class stated in "Research and
  reasoning" (trace-function regulated traces; the appH L1374 family; the rank-4 recorded
  realization; family-member selection). It does not apply to nonlinear weights, other
  sectors or backgrounds, the interacting action, or states beyond trace pairings.
- **What must not be asserted:** no selection is derived; no input is removed; no label
  changes; the item-155 class is neither extended nor contracted; the C1 criterion is an
  equivalence within the stated class only; the recorded uniqueness theorem (appH
  L1364-1371) is unaffected by a flow-breaking trace — the payload says the trace "is not
  invariant under the symmetry that fixes the background", not that the theorem fails.
- **What to re-check:** the C1 criterion derivation (cyclicity + self-duality, including the
  witness choice); the C3 factorizations; the C5 oddness identity (note: the flow multiplier
  is a unimodular phase, \((|1+\mathsf q|/|\mathsf q|)^{2\mathrm it}=e^{2\mathrm it\log(|1+\mathsf
  q|/|\mathsf q|)}\), not a positive real number — the family condition for unimodular
  multipliers is oddness of the logarithm); the flow-dichotomy alternative; the probe counts
  (12 = 11 + 1); the PRE pin (re-hash before splicing if another chain has integrated since);
  the anchor uniqueness (heading occurs 9 times); the 24/13/0 verification result.
- **Rule 2a:** the headline extends an accepted bounded no-go to a wider class; the
  filterability is stated in the Result section. The package nevertheless discharges the
  frontier edge obligations (frontier.yaml L1899) and supplies the criterion the stabilizer
  avenue consumes — the gatekeeper may weigh the filter accordingly.