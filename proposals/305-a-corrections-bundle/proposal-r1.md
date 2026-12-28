# Proposal 305-a-corrections-bundle, round 1

(Proposed ordinal 218. Corrections package: Part 1 authorised by the author decision on 302 (A-302-2); Part 2 required by review 304-r1/r2 "Stale-text routing"; Part 3 authorised by the author decision on A-303-1.)

## Result

No new mathematics. This package makes six exact in-line edits that record already-accepted results or author decisions at the passages they bear on:

- **Part 1 (A-302-2).** A's Missing step, route (a), now names an obligation that was already implicit in the existence clause of `ass:dictionary`. Route (a) must supply the Presentation-A carrier of Φ^I_A, that is, its origin in the matrix model, together with its left action (eq:Dmu-Phi) and its transformation law (eq:Phi-transform).
- **Part 2 (304 review routing).** Three conditional passages of the free/Poisson lemma and the General-sector paragraph get pointers to the item-217 paragraph. Within its class:
  - the diamond branch is excluded for the adjoint action of −iK_0 at constant Θ;
  - the first step of the H_D lemma holds for the half-spaces R_a with the wedge charge (Euclidean continuation, with inputs);
  - the lemma's diamond antecedent fails;
  - the symbol-to-geometric-field matching is now carried out for the adapted half-spaces.
- **Part 3 (A-303-1 authorised correction).** ch03 at eq:Smatrix now states three things:
  - the weight e^{iS_matrix} with the printed sign, as used by Section E definition (A);
  - that this orientation is the complex conjugate of the e^{iS_L} orientation of eq:Smicro, by the direct computation of item 216, with no literature attribution;
  - the L158 phrase "IKKT / reduced-Yang--Mills kinetic term" is replaced so that it no longer implies the positive-energy reduced-YM orientation.

No status, priority or completion line changes; a guard checks this. Problem A remains OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL.

## Target and status

- **Problem A** (appH L12-19, verbatim): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." Original target: the ch17 Problem A item (ch17 L721-723): `ass:dictionary` derived, or the chains of the other critical-path problems re-derived without it. Dependencies: E (sign / Lorentzian contraction); A gates B, C, D1, F, G-derived via `ass:dictionary`.
- **Current critical-path set**, re-derived from ch17 L716-739 and the appH ledger: A, B, C, D1, E, F, G-derived, N. Discrepancies found: none.
- **Classification of this package:** corrections and pointers only. None of the content is DERIVED or new. Every mathematical statement pointed to is the accepted item 216 or 217 text, which is PROGRAMME-CONDITIONAL in its class.

## Source reading

**Digest plus targeted reads; not a full scan.** The gatekeeper does the 3(c) scan.

Read in full:
- appH L12-100: the Ledger label, the free/Poisson lemma, the General sector;
- appH L3058-3153: item 216, item 217 and A's Missing step;
- appH L7864-7866: Section E's regulated Lorentzian integral and definition (A);
- appH L642-646: the printed left action;
- ch03 L130-240 and L276-300 (eq:Phi-transform), L335-360 (`ass:dictionary`);
- ch17 L385-410 and L716-730.

Also read:
- proposals/302 review-r3 (A-302-2) and proposal-r1/r2/r3 (the (Φ) definition);
- proposals/303 review-r1 (n1) and review-r2;
- proposals/304 review-r1 (M3, Stale-text routing) and review-r2;
- ledger L9740-9800 (author decisions on 302 and A-303-1; items 216, 217).

Live hashes before the edit:
- appH `8cab784b302aa18d09cf4d3a52c5c3744088bac3`/1735660, equal to the pin;
- ch03 `97f4fd9c3ea626606767870ccb8d7a672147d0ac`/38011.

No unreadable files. Line numbers below are live lines. The brief's "L32-33" sentence actually runs L32-35, and the insertion point is after its end at L35.

## Research and reasoning

### Part 1: (Φ) in route (a)

