# Proposal 305-a-corrections-bundle, round 2

(Proposed ordinal 218. This round answers review-r1, whose verdict was ACCEPT WITH REQUIRED REVISIONS: F1 major, F2 minor and optional.)

## Change from r1

- **F1 (major), addressed.** The A4 NEW text is now the review's "Corrected snippet", byte for byte. The clause "and its transformation law, Equation~\eqref{eq:Phi-transform}, which Presentation~B puts in by hand" is gone.
  - I agree with the finding. In eq:Phi-transform, Φ ↦ ΩΦΛ, the right factor Λ is the local-Lorentz transformation that ch03 L285-289 describes as put in by hand "so that a vierbein can exist". Deriving it is D1 content (ch17 item 4).
  - `ass:dictionary` does not contain it: eq:dictionary involves only D^ν, acting on I. The accepted 302 r3 definition of (Φ) ("carrier of Φ^I_A and of its left action") and the author decision A-302-2 do not contain it either.
  - r1 therefore added an unrecorded A→D1 requirement, contrary to its own premise.
  - I checked the snippet in context (POST L3149-3155): "that assumption" refers to `ass:dictionary` in route (a), and the sentence parses. I found no error in the snippet.
- **F2 (minor, optional), taken.** C1 now reads "term on a constant non-degenerate background is a negative multiple of the". Reasons:
  - C1 speaks of "the cone of K" with K = ΘηΘ. That cone, with K congruent to η and of signature (1,3), exists only for non-degenerate Θ. Item 216's own hypothesis (appH, item-216 paragraph, first sentence) is "constant, real and non-degenerate".
  - The qualifier therefore makes C1 accurate on its own, without relying on the cited paragraph.
  - The zero transverse background is not added. It is recoverable from the cited paragraph, and adding it would lengthen C1 with no gain in accuracy for the claim C1 makes.
  - Cost: the ch03 POST pin changes from cc0ae669… / 38951 to b6998ecd… / 38966 (+15 B).
- **A1, A2a, A2b and A3** are byte-identical to r1. Every OLD is unchanged. A generator guard enforces this and has positive controls.
- Diff: `diff_r1_r2.txt`. It shows two hunks in `edits_src` and one hunk in each spliced file.

## Result

No new mathematics. The package makes six exact in-line edits that record accepted results or author decisions:

- **Part 1 (A-302-2), revised.** Route (a) of A's Missing step now names the obligation, already contained in the existence clause of `ass:dictionary`, to supply the Presentation-A carrier of Φ^I_A, that is, its origin in the matrix model, with its left action in eq:Dmu-Phi.
  - No transformation law and no Λ is named. Route (a) is neither narrowed nor made stricter.
- **Part 2 (304 routing).** This part is unchanged from r1. Pointers from the free/Poisson lemma and the General sector go to the item-217 paragraph:
  - the diamond branch is excluded for ad(−iK_0) at constant Θ;
  - step 1 holds for R_a with the wedge charge in Euclidean continuation, with inputs;
  - the diamond antecedent fails in that class;
  - the matching for the adapted half-spaces is an exception.
- **Part 3 (A-303-1).** This part is unchanged from r1 apart from F2:
  - ch03 at eq:Smatrix records the weight e^{iS_matrix} at the printed sign, as Section E uses it;
  - it states that this weight is the complex conjugate of the e^{iS_L} orientation, by direct computation (item 216) on a constant non-degenerate background;
  - "IKKT / reduced-Yang--Mills kinetic term" is replaced.

No status, priority or completion line changes. A guard checks this: 113 status-bearing lines in appH are identical before and after.

## Target and status

- **Problem A** (appH, Ledger label, verbatim): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- **Original target:** the ch17 Problem A item. Either `ass:dictionary` is derived, or the chains of the other critical-path problems are re-derived without it.
- **Critical-path set** (ch17 L714-742 and the appH ledger): A, B, C, D1, E, F, G-derived, N. No discrepancy.
- **Classification:** corrections and pointers. Nothing is DERIVED. The content pointed to is items 216 and 217, which are PROGRAMME-CONDITIONAL or established within their class.

