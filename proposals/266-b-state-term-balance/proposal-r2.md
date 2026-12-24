# Proposal 266-b-state-term-balance, round 2

## Result

Mathematically, round 2 is unchanged from round 1. The gatekeeper re-derived every central result of round 1 by independent methods: the CHM moment lemma, the first-law form of the item-265 defect, displacement invariance and the tree-density stress. Round 2 only applies the required wording corrections F1a, F1b, F2 and F3, taken verbatim from review-r1, plus the optional clause F7.

- **Positive part (derived within item 265's class).**
  - **Moment lemma.** On a geodesic ball of a smooth 3-metric, ∫_D ζ X dV = (4π/15)ℓ⁴X(p) + O(ℓ⁶), with ζ = (ℓ²−r²)/(2ℓ).
  - **First-law form of the defect.** The item-265 defect is therefore 2π∫_D ζ δ[(c/2π)𝔖_nn] dV + O(ℓ⁶). This is an integral of the form of the ξ-term of eq:first-law.
  - **What ass:EE then requires.** Under ass:EE (δS_D = 0), stationarity on these balls at this order needs a further first-order contribution of the state to δS_D that cancels this integral (F1a). The requirement no longer rests on eq:first-law-zero or on its stated O(ℓ³) remainder.
- **Bounded no-go (M2).** Three candidates do not supply that contribution:
  - (i) the one-loop vacuum family;
  - (ii) classical/coherent configurations: they contribute nothing to δS_D, although their local energy changes (F1b);
  - (iii) the metric stress of the tree density, taken as a function of G alone (F7).
- **Status.** Problem B remains **OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL**. Nothing is closed and no label changes.

## Target and status

Unchanged from r1. Re-verified on the live tree at HEAD e0843d8, where the working tree is clean apart from this folder:

- **Ledger label (appH, Problem B), verbatim:** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **Original target (Missing step, appH L2225-2234):** derive δS_D = 0 for the allowed fixed-volume variations from the microscopic dynamics.
- **Critical-path set (ch17 L700-712):** A, B, C, D1, E, F, G-derived and N. There is no discrepancy with the ledger.
- **Classification:** a PROGRAMME-CONDITIONAL sub-lemma plus a bounded obstruction. This is not closure.

## Source reading

Digest plus targeted reads. This is not a full scan.

- **Digest.** `make_digest.py --check` prints DIGEST CURRENT.
- **Live hash.** I re-hashed appH live and it matches the pin: sha1 6f43d09160d8c32a2de68688978f2a1cd94162cc, 1,520,568 B.
- **Anchor.** The anchor occurs once, at L3663.
- **New reads in round 2:**
  - review-r1, in full.
  - ch06 L76-82: ass:EE, "preserve the local vacuum character of ρ".
  - ch06 L258-264: allowed variations "remain locally vacuum-like: they do not inject an arbitrary excited-state entropy into D".
  - appH L3530-3556, item 264. It records two things: "That the vacuum of Assumption ass:EE is the state prepared by the cut of the full measure is an input", and that its ΛUV² term "is that of the paragraph on locality of the ΛUV² term".
  - appH L2900-2908, item 257. It does not identify its replica entropy with the ass:EE entropy, and it does not construct a bounded-region subsystem of the matrix algebra.
  - appH L3283-3287: the head of the Jordan-cut MI paragraph.
- No file was unreadable.

## Research and reasoning

R1-R5 of proposal-r1 stand unchanged. The gatekeeper re-derived them: the moment lemma on S²(a)×ℝ, the tree stress by an independent implementation, and the Gaussian pack at off-default parameters. The round-2 additions follow.

### R1' (F1): why the requirement is anchored to ass:EE and not to eq:first-law-zero

The r1 wording had two problems.

- **The remainder.** eq:first-law-zero carries an additive O(ℓ³) remainder, but its leading terms are O(ℓ⁴) (review-r1 F4). As written, it therefore cannot constrain an ℓ⁴ term.
- **The word "term".** "A term of the state" could be read as the stress term 2π∫ζ δ⟨T^op⟩. Candidate (ii) shows that this stress term changes at first order about a nonzero mean while δS_D = 0.

The correct statement, and what it uses:

- The ΛUV² part of δS_D on these directions is c·δA_G|_V, which equals the first-law integral up to O(ℓ⁶).
- So δS_D = 0 (eq:EE) at this order requires the remaining part of δS_D to contribute minus this integral. That is a statement about contributions to δS_D. It uses no remainder of eq:first-law-zero.
- The r2 payload cites eq:first-law-zero nowhere, and a forbidden-phrase guard enforces this.
- eq:first-law is still cited, but only for the form of its ξ-term (the weight 2πζ). That form is exact, and no remainder is used.

### R3' (F1b, F6): the evidence for candidate (ii) is analytic

- **What the r1 script actually checks.** In `gaussian_first_law.py`, the G2 result "dS_D/ds = 0" is zero by construction, because the same Γ is used on both sides. G2 therefore checks only the energy side: dE_D/ds ≠ 0 about a nonzero mean. The payload claims the lattice check only for the energy change; "checked on a finite harmonic lattice" qualifies the energy clause.
- **Analytic argument (the gatekeeper's product-of-unitaries form, adopted).**
  - A Weyl displacement W(s) = exp(i s dr^T J r) has a generator that is linear in the canonical fields.
  - Fields supported in D commute with fields supported in D̄, so W = W_D ⊗ W_{D̄}.
  - Hence ρ_D → W_D ρ_D W_D^†, and S_D is unchanged for any state, Gaussian or not, to all orders in s.
  - For Gaussian states this reduces to the statement in the payload that S_D depends on Γ_D alone.
- **New non-Gaussian check (`displacement_product_r2.py`).**
  - Setup: two modes with Fock truncation n = 8 and n = 14. The truncated generator s a† − s* a is exactly anti-Hermitian, so its exponential is exactly unitary and is a product of local unitaries.
  - States: random non-Gaussian pure states and rank-3 mixed states.
  - Result: |ΔS_D| ≤ 6.7e-16.
  - Tooth: an entangling beam splitter changes S_D by 2.1e-2 to 7.6e-2.

### F7: the metric stress "as a function of G alone"

- **Why the clause matters.** G = −ω² has paired eigenvalues, so the metric stress depends on how the density is extended off that constrained set.
- **What the payload already does.** It fixes the extension by writing the density as (det G)^{1/4}G^{μν}η_{μν}.
- **Decision.** The clause "as a function of \(G\) alone" makes this explicit. It fits into the existing sentence without restructuring, so I adopted it.
- **Evidence.** `tree_stress.py` (T1) differentiates exactly this function of G, so the evidence is unchanged.

### F5: rescoped open avenue 1 (proposal-level)

- **The r1 example was wrong.** r1 offered "the item-264 full-measure cut about a nonconstant background" as an example of a covariance change outside the vacuum family. Item 264 records two things that place it inside candidate (i)'s class:
  - the vacuum of ass:EE is the state prepared by that cut (an input; L3553-3554);
  - its ΛUV² term is that of the locality paragraph (L3534-3535).

  So it is not an example.
- **Constraints from ch06.** ass:EE restricts the allowed variations to those that "preserve the local vacuum character of ρ" (ch06 L80-82). Ch06 L261-264 adds that they "remain locally vacuum-like" and "do not inject an arbitrary excited-state entropy into D".
- **What a compensator must therefore satisfy.** It cannot be an arbitrary excited-state change of covariance. It must:
  - be locally vacuum-like;
  - be fixed by the background change;
  - still differ at order ΛUV² from the ΛUV² replica entropy of the doubled-chart vacuum of the varied background.
- **The tension.** A difference at order ΛUV² is a feature at the cutoff scale. A state that is "locally vacuum-like" at the cutoff scale has exactly c·A_G within candidate (i)'s class.
- **Where the within-core room actually is.** It is not an excitation. It is that the entropy of ass:EE need not be the replica entropy of the doubled-chart vacuum. Item 257 explicitly does not make that identification, and it does not construct a bounded-region subsystem of the matrix algebra (L2905-2906).
- **Concrete candidates.** The ΛUV² content, about nonconstant backgrounds, of a matrix-algebra subsystem entropy:
  - the Jordan-cut mutual-information area term at fixed G-separation (paragraph at L3285);
  - the item-253 transported-tip cover in the Poisson limit.

  Such an entropy is locally vacuum-like by construction, because the state is the same. It is a different functional, so candidate (i)'s argument does not fix its first-order change.
- **Positive success criterion.** On item-265 directions, its first-order ΛUV² change equals c·δA_G|_V minus the first-law integral of (c/2π)δ𝔖_nn, or it vanishes there.
- **Dependency.** This avenue touches Problem A (the subsystem).

## Claim classification

C1, C2, C4, C7 and C8 are unchanged from r1. C3, C5 and C6 are refined below, and C9 is new.

| # | Claim | Class |
|---|---|---|
| C3 | Under ass:EE (eq:EE), stationarity at this order requires a further first-order contribution of the state to δS_D whose integral is −2π∫ζ δ[(c/2π)𝔖_nn] | Conditional (item-265 class). Does not use eq:first-law-zero's remainder. The Euclidean/Lorentzian sign is not fixed. |
| C5 | A displacement leaves S_D invariant for any state (product of local unitaries); a local quadratic energy changes at first order about a nonzero mean | Established (analytic). Numerics cover the energy side on a lattice, plus a non-Gaussian invariance check with an entangling tooth. |
| C6 | The tree-density metric stress, as a function of G alone, is −2ρ^{-1}(η − ¼G tr_G η): traceless, free of derivatives, with δT_nn ≠ 0 on constant δρ = 0 directions | Established (exact) |
| C9 | The item-264 full-measure cut lies in candidate (i)'s class | Established from item 264's recorded statements (the input and the locality identification) |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`. This is a pure insertion: nothing is replaced and all existing text stays.

- **Anchor** (count 1, PRE L3663): `\paragraph{The interface-deformed cone operator (model classification; not closure).}`
- **Position.** Immediately before the anchor, that is, after item 265's closing `Problem~B remains open and PROGRAMME CONDITIONAL.` and its blank line.
- **Payload.** `payload_r2_crlf.tex`, the CRLF form of `payload_src_r2.tex`. It is re-wrapped so that every source line is at most 120 B, except the `\paragraph` header.

```latex
\paragraph{The \(\LUV^2\) defect about nonconstant backgrounds as a first-law term, and three terms that do not balance it (derivation within the class; bounded obstruction; not closure).}
Keep the setting, the small balls and the directions of the preceding paragraph, and write \(c\) for the
coefficient of \(A_G(\partial D)\) in the \(\LUV^2\) term. With \(r\) the geodesic distance from \(p\) in \(\Pi\) and
\(\zeta=(\ell^2-r^2)/(2\ell)\), the time component on the maximal slice of the conformal Killing vector of the flat
diamond of radius \(\ell\) normalised to \(\kappa=1\), every smooth function \(X\) on \(\Pi\) obeys
\[
  \int_D\zeta\,X\,\mathrm dV=\frac{4\pi}{15}\,\ell^4X(p)+O(\ell^6)
\]
for geodesic balls of a smooth three-metric (Riemann normal coordinates; the terms of odd degree in these coordinates
integrate to zero, and the curvature of the volume element and the second derivatives of \(X\) enter at order
\(\ell^6\)). The first-order change of the \(\LUV^2\) term at fixed volume found there is therefore
\[
  \delta\bigl(c\,A_G(\partial D)\bigr)\big|_V
  =2\pi\int_D\zeta\,\delta\Bigl[\frac{c}{2\pi}\,\mathfrak S_{\mu\nu}n^\mu n^\nu\Bigr]\mathrm dV+O(\ell^6),
\]
an integral of the form of the term with \(\xi^\nu\) in Equation~\eqref{eq:first-law}, with \(c\,\mathfrak S/(2\pi)\),
which is conserved where \(\mathfrak J=0\), in the place of the stress tensor; the sign relating this Euclidean form
to that term is fixed by the Lorentzian reading and is not treated here. Under Assumption~\ref{ass:EE}, stationarity
on these balls at this order therefore requires a further first-order contribution of the state to \(\delta S_D\)
that cancels this integral for every \(p\) and \(n\). On the directions with
\(\delta[\mathfrak S_{\mu\nu}n^\mu n^\nu](p)=0\) none is needed. Three candidates do not supply it.

\emph{The fluctuation vacuum of the background.} If the local expansion holds for every background of the family and
every ball, the \(\LUV^2\) part of \(S_D\) is \(c\,A_G(\partial D)\) as a function of the background and of the ball,
and its first-order change is \(c\,\delta A_G(\partial D)\). The first-law term
\(\delta\langle H_D^{(0)}\rangle\) of the fixed-algebra identity of the ledger is part of this change, not an addition
to it, so the reduced states of these vacua contain no further term of order \(\LUV^2\).

\emph{Classical configurations.} The entropy of a Gaussian state depends on its covariance alone. A shift of the mean
of the fluctuations at fixed covariance therefore leaves \(S_D\) unchanged for every region and to all orders in the
shift, whereas about a nonzero mean the expectation of a quadratic local energy changes at first order in it (checked
on a finite harmonic lattice). Where \(\rho\) and the torsion are carried as a classical configuration of the
fluctuations, their first-order change therefore contributes nothing to \(\delta S_D\), although their local energy
changes; a balancing contribution requires a change of the covariance.

\emph{The tree density.} Since \(\sqrt G=\rho^2\), the density \(\rho\,G^{\mu\nu}\eta_{\mu\nu}\) of the first term of
Equation~\eqref{eq:Smatrix} is \((\det G)^{1/4}G^{\mu\nu}\eta_{\mu\nu}\), and its metric stress as a function of
\(G\) alone, defined as for \(T^{\mathrm{op}}_{\mu\nu}\) in Proposition~\ref{prop:ward}, is
\[
  -\frac{2}{\sqrt G}\,\frac{\partial\bigl((\det G)^{1/4}G^{\alpha\beta}\eta_{\alpha\beta}\bigr)}{\partial G^{\mu\nu}}
  =-\frac{2}{\rho}\Bigl(\eta_{\mu\nu}-\tfrac14G_{\mu\nu}G^{\alpha\beta}\eta_{\alpha\beta}\Bigr),
\]
traceless and free of derivatives (exact). At a constant block it changes at first order along constant directions
with \(\delta\rho=0\), on which the area change vanishes (exact rational examples), so it is not the required term.

These statements are for the setting and hypotheses of the preceding paragraph, with, for the first candidate, the
local expansion for every background of the family and every ball. They do not compute an excited state or a change of
covariance with the required moment, do not identify \(T^{\mathrm{op}}_{\mu\nu}\) with \(c\,\mathfrak S/(2\pi)\), do
not treat terms of order \(\LUV^2\) in the one-loop action or the equation it modifies, and do not derive
Assumption~\ref{ass:EE} or the coefficient \(c\), whose value depends on Problem~F.
Problem~B remains open and PROGRAMME CONDITIONAL.
```

- **Labels used.** Each is defined once: eq:first-law, ass:EE and prop:ward (ch06), and eq:Smatrix (ch03). eq:first-law-zero is **no longer referenced**. There are no new labels, no citations and no bib change.
- **Stale passages elsewhere:** none. Item 265's "no such term is computed here" stays true.
- **F4 is not addressed in this package.** F4 is the PRIOR-CLAIM-ERROR in the ch06/ch07/appB remainder orders. F1 removes this payload's reliance on eq:first-law-zero's remainder; F4 itself is a separate item.

### r1 -> r2 diff table

| Change | Location (r2 source lines) | Finding |
|---|---|---|
| "the terms odd in \(r\)" → "the terms of odd degree in these coordinates" (verbatim snippet), re-wrapped | L9-11 | F2 (minor) |
| "In the form~\eqref{eq:first-law-zero} of Assumption~\ref{ass:EE}, ... requires a term of the state whose first-order change cancels ..." → "Under Assumption~\ref{ass:EE}, ... therefore requires a further first-order contribution of the state to \(\delta S_D\) that cancels ..." (verbatim snippet) | L18-20 | F1a (major) |
| "A term carried by \(\rho\) ... is therefore zero at first order; a balancing term requires ..." → "Where \(\rho\) and the torsion are carried ..., their first-order change therefore contributes nothing to \(\delta S_D\), although their local energy changes; a balancing contribution requires ..." (verbatim snippet) | L32-34 | F1b (major) |
| "its metric stress, defined as for" → "its metric stress as a function of \(G\) alone, defined as for" | L37-38 | F7 (optional; adopted) |
| "do not derive the coefficient \(c\), whose value depends on Problem~F, or Assumption~\ref{ass:EE}." → "do not derive Assumption~\ref{ass:EE} or the coefficient \(c\), whose value depends on Problem~F." (verbatim snippet) | L49-50 | F3 (minor) |
| Open avenue 1 rescoped: the item-264 cut moved into candidate (i)'s class, and the avenue scoped against ch06 L80-82 and L261-264 | proposal only | F5 |
| G2 acknowledged as zero by construction; the analytic product-of-unitaries argument adopted; non-Gaussian check `displacement_product_r2.py` added | proposal and pack | F6 |
| Milestone M2 recorded, with the class as in the review-r1 Scope | proposal only | verdict line |
| No change to ch06, ch07 or appB | n/a | F4 (separate item) |

The payload has no other changes. `diff payload_src_r1.tex payload_src_r2.tex` shows exactly five hunks: L9-11, L18-20, L32-34, L36-38 and L48-50.

## Verification scripts

All files are in `proposals/266-b-state-term-balance/`. The r1 files are kept and unchanged.

| Script | Checks | Expected invariant output |
|---|---|---|
| `chm_moment.py`, `tree_stress.py`, `gaussian_first_law.py` (r1, unchanged) | as in r1 | as in r1 (the gatekeeper found the outputs byte-identical) |
| `displacement_product_r2.py` → `displacement_product_r2_out.txt` | F6: S_D is invariant under a product displacement for non-Gaussian pure and mixed states, n = 8 and n = 14, with an entangling beam-splitter tooth | every "after displacement" difference is at most 1e-15; every "TOOTH beam splitter" difference is at least 2e-02 |
| `make_payload_r2.py` → `make_payload_r2_out.txt` | the checks listed below | see the reproduction pack |
| kit `cert` → `cert_r2_out.txt` | out-of-repo compile | `CERT PASS` |

`make_payload_r2.py` checks, in order:

- **PRE pin.**
- **Snippet provenance.** Each old and new string of the review-r1 snippets occurs verbatim exactly once, in backticks, in review-r1.md.
- **Guard teeth.** Every replaced snippet and every forbidden phrase occurs in the r1 source.
- **Snippet check.** Each new string is present exactly once (whitespace-normalised), and no old string is present. There is one positive control per snippet, which restores the r1 wording.
- **F7 clause** present.
- **Forbidden phrases.** Seven withdrawn phrases must be absent, each with a positive control: `terms odd in \(r\)`, `requires a term of the state`, `is therefore zero at first order`, `a balancing term requires`, `depends on Problem~F, or`, `eq:first-law-zero`, `A term carried by`.
- **Kit guards**, with 22 CTRL-FIRED controls.
- **Own guards, with positive controls:**
  - the html-entity guard;
  - backslash survival, with two controls (`\zeta` dropped, and `\rho` turned into a CR);
  - the quote check (6 quotes);
  - source line length.
- **Splice** and an independent recomputation of POST.

### Reproduction pack

Run from the repository root:

```
python proposals/266-b-state-term-balance/displacement_product_r2.py
python proposals/266-b-state-term-balance/make_payload_r2.py
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/266-b-state-term-balance/appH-spliced-r2.tex --probe "three terms that do not balance it"
```

Expected generator lines:

```
PRE 6f43d09160d8c32a2de68688978f2a1cd94162cc 1520568 anchor line 3663
review-r1 Corrected snippet: F1a F1b F2 F3 old/new strings found verbatim (count 1 each)
r1 contains every replaced snippet and every forbidden phrase: OK
snippet-check: CLEAN (F1a F1b F2 F3 present verbatim, r1 wording absent; F7 clause present; 7 forbidden phrases absent)
CTRL-FIRED snippet F2 / F1a / F1b / F3 (r1 wording restored)   [4 lines]
CTRL-FIRED forbidden-phrase x 7
payload guards: CLEAN
CTRL-FIRED bom, bare-lf, bare-cr, control-byte, double-blank, trailing-ws, label:no-such-label-kit, display-balance,
  inline-balance, brace-balance, long-inline, non-ascii, start, closer, closer-count, closure-claim, process-language,
  new-label, escape-tail, inline-split, double-backslash-cmd, orphan-name   [22 lines]
CTRL-FIRED html-entity (own guard)
backslash survival: OK 125 commands
CTRL-FIRED backslash-survival
CTRL-FIRED backslash-survival (\rho -> CR)
quote-check: CLEAN 6 quotes
CTRL-FIRED quote-check (8pi/15 injected)
source lines <= 120 B (header exempt): OK
INS 8f0855bd1a2ca672bbb9d6e94569fb4435da3586 4428 B CRLF 52 bare LF 0 bare CR 0 ASCII True BOM False
POST 85ed18dc29cb0a38d499d0f9831d4d2f8344acca 1524996 B; anchor now line 3715 ; payload lines 3663 - 3714
POST independent sha1 85ed18dc29cb0a38d499d0f9831d4d2f8344acca len 1524996
```

**Independent POST.**

- `pre.replace(anchor, payload + anchor, 1)` equals `pre[:i] + payload + pre[i:]`, with sha1 85ed18dc29cb0a38d499d0f9831d4d2f8344acca.
- The length is 1,520,568 + 4,428 = 1,524,996 B.
- PRE has `\r\n\r\n` immediately before the anchor, and the payload ends `CONDITIONAL.\r\n\r\n`, so the blank-line join is preserved.

**CERT (`cert_r2_out.txt`):**

- pdflatex/bibtex/pdflatex/pdflatex rc = [0, 0, 0, 0].
- Undefined citations 0, undefined references 0, multiply defined 0, bibtex warnings 0.
- Overfull: total 0, above 2pt 0, max 0.000pt.
- 625 pages; probe count 1.
- The diff-check control FIRED, and the scratch trees were removed.
- `CERT PASS`.

**Off-default values for the gatekeeper.** In `displacement_product_r2.py`, vary n (for example 20), the amplitudes sa and sb, the beam-splitter angle and the rank of the mixed state.

## Decisions Taken

- **D6 (F7): adopted.**
  - Reasons: the clause fits the existing sentence at no cost; it makes explicit how the density is extended off the constrained set G = −ω²; and it describes exactly the function that `tree_stress.py` differentiates.
  - Rejected: leaving it implicit. That is correct, but it relies on the reader parsing the displayed density.
- **D7 (F5): avenue 1 rescoped to the reading where the subsystem entropy functional differs, not an excited state.**
  - Reasons: ass:EE and def:allowed restrict to locally vacuum-like variations, and item 264 puts the full-measure cut inside candidate (i). So the only within-core room that favours the infrared / full-GR derivation is an ass:EE entropy that is a matrix-algebra subsystem entropy distinct from the doubled-chart replica entropy.
  - Rejected: a generic "excitation" route, which conflicts with ch06 L261-264.
  - Rejected: widening def:allowed. That is a core change and is not proposed.
- **D8 (F6): adopted.** The analytic product-of-unitaries argument is the evidence for (ii), and a non-Gaussian check is added. `gaussian_first_law.py` is not rewritten, because r1 is pinned. Its G2 is documented here as an energy-side check only.
- **D9 (F4): kept out of this package**, as dispatched. This package only removes its own reliance on the remainder.

## Milestone assessment

**M2 (recorded, as classified by the gatekeeper in review-r1).** This is a bounded no-go, with the class taken from the review-r1 Scope.

- **Class (hypotheses):**
  - item 265's class: H1-H8 and the two-jet qualifier;
  - the local expansion for every background of the family and every ball;
  - constant proper-time limits;
  - ass:dictionary, ass:emergent-op and ass:lorentzian;
  - c ≠ 0.
- **Results within this class:**
  - (i) The reduced states of the one-loop Gaussian vacua of the varied backgrounds have no ΛUV² term beyond c·δA_G. This includes the item-264 full-measure cut.
  - (ii) Displacements of the mean contribute nothing to δS_D, for any state.
  - (iii) The tree-density stress, as a function of G alone, is not the compensator.
- **Consequence.** Within this class, ass:EE fails for the vacuum family at order ΛUV²ℓ⁴ on the tested directions with δ𝔖_nn(p) ≠ 0.
- **What it rules out:** the vacuum-family and classical-configuration readings of item 265's "other terms of δS_D".
- **What it does not rule out:**
  - a subsystem entropy distinct from the replica entropy;
  - replica selection;
  - H4;
  - configuration-dependent limits.

M3 belongs to F4, which is a separate item. This is not a breakthrough.

## Status-label recommendation

The critical-path set (ch17 L700-712 and the ledger) is A, B, C, D1, E, F, G-derived and N. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change is proposed.

## Author decision needed

None in this package. F4 is routed separately as a PRIOR-CLAIM-ERROR item.

## Remaining open step

**Missing step:** δS_D = 0 on fixed-volume variations (appH L2225-2234). About nonconstant backgrounds at order ΛUV², it requires a contribution to δS_D whose integral is −2π∫ζ δ[(c/2π)𝔖_nn]. The avenues below are ranked derivation-first.

1. **A matrix-algebra subsystem entropy distinct from the doubled-chart replica entropy (positive-aimed; touches A).**
   - Task: compute the first-order ΛUV² change, on item-265 directions about nonconstant backgrounds, of either the Jordan-cut MI area term at fixed G-separation (L3285) or the item-253 transported-tip cover in the Poisson limit.
   - Success: the change equals c·δA_G|_V minus the required integral, or it vanishes on these directions.
   - Constraints: the state must stay locally vacuum-like (ch06 L80-82, L261-264); only the functional differs. The item-264 cut is not an example, because it lies in class (i).
   - What transfers from this package: C2 and C3 (the target integral) and C5 (mean shifts are excluded).
2. **Replica selection at (6, 2) (positive-aimed; F-coupled).** On the smooth replica c^sm = 0, so the defect vanishes identically. This first needs the Dirac extension of item 257's local expansion.
3. **H4: the background equation modified at order ΛUV² (F-gated).** At (6, 2), N_tot = κ_X = 0.
4. **The Lorentzian sign of the first-law form** (ass:lorentzian; E-gated).
5. **Record only:**
   - cell-count limits, which cannot reach the torsion part;
   - the sudden state, which is case (ii);
   - the two-jet extension.

**Separate item:** F4, the remainder orders in ch06/ch07/appB (M3).

## Special instructions for the gatekeeper

- **Check the payload wording.**
  - F1a, F1b, F2 and F3 should be your snippets verbatim. The generator checks this mechanically against review-r1.md.
  - eq:first-law-zero should no longer be referenced.
  - F7's clause should be the only wording change that is not one of your snippets.
- **Re-run the build checks.** Re-run the pack and recompute POST independently. Confirm the certificate shows 0 undefined references and 0 Overfull boxes above 2pt.
- **The payload must not assert any of the following:**
  - T^op = (c/2π)𝔖;
  - that a compensator exists;
  - the Euclidean/Lorentzian sign;
  - anything for Dirac sectors;
  - any value of c.
- **Scope.** F4 is out of scope for this package.