**Source.**
- 302 proposal-r1 L19 defines (Φ) as "the Presentation-A carrier of the field Φ^I_A and of its left action". It follows from three passages:
  - the existence clause of `ass:dictionary` (ch03 L349-350: "there exists a slowly varying field Φ^I{}_A(x)");
  - ch03 L285-289: eq:Phi-transform "is not derived from Presentation A alone; it is the additional structure that Presentation B puts in by hand";
  - appH L642-646: the printed left action −iA_μΦ is incompatible on the rank-4 point.
- 302 review-r3 L163 frames A-302-2 as adding (Φ) to route (a) in the Missing step.
- Ledger "AUTHOR DECISION on 302": "add (Phi) (the Presentation-A matrix origin of Phi^I_A) as an explicit route-(a) obligation in A's Missing step".

**Why the item is not narrowed.** A derivation of `ass:dictionary` has to produce the Φ^I_A whose existence the assumption asserts. Naming the obligation therefore adds no requirement that is not already in the target. The clause is attached to route (a) only. Route (b) and the ch17 item are untouched. ch17 L400-402 has a parallel "A derivation must specify …" sentence. It is left unchanged because the author decision names A's Missing step only, and the obligation is already implied by `ass:dictionary`. The gatekeeper may route a ch17 mirror as an optional later note. I do not propose one.

**Wording choices.**
- "Presentation-A carrier, that is the origin in the matrix model": this is the author's own gloss.
- "with its left action in eq:Dmu-Phi and its transformation law, eq:Phi-transform, which Presentation B puts in by hand": this is the 302 definition ("and of its left action") and ch03 L289 almost verbatim.

### Part 2: pointers to item 217

Each pointer restates a sentence of the integrated item-217 paragraph (appH L3089-3124) and carries its class qualifiers: constant Θ, the adjoint action, Gaussian order, Euclidean continuation, "the inputs stated there".

1. **A1 (after L35).** The lemma's "taken to have Weyl symbol equal to the classical boost/diamond Noether charge" gets the exclusion of the diamond branch for the adjoint action of −iK_0 at constant Θ, in item 217's class.
   - Source: item 217, "is not a derivation of the star product … so it is the adjoint action of no operator either; of the two charges of the free/Poisson lemma, the adjoint action of −iK_0 can therefore give, in this class, the wedge charge … and not the diamond conformal Killing charge" (the M3 clause).
2. **A2a (L50).** "Which of these charges … is not derived here" gets "(for half-spaces at constant Θ, see below)".
   - This is a pointer only, and the sentence's claim stays. In general it is still not derived.
3. **A2b (after L57, before "Mutual information follows").** Placed after the "Its error …" sentence so that "Its" keeps its antecedent. The note says that in item 217's class, for the adjoint action, step 1 holds in Euclidean continuation for the R_a with the wedge charge, with inputs, and fails in the diamond case. The H_D lemma's diamond antecedent therefore fails in that class.
   - This is review-304 routing item 2 verbatim in content.
   - "Holds … for the half-spaces R_a treated there" is the item-217 statement "Hence, for this H_quad, the adjoint action of −iK_0 generates the Euclidean continuation of the modular flow of A^J_{R_a}". That statement is PROGRAMME-CONDITIONAL on OS reconstruction, the time-zero/wedge equality and BW, which "the inputs stated there" carries.
4. **A3 (after "the free-field case.", L78).** "That matching has not been performed, even in the quadratic sector" gets "An exception is the class of the paragraph … below". In that class (R_a, constant Θ, Euclidean continuation, Gaussian order, inputs) the adjoint action recovers the flow of the wedge of the metric built from Θ, and not the diamond vector field. The new text carries item 217's own caveat that identifying that wedge with the emergent geometry uses `ass:emergent-op`.
   - "An exception", not "the only exception": no uniqueness is claimed.

**Not changed.** As review 304-r1 routes it, no change is needed to:
- the Missing step L3134-3140 (sub-problem 2 concerns the general model);
- ch06 L171-173, ch17 L395-410, appH L6175.

The "General sector" scope sentences ("not derived here", "would not be a routine specialisation") and the lemma's closing status sentence ("This records the conditional free/Poisson content of Problem~A; …") are byte-identical.

### Part 3: the eq:Smatrix weight and the L158 phrase