## Source reading

**Digest plus targeted reads; not a full scan.** The gatekeeper's carried-forward 3(c) scan (review-r1) covers this round. The only chapter file that changed is the target itself, and both PRE pins were re-hashed live this round:
- appH `8cab784b302aa18d09cf4d3a52c5c3744088bac3` / 1735660;
- ch03 `97f4fd9c3ea626606767870ccb8d7a672147d0ac` / 38011.

Re-read this round:
- review-r1 in full;
- the item-216 paragraph (appH, "Overall sign of the tree-level transfer…"), its hypothesis sentence for F2;
- A's Missing step in the POST file (L3148-3160).

The reads behind r1 (proposal-r1 "Source reading") are unchanged and still apply. No files were unreadable.

## Research and reasoning

The reasoning for Parts 1-3 is the same as proposal-r1, except for the A4 wording.

**Revised A4.** The obligation that is named, the carrier of Φ^I_A with its left action, is exactly the 302 r3 definition of (Φ) ("the Presentation-A carrier of Φ^I_A and of its left action") and the author's gloss ("the Presentation-A matrix origin of Phi^I_A").
- Any derivation of `ass:dictionary` must produce the Φ^I_A whose existence it asserts. The left action in eq:Dmu-Phi is the I-index Ω covariance that eq:dictionary already uses through D^ν.
- So nothing in the assumption is lost when the eq:Phi-transform clause is dropped.
- Whether the right (Λ) factor can be derived stays where it belongs, with D1 (ch17 item 4; ch03 L285-289). It is neither added to route (a) nor removed from D1.

**F2 sign chain, unchanged.**
- S_φ = +(8π²g²)⁻¹∫ρK∂f∂f, with K = Θ̄ηΘ̄ congruent to η, needs det Θ̄ ≠ 0. The positive-energy form on the cone of K is −ρK∂f∂f.
- S_φ is therefore a negative multiple of it, and e^{iS_φ} is the conjugate of the e^{iS_L} orientation.
- The added word "non-degenerate" only states that hypothesis.

Literature: none added, and no `\cite`.

## Claim classification

As in r1, with A4 narrowed:
- **A4:** a restatement of an obligation contained in `ass:dictionary`'s existence clause (established reading). (Φ) itself is unresolved.
- **A1:** an exact exclusion within item 217's class (established).
- **A2b and A3:** conditional on OS reconstruction, the time-zero/wedge equality and BW. A3's geometric identification is conditional on `ass:emergent-op`.
- **C1:**
  - the weight is a convention recorded as Section E uses it (input);
  - the conjugate orientation is an established direct computation in item 216's class (tree level, second order, constant non-degenerate background, zero transverse background);
  - "does not supply the sign" is an established negative scope statement.

## Proposed changes

Every edit is an exact Replace/with. Each OLD occurs exactly once in PRE, and each NEW exactly once in POST. CRLF is used in the file; the blocks below show LF. The source of truth is `edits_src_r2.txt`.

### File `chapters/appH-microscopic-proofs.tex` (PRE 8cab784b… / 1735660 → POST 29a4deabb3974a59be67bb13c6a679c756ceb59c / 1737225)

**A4 (Part 1, revised), live L3130 (POST L3152), route (a) of A's Missing step.**

Replace:
```latex
limit and the error at each order in \(\Theta\); or (b)~a
```
with:
```latex
limit and the error at each order in \(\Theta\), and that supplies the
Presentation-A carrier, that is the origin in the matrix model, of the
field \(\Phi^I{}_A\) whose existence that assumption asserts, with its
left action in Equation~\eqref{eq:Dmu-Phi}; or (b)~a
```
- Kept: every existing word of route (a), and all of route (b).
- The `;` after `\(\Theta\)` reappears before "or (b)". This is a pure insertion.
- Not named: eq:Phi-transform, a transformation law, Λ, Presentation B.