- **(i) Weight.** Section E definition (A) (appH L7865) uses e^{iS_b − ε Σ Tr A²}, with S_b the quartic term "of Equation eq:Smatrix" at its printed sign. Item 216 (appH L3084) calls this "the weight e^{iS} used for eq:Smatrix in the paragraph on the regulated Lorentzian integral at finite N in Section sec:status-E". The ch03 text now says "The matrix integral is weighted by e^{iS_matrix} with this sign, the weight used for the quartic term in [that paragraph]". There is no flip and no restatement of Section E.
- **(ii) Conjugate orientation.** Item 216 shows by direct computation that, at tree level and second order on a constant background (zero transverse background), S_φ = +(8π²g²)⁻¹ ∫ρK∂f∂f = −(8π²g²)⁻¹ × (the positive-energy form −ρK∂f∂f on the cone of K). So e^{iS_φ} = exp(−i c S_pos) with c > 0, the complex conjugate of the e^{iS_L} orientation (Appendix A rule S_E = −iS_L) under which eq:Smicro's kinetic term has positive energy.
  - The ch03 sentence is scoped to "the tree-level second-order part of the quartic term on a constant background".
  - It cites item 216 by section and paragraph description, `Section~\ref{sec:status-A}, paragraph on the overall sign of the tree-level transfer of the quartic term`.
  - It carries no literature attribution (SME Q2, review 303-r1 n1, review 303-r2).
  - It ends "This fixes the convention of the weight and does not supply the sign required by Assumption~\ref{ass:dictionary}", which is consistent with ch03 L232-235 and with the sign clause of `ass:dictionary` (L362-364: "the sign of the kinetic term is an independent datum of the dictionary").
- **(iii) L158.** "The first term is the IKKT / reduced-Yang--Mills kinetic term." becomes "The first term is the IKKT-type commutator-squared term, with the overall sign printed here."
  - Review 303-r1 n1: the printed sign plus e^{iS} "fits the IKKT literature form but not the positive-energy reduced-YM orientation". "IKKT-type" is kept, and "reduced-Yang--Mills" and "kinetic" are dropped.
  - "commutator-squared" matches the action's form, and `ass:dictionary`'s "quadratic commutator term" refers to the same term.
  - The second sentence of the original ("On a background satisfying eq:NC it is proportional to Tr(ΘΘ) plus fluctuation pieces.") is kept verbatim.
- **K in the ch03 sentence.** The ch03 sentence writes K^{αβ} = Θ^{μα}η_{μν}Θ^{νβ}, item 216's definition, inline (63 bytes, under the 90-byte cap), because the Definition-def:matrix-coords-ext K is built with the induced g. On a constant linear background the two agree, and writing it out avoids a forward-reference dependency.

### Literature

None added. No `\cite`; a guard enforces an empty cite set.

## Claim classification

- **Part 1 clause:** restatement of an obligation already implied by `ass:dictionary`'s existence clause (established reading of the existing text). Unresolved: (Φ) itself.
- **Part 2 pointers:**
  - the exclusion of the diamond branch for the adjoint action: established, an exact identity within item 217's class (star-product derivation criterion);
  - "step 1 holds … for R_a with the wedge charge": conditional (OS reconstruction, time-zero/wedge equality, BW);
  - identification with the emergent geometry: conditional on `ass:emergent-op`.
- **Part 3:**
  - the weight statement: a convention, recorded as used by Section E (input);
  - the conjugate orientation: established, a direct computation in item 216's class (tree level, second order, constant background, zero transverse background);
  - "does not supply the sign": established, a negative scope statement.

## Proposed changes

All edits are exact Replace/with. Each OLD occurs exactly once in PRE, and each NEW occurs exactly once in POST; the generator asserts both. Line breaks are CRLF in the file and are shown as LF here. The source of truth is `edits_src_r1.txt`.

### File `chapters/appH-microscopic-proofs.tex`

**A4 (Part 1), live L3130, inside A's Missing step (route (a)).**

Replace:
```latex
limit and the error at each order in \(\Theta\); or (b)~a
```
with:
```latex
limit and the error at each order in \(\Theta\), and that supplies the
Presentation-A carrier, that is the origin in the matrix model, of the
field \(\Phi^I{}_A\) whose existence that assumption asserts, with its
left action in Equation~\eqref{eq:Dmu-Phi} and its transformation law,
Equation~\eqref{eq:Phi-transform}, which Presentation~B puts in by
hand; or (b)~a
```
Kept: all of route (a)'s existing words; route (b) is unchanged. The only removed character is the `;` after `\(\Theta\)`, which reappears before "or (b)".

**A1 (Part 2), live L35, free/Poisson lemma, after the "taken … boost/diamond Noether charge (Moyal …)" sentence.**

Replace:
```latex
degree \(\le 2\)). For a Rindler wedge, the Bisognano--Wichmann
```
with:
```latex
degree \(\le 2\)). For the adjoint action of \(-\mathrm iK_0\) at constant
\(\Theta\), the diamond branch of this reading is excluded in the class of
the paragraph on the modular group of the Jordan-cut algebra of a
half-space below, where the conformal Killing flow of a double cone is
the adjoint action of no operator. For a Rindler wedge, the Bisognano--Wichmann
```

**A2a (Part 2), live L50.**

Replace:
```latex
which \(H_{\mathrm{quad}}\), is not derived here. Nor is the statement
```
with:
```latex
which \(H_{\mathrm{quad}}\), is not derived here (for half-spaces at
constant \(\Theta\), see below). Nor is the statement
```

**A2b (Part 2), live L57-58, between "… is an unproved estimate." and "Mutual information follows …".**

Replace:
```latex
is an unproved estimate.
Mutual information follows
```
with:
```latex
is an unproved estimate.
In the class of the paragraph on the modular group of the Jordan-cut
algebra of a half-space below, and for the adjoint action of
\(-\mathrm iK_0\), the first of these two steps holds in Euclidean
continuation, with the inputs stated there, for the half-spaces
\(R_a\) treated there and the wedge charge, and fails in the diamond
case, since no \(H_{\mathrm{quad}}\) gives the diamond conformal
Killing flow; the diamond antecedent of the lemma on \(H_D\) therefore
fails in that class.
Mutual information follows
```
The lemma's closing sentence "This records the conditional free/Poisson content of Problem~A; it remains dependent on the free-field theorems cited above and on the two steps not derived here." is unchanged.

**A3 (Part 2), live L78-79, General sector.**

Replace:
```latex
the free-field case. The
estimate,
```
with:
```latex
the free-field case.
An exception is the class of the paragraph on the modular group of
the Jordan-cut algebra of a half-space below: for the half-spaces
\(R_a\) at constant \(\Theta\), in Euclidean continuation, at the
Gaussian order and with the inputs stated there, the adjoint action
of \(-\mathrm iK_0\) recovers the flow of the wedge of the metric built
from \(\Theta\), whose identification with the emergent geometry uses
Assumption~\ref{ass:emergent-op}, and does not recover the diamond
vector field.
The
estimate,
```

### File `chapters/ch03-matrix-action.tex`

**C1 (Part 3), live L158, the sentence directly after eq:Smatrix.**

Replace:
```latex
The first term is the IKKT / reduced-Yang--Mills kinetic term. On a
background
```
with:
```latex
The first term is the IKKT-type commutator-squared term, with the
overall sign printed here. The matrix integral is weighted by
\(e^{\mathrm iS_{\mathrm{matrix}}}\) with this sign, the weight used
for the quartic term in the paragraph on the regulated Lorentzian
integral at finite \(N\) in Section~\ref{sec:status-E}. This
orientation is the complex conjugate of the orientation
\(e^{\mathrm iS_L}\) of Appendix~\ref{app:seeley-dewitt}, under which
the kinetic term of~\eqref{eq:Smicro} below has positive energy: by
direct computation, the tree-level second-order part of the quartic
term on a constant background is a negative multiple of the
positive-energy kinetic form built on the cone of
\(K^{\alpha\beta}=\Theta^{\mu\alpha}\eta_{\mu\nu}\Theta^{\nu\beta}\)
(Section~\ref{sec:status-A}, paragraph on the overall sign of the
tree-level transfer of the quartic term). This fixes the convention of
the weight and does not supply the sign required by
Assumption~\ref{ass:dictionary}.
On a
background
```
Removed: "IKKT / reduced-Yang--Mills kinetic term." (the declared DROP). Kept: "The first term is the …" and "On a background satisfying~\eqref{eq:NC} it is proportional to …" verbatim.