**A1, A2a, A2b, A3 (Part 2).** These are byte-identical to r1. See proposal-r1 "Proposed changes" or `edits_src_r2.txt`, edits A1, A2a, A2b and A3. Live lines: L35, L50, after L57, and L78-79.

### File `chapters/ch03-matrix-action.tex` (PRE 97f4fd9c… / 38011 → POST b6998ecd6eb7b822335dc03a2cbe758dcf1c4eeb / 38966)

**C1 (Part 3), live L158.** This is the r1 text with F2 applied.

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
term on a constant non-degenerate background is a negative multiple of the
positive-energy kinetic form built on the cone of
\(K^{\alpha\beta}=\Theta^{\mu\alpha}\eta_{\mu\nu}\Theta^{\nu\beta}\)
(Section~\ref{sec:status-A}, paragraph on the overall sign of the
tree-level transfer of the quartic term). This fixes the convention of
the weight and does not supply the sign required by
Assumption~\ref{ass:dictionary}.
On a
background
```
The declared DROP is "IKKT / reduced-Yang--Mills kinetic term."

**Labels used.** These are the r1 set minus eq:Phi-transform, all defined once each: eq:Dmu-Phi, eq:Smicro, ass:emergent-op, ass:dictionary, sec:status-A, sec:status-E, app:seeley-dewitt. The cert shows 0 undefined references. There is no new `\label`, no `\cite` and no BibTeX.

**Stale passages:** none. This is unchanged from r1. The ch17 mirror is not owed (review-r1 "ch17 routing").

## Verification scripts

- `edits_src_r2.txt`: LF source of the six edits.
- `make_payload_r2.py`: the generator, carrying all r1 guards and controls. Its output is in `make_payload_r2.out`. New in r2:
  - an r1-identity guard: A1, A2a, A2b and A3 are byte-identical to `edits_src_r1.txt`, every OLD is unchanged, and C1 equals r1 with only the F2 substitution. Controls are an A3 mutation and a C1 mutation, and both fire.
  - an A4 guard: NEW equals the review-r1 Corrected snippet exactly, as a pure insertion before "; or (b)~a". A forbidden-phrase guard checks for `eq:Phi-transform`, "transformation law", "by hand" and `Presentation~B`. Controls: the r1 A4 text is rejected, and an injected `\eqref{eq:Phi-transform}` is rejected. Both fire.
- `appH-microscopic-proofs-spliced-r2.tex` and `ch03-matrix-action-spliced-r2.tex`: the POST files.
- `cert-r2.log`: the out-of-repo compile certificate.
- `diff_r1_r2.txt`: the r1→r2 differences in the source and in both spliced files.

**Reproduction pack** (from the repository root):
```
python proposals/305-a-corrections-bundle/make_payload_r2.py
```
Expected invariant lines (as in `make_payload_r2.out`):
```
PRE re-hash OK chapters/appH-microscopic-proofs.tex 8cab784b302aa18d09cf4d3a52c5c3744088bac3 / 1735660
PRE re-hash OK chapters/ch03-matrix-action.tex 97f4fd9c3ea626606767870ccb8d7a672147d0ac / 38011
edits parsed: 6 (A4, A1, A2a, A2b, A3, C1)
r1-identity guard: A1 A2a A2b A3 byte-identical to r1, all OLD unchanged, C1 = r1 + F2 only; CTRL-FIRED r1-identity x2
A4 guard: NEW == review-r1 Corrected snippet; pure insertion before "; or (b)~a"; forbidden phrases absent (...); CTRL-FIRED A4 x2 (...)
keep-text guard (OLD = P+DROP+S, NEW = P+X+S): all 6 OK; CTRL-FIRED keep-text x6
payload guards: CLEAN   (x6)
replace_once x6 OK; each NEW occurs exactly once in POST
CRLF preservation: PRE and POST pure CRLF; CRLF delta accounted
status guard chapters/appH-microscopic-proofs.tex: 113 status-bearing lines identical
CTRL-FIRED status-guard x2
Problem-A ledger-label block byte-identical at same offset (625 B)
chapters/appH-microscopic-proofs.tex POST 29a4deabb3974a59be67bb13c6a679c756ceb59c 1737225 B  (delta +1565)
chapters/ch03-matrix-action.tex POST b6998ecd6eb7b822335dc03a2cbe758dcf1c4eeb 38966 B  (delta +955)
ALL GUARDS PASS
```
- `grep -c CTRL-FIRED make_payload_r2.out` gives 135, and `grep -c DEAD` gives 0. That is r1's 133 plus the two new summary lines.
- The appH POST equals the gatekeeper's indicative pin, 29a4deab… / 1737225.

**Certificate:**
```
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/305-a-corrections-bundle/appH-microscopic-proofs-spliced-r2.tex chapters/ch03-matrix-action.tex=proposals/305-a-corrections-bundle/ch03-matrix-action-spliced-r2.tex --probe "the origin in the matrix model" --probe "IKKT-type commutator-squared term" --probe "An exception is the class" --probe "diamond antecedent of the lemma" --probe "see below). Nor is the statement" --probe "non-degenerate background"
```
Obtained (`cert-r2.log`):
```
29a4deabb3974a59be67bb13c6a679c756ceb59c chapters/appH-microscopic-proofs.tex (1737225 B)
b6998ecd6eb7b822335dc03a2cbe758dcf1c4eeb chapters/ch03-matrix-action.tex (38966 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 690 pages, 4813007 bytes
probe x6: 1 each
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines; control FIRED
CERT PASS
```

## Decisions Taken

- **F2 taken.** "Non-degenerate" is the item-216 hypothesis that C1's "cone of K" needs. The cost is one re-pin of ch03. The alternative, keeping r1's C1, was accurate only by reference to the cited paragraph, so I rejected it. Adding "zero transverse background" as well was also rejected: it is recoverable from the citation, and it does not affect the claim C1 states.
- **Corrected snippet adopted verbatim.** I found no error in it.
- **Λ / eq:Phi-transform stays a D1 obligation.** It is not routed into A. This keeps A's route (a) exactly as wide as `ass:dictionary`, which favours closing A without importing a D1 premise.
- All other r1 decisions are unchanged.

## Milestone assessment

Routine. Corrections and pointers only.

## Status-label recommendation

- Critical-path list: A, B, C, D1, E, F, G-derived, N.
- Problem A is unchanged: OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL.
- No change is proposed.

## Author decision needed

None.

## Remaining open step

This is unchanged from r1:
- route (a) of Problem A still needs (M), (K), (H), (W), (C), (Err) and (Φ);
- route (b) still needs sub-problems 1 and 2. Item 217 bounds only the constant-block, Gaussian, inner class.

Open avenues from 217: H3 (reflection positivity under the inner π-rotation) and H5 (non-inner generators, STRUCTURAL). Deriving the right Λ factor of eq:Phi-transform remains D1 content.

## Special instructions for the gatekeeper

- **Verify F1.** A4 NEW must equal the Corrected snippet byte for byte. Nothing in A4 may name eq:Phi-transform, a transformation law, Λ or Presentation B.
- **Verify F2.** C1 differs from r1 only by "non-degenerate ". The C1 sign chain is unchanged.
- **Verify identity.** A1, A2a, A2b and A3 must be byte-identical to r1. `diff_r1_r2.txt` shows exactly 2 source hunks.
- **Pins.**
  - appH POST: 29a4deabb3974a59be67bb13c6a679c756ceb59c / 1737225, as indicated in the review.
  - ch03 POST: b6998ecd6eb7b822335dc03a2cbe758dcf1c4eeb / 38966. This is new because of F2.
- **Must not be asserted:** everything listed in proposal-r1, plus any A→D1 dependency.