**Labels used, all verified with `scripts/label_index.py` (defined once each):**
- eq:Dmu-Phi (ch03:215), eq:Phi-transform (ch03:280), eq:Smicro (ch03:221);
- ass:emergent-op (ch08:288), ass:dictionary (ch03:346);
- sec:status-A (appH:13), sec:status-E (appH:7852), app:seeley-dewitt (appA:2).

No new `\label`, no `\cite`, no BibTeX.

**Stale passages elsewhere:** none found.
- ch17 L400-402 ("A derivation must specify …") is consistent: (Φ) is implied by `ass:dictionary`, and the author decision names A's Missing step only.
- `grep reduced-Yang` finds only ch03 L158, which is fixed here.
- `grep boost/diamond` finds L32, which is fixed here; L72, the conditional "if … were shown to recover", which is now followed by A3; and L139, an operator-norm bound remark untouched by 217.

## Verification scripts

- `proposals/305-a-corrections-bundle/edits_src_r1.txt`: LF source of the six edits (OLD / NEW / DROP).
- `proposals/305-a-corrections-bundle/make_payload_r1.py`: generator. Output is in `make_payload_r1.out`.
- `proposals/305-a-corrections-bundle/appH-microscopic-proofs-spliced-r1.tex` and `ch03-matrix-action-spliced-r1.tex`: the POST files.
- `proposals/305-a-corrections-bundle/cert-r1.log`: out-of-repo compile certificate.

**Reproduction pack**

```
python proposals/305-a-corrections-bundle/make_payload_r1.py
```
Expected invariant lines:
```
PRE re-hash OK chapters/appH-microscopic-proofs.tex 8cab784b302aa18d09cf4d3a52c5c3744088bac3 / 1735660
PRE re-hash OK chapters/ch03-matrix-action.tex 97f4fd9c3ea626606767870ccb8d7a672147d0ac / 38011
edits parsed: 6 (A4, A1, A2a, A2b, A3, C1)
keep-text guard (OLD = P+DROP+S, NEW = P+X+S): all 6 OK; CTRL-FIRED keep-text x6
payload guards: CLEAN          (x6, one per NEW fragment; kit CTRL-FIRED for every guard, 0 DEAD)
backslash survival: OK (...); CTRL-FIRED survival   (x6)
replace_once x6 OK; each NEW occurs exactly once in POST
CRLF preservation: PRE and POST pure CRLF; CRLF delta accounted
status guard chapters/appH-microscopic-proofs.tex: 113 status-bearing lines identical
status guard chapters/ch03-matrix-action.tex: 0 status-bearing lines identical
CTRL-FIRED status-guard x2
Problem-A ledger-label block byte-identical at same offset (625 B)
placement: all appH edits inside the Problem A section; A4 inside A's Missing step
chapters/appH-microscopic-proofs.tex POST ab76fe24103005ab13ad05f3ff5245a7d792f54d 1737327 B  (delta +1667)
chapters/ch03-matrix-action.tex POST cc0ae669c8eff6814c459e37e9053ca336fec04f 38951 B  (delta +940)
ALL GUARDS PASS
```
`grep -c CTRL-FIRED make_payload_r1.out` gives 133, with 0 DEAD.

- **Status guard.** It covers every line containing `Status:`, `Priority:`, `Completion:`, `CRITICAL PATH` or `PROGRAMME CONDITIONAL`, and requires PRE and POST to be identical lists. Its two positive controls (a dropped priority qualifier and a Completion→DERIVED change) both fire.
- **Keep-text guard.** For A-edits it requires OLD to be a whitespace-normalised prefix+suffix of NEW, so pure insertion. For C1 it requires OLD minus the declared DROP to satisfy the same condition.
- **Independent line diff** (difflib, live vs spliced):
  - appH: 5 hunks, at L35, L50, L58 (insert), L79 and L3130;
  - ch03: 1 hunk at L158.

**Certificate:**
```
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/305-a-corrections-bundle/appH-microscopic-proofs-spliced-r1.tex chapters/ch03-matrix-action.tex=proposals/305-a-corrections-bundle/ch03-matrix-action-spliced-r1.tex --probe "the origin in the matrix model" --probe "IKKT-type commutator-squared term" --probe "An exception is the class" --probe "diamond antecedent of the lemma" --probe "see below). Nor is the statement"
```
Obtained (`cert-r1.log`):
```
ab76fe24103005ab13ad05f3ff5245a7d792f54d chapters/appH-microscopic-proofs.tex (1737327 B)
cc0ae669c8eff6814c459e37e9053ca336fec04f chapters/ch03-matrix-action.tex (38951 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 690 pages, 4813291 bytes
probe x5: 1 each
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines; control FIRED
CERT PASS
```
A first certificate run (`cert-r1-probefail.log`, kept for audit) had identical compile results (0 undefined, 0 Overfull, 690 pages) and failed only on the probe string "Presentation-A carrier". That text was hyphenated across a line break in the PDF, and the kit's de-hyphenation turns "Presentation-A" there into "PresentationA". The probe was replaced by "the origin in the matrix model" from the same clause. The spliced files were byte-identical across the two runs.

## Decisions Taken

- **Placement of A2b** after "… unproved estimate.", not directly after the "Which … not derived here." sentence. Inserting there would break the "Nor is the statement …" continuation and the antecedent of "Its error". A2a carries a short pointer at the original sentence instead. Rejected alternative: rewriting the "Which … not derived here" sentence, since the brief says pointers only.
- **A3 as a following sentence ("An exception is …")**, not an edit of "That matching has not been performed". The original sentence stays intact, as the brief requires, and the exception is not claimed to be unique.
- **Part 1 scope:** appH only. The ch17 L400-402 mirror is not edited because the author decision names A's Missing step.
- **K written inline in ch03 C1** rather than citing Definition def:matrix-coords-ext, whose K uses the induced g. This keeps the claim within item 216's definition.
- **No "KNT" or literature name in C1**, per SME Q2 and the review notes.

## Milestone assessment

Routine. Corrections and pointers only; no new derivation.

## Status-label recommendation

- Current critical-path list (ch17 L716-739 and the appH ledger): A, B, C, D1, E, F, G-derived, N.
- Affected label: Problem A, unchanged (OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL).
- No label change is proposed.

## Author decision needed

None. All three parts carry an author decision or a required review routing. A-303-1 (the orientation flip) stays open as the author decided. C1 explicitly does not flip anything.

## Remaining open step

Problem A is unchanged:
- route (a) still needs (M), (K), (H), (W), (C), (Err) and (Φ);
- route (b) still needs sub-problem 1 (the algebra on nonconstant backgrounds) and sub-problem 2 (the general-model identification with H_D or U_ent). Item 217 bounds only the constant-block, Gaussian, inner class.

Open next avenues from 217:
- H3, reflection positivity under the inner π-rotation;
- H5, non-inner generators (STRUCTURAL).

## Special instructions for the gatekeeper

- **3(c) full scan required.** The edits sit next to the status and scope passages of Problem A, and C1 states a convention in ch03.
- **Check that nothing is narrowed or strengthened:**
  - A4 adds no requirement beyond `ass:dictionary`'s existence clause;
  - A1, A2b and A3 carry item 217's class qualifiers (constant Θ, adjoint action, Euclidean continuation, Gaussian order, inputs, `ass:emergent-op`);
  - C1's conjugation claim is scoped to item 216's class.
- **Must not be asserted:** a first modular identification; route-(b) progress beyond the constant block; the rank-4 comparison 2π(−iK_0) = −lnΔ (304 m5); any literature attribution of the orientation; any flip of eq:Smatrix.
- **Re-check C1's sign chain** against item 216 (appH L3062-3087): S_φ = +(8π²g²)⁻¹∫ρK∂f∂f, and the positive-energy form is −ρK∂f∂f. The result is therefore a negative multiple, and e^{iS} is the conjugate orientation.
