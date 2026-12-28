# Proposal 303-a-t1-0-sign-s, round 2 (proposed ordinal 216)

## Result

Unchanged mathematics from round 1. **s = −1** under the book's printed conventions: on a constant, real, non-degenerate central Θ̄, with the transverse background coordinates vanishing, the tree-level quadratic transfer of the plain eq:Smatrix quartic (printed coefficient −1/(4g²_YM)) is

  S_φ = +(8π²g²_YM)^{-1} ∫ d⁴x ρ K^{αβ} ∂_αf ∂_βf,  K = Θ̄ᵀηΘ̄,  ρ = |Pf Θ̄|^{-1},

with the same positive sign for transverse Hermitian scalars, gauge fluctuations (background Feynman gauge) and a complex transverse pair. Under the definition-(A) weight e^{iS} for eq:Smatrix and the weight e^{iS_L} = e^{−S_E} for eq:Smicro, this is −(8π²g²_YM)^{-1} times the positive-energy form −ρK∂f∂f on the cone of K, a negative multiple. The result is even in η.

Round 2 changes:
- the four corrected snippets of review-r1 (m1–m3) are applied verbatim; no error found in them;
- the payload is regenerated and re-pinned. INS `10bd093a…`/4667 B, POST `498748e8…`/1728213 B, CERT PASS with 0 Overfull boxes;
- the SME result is recorded: the KNT sign with e^{iS} equals −S_std, shown by direct computation. No literature statement of it was located. arXiv:2303.08012 was read at abstract level only and is not cited for the sign;
- the RESEARCHER-DECISION A-303-1 is resolved as option (B) for this package. Option (A) is listed as a recommended follow-up STRUCTURAL fundamentality package for the author to authorise. It is not drafted here;
- note n1 (the ch03 "IKKT / reduced-Yang–Mills" phrase) is recorded as a batched-correction candidate for author review. It is not in the payload.

One correction to the review's mechanics: the review projected that the `\bar` count "rises by 1". It rises by **2** (14 → 16). Snippet m2(b) introduces two `\bar` tokens, `\bar X^\mu` and `\bar\Theta`, and snippet m2(a) introduces none. The pin is 16. The generator also shows that the kit rejects 15 and 14. `\varphi` stays at 12, and a new pin `\sigma` = 6 is added.

## Target and status

Unchanged from round 1. Re-checked against the live tree. PRE re-hashed as `e23308cfbee821b4166329eeada55eaffda6d512`/1723546, and `chapters/` is clean.
- **Problem A** (appH L15–17, verbatim): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- **Original target** (ch17 L721–723): "Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived without invoking it. Renaming the same map does not meet this item."
- **Target of this package:** T1(0) (sign s), dispatched by review-302-r3 and the author decision on 302 (R0 adopted; R1c pending this sign).
- **Dependencies:** E (orientation and the η contraction), N (L10216 kinetic-sign paragraph), D1 (through R1c only, not engaged).
- **Critical-path set** (ch17 + ledger): A, B, C, D1, E, F, G-derived, N. No discrepancy.
- **Classification:** DERIVED sub-lemma within the stated class (tree level, second order, constant central Θ̄, zero transverse background, printed coefficient). s = −1 is conditional on the printed weight pairing. Problem A remains OPEN / PROGRAMME CONDITIONAL.

## Source reading

Digest + targeted reads. In addition to the round-1 reads, I read in full:
- review-r1.md;
- review-r1-provisional.md;
- sme-consult-r1.md;
- ch03 L155–195 (the eq:Smatrix closing lines, the "IKKT / reduced-Yang–Mills" sentence at L158, and def:matrix-coords-ext in full, to confirm that "transverse coordinates" means X̂^I with I = 4, …, D−1 and η_II = +1).

`label_index.py def:matrix-coords-ext` lists the definition at ch03:173 and 11 use sites. None of them conflicts with the zero-transverse-background condition, which only specialises the background. No file was unreadable.

## Research and reasoning

### 1. Mathematics (unchanged from round 1, §§1–5)
The round-1 derivations stand as the gatekeeper re-derived them:
- **HS identity:** S_φ = (1/2g²) Σ_μ η_μμ ‖[X̄^μ,φ]‖²_HS. The factor 2 comes from the (μ,I;ν,I) and (I,μ;I,ν) placements; the sign from anti-Hermiticity of the commutator.
- **Weyl step:** (1/2g²)(2π)^{-2} = (8π²g²)^{-1}.
- **Gauge sector:** the middle term of D is cancelled by the background gauge term.
- **Hamiltonian criterion and interlacing.**
- **Value:** λ = −1/(8π²g²).
- **Evenness in η.**

The changes in round 2 are precision fixes only:
- **m1.** The factor relating the transfer to the positive-energy form is −(8π²g²_YM)^{-1}, not −1. The sign statement (a negative multiple) is unchanged, and the value λ = −1/(8π²g²) is the one already derived in r1 §4 and checked in G5 (λ·8π²g² = −1.000000000000 for six Θ̄ classes).
- **m2.** The HS identity summed over μ = 0…3, and therefore the K form, needs the transverse background coordinates to vanish. Otherwise terms η_JJ‖[X̄^J,φ]‖² with J ≠ I transverse are added. The identity holds for all Hermitian X̄^μ, not only for constant Θ̄. The payload makes no claim for nonzero X̄^J; the condition is added only as scope. The verification scripts already used zero transverse background.
- **m3.** The local Lagrangian sign is renamed σ, so it no longer clashes with the headline relative sign s. The attribution is reworded: the rule S_E = −iS_L fixes the weight e^{iS_L} = e^{−S_E}, and positive energy of the eq:Smicro kinetic term follows from the ch03 sign under that weight.

Each snippet was checked before it was applied.
- **Snippet 4.** It is internally consistent. S_E = −iS_L gives −S_E = iS_L, so e^{iS_L} = e^{−S_E}. S_φ = (8π²g²)^{-1}∫ρK∂f∂f = −(8π²g²)^{-1}·(−∫ρK∂f∂f). The form −ρK∂f∂f is the σ = −1 case, which is bounded below in K-adapted frames, so it is the positive-energy one.
- **Snippet 3.** The criterion is the same with s → σ.
- **Snippets 1 and 2.** These are scoping only. Snippet 2 contrasts the general Hermitian X̄^μ with the constant-Θ̄ hypothesis of the opening "Let" sentence. Read with snippet 1, "all Hermitian X̄^μ" means all Hermitian X̄^μ with zero transverse background. That is correct.

No error was found in any snippet.

### 2. SME result (recorded; not a citation in the payload)
- **Direct computation, not a literature statement.** Take the KNT convention S_b = −(1/4g²) Tr[A_μ,A_ν][A^μ,A^ν], with Hermitian A, η^{00} = −1 and weight e^{iS}. Then
  S_b = −(1/2g²)‖[A_0,A_i]‖² + (1/4g²)‖[A_i,A_j]‖² = −S_std,
  where S_std is the dimensional reduction of positive-energy Lorentzian Yang–Mills in (−,+,+,+) under e^{iS}.
- **Who checked it.** The SME computed this, and the gatekeeper confirmed it independently (own1.py: the printed quartic equals +(1/4g²)Tr F² with F = −i[X,X]). I re-derived it as well. With η^{00} = −1 the cross terms (0,i) and (i,0) contribute 2·(−1)·(1)·Tr[A_0,A_i]² · (−1/4g²) = +(1/2g²)Tr[A_0,A_i]² = −(1/2g²)‖[A_0,A_i]‖². The spatial terms give −(1/4g²)Tr[A_i,A_j]² = +(1/4g²)‖[A_i,A_j]‖². So the kinetic term (the [A_0,·] part) is negative and the potential is positive: S_b = −S_std.
- **Conventions verified by the SME.** KNT 1108.1540, the review 2210.17537 and 2604.19836 use this sign with e^{iS}. The Steinacker Invitation 2609.08955 Eq. 38 uses the opposite sign with e^{iS}, which is +S_std. The appH L7800 remark is therefore accurate.
- **Not found.** The SME located no literature statement that the KNT-sign e^{iS} fluctuations have negative energy relative to standard e^{iS} QFT, or that the two conventions differ by time orientation or conjugation. Any manuscript text stating this must present it as a direct computation, without literature attribution. The current payload states the sign only as an identity derived in the book, with no citation, and the generator's no-cite guard enforces that (with a positive control).
- **arXiv:2303.08012** (Steinacker, one-loop effective action). Only the abstract was verified. It does not address the sign of the induced kinetic or EH term. It is **not cited** for the sign, in the payload or anywhere in this package.
- **Consequence for the reading of s = −1.** The book takes the KNT orientation for the matrix integral, which definitions (A)–(C) of Section E import from the Nishimura-school literature. It takes the standard positive-energy orientation for eq:Smicro and Appendix A. The two are complex conjugates; that is the whole content of s = −1. It is uniform across sectors and cannot be absorbed by a signature convention.

### 3. Fork (updated ranking, derivation-first)
Unchanged hypotheses H1–H8 (r1 §5). Ranked open avenues:
1. **(H1) Relative weight orientation** (Option A below). Align eq:Smatrix with the positive-energy reduced-YM / Steinacker orientation, keeping e^{iS}.
   - Under it, s = +1 in every sector computed, and the K-cone escape of L10216 holds at tree level with the correct sign.
   - It is a convention alignment supported by the standard YM reduction, not a derivation of the sign clause.
   - No matrix-internal principle can select it within the conjugation-symmetric bosonic-plus-Pfaffian sector: the two orientations give conjugate integrals. Any orientation datum must come from comparison with an independently oriented sector.
   - Transfers to E (time orientation).
2. **(H8) S_matter kinetic term of the (Φ) carrier** (A-302-2). Gated on the (Φ) text package.
3. **(H6) Loop-induced kinetic terms.** Low yield.
4. **Bottom** (same no-go in further classes): (H4) η convention; (H5) noncentral or semiclassical leaves; complex transverse pairs; fermion kinetic signs.

## Claim classification

| claim | class |
|---|---|
| S_φ = (1/2g²) Σ_μ η_μμ ‖[X̄^μ,φ]‖²_HS for all Hermitian X̄^μ with zero transverse background | established identity |
| S_φ = (8π²g²)^{-1} ∫ρK∂f∂f on constant Θ̄ (Schwartz symbols) | established derivation |
| gauge (background Feynman gauge) and complex-pair sectors: same sign; dagger of Hermitian φ: opposite sign | established |
| σ = +1 unbounded below in every frame; σ = −1 bounded in K-adapted frames | established (Cauchy interlacing) |
| transfer = −(8π²g²)^{-1} × positive-energy K form (s = −1) under e^{iS} (def. (A)) vs e^{iS_L} | established derivation, conditional on the printed weight pairing |
| KNT sign + e^{iS} = −S_std (reduced positive-energy Lorentzian YM) | established by direct computation (SME, gatekeeper, researcher); no literature statement located |
| KNT / 2210.17537 / 2604.19836 use the eq:Smatrix sign with e^{iS}; Steinacker 2609.08955 Eq. 38 the opposite | literature convention, SME-verified (HTML/ar5iv reads); not independently verified by me |
| arXiv:2303.08012 fixes the induced sign | not verified (abstract only); not cited |
| s invariant under η → −η | established identity |
| Option (A) gives s = +1 uniformly | conditional (computed sectors); convention change, not a derivation |
| matrix-internal orientation principle in the conjugation-symmetric bosonic+Pfaffian sector | none can exist there (the two orientations are conjugate); an orientation datum from another sector: unresolved |
| ass:dictionary sign clause; Problem A | unresolved |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`. Insert immediately before the full anchor (occurs once in PRE, line 3061)
`\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:`
after the item-215 paragraph. Nothing is replaced; the payload ends CRLF CRLF, keeping the blank line before the anchor.

- Changes vs r1: exactly the four review-r1 snippets (see `diff_r1_r2.txt`).
- Labels used (verified, unchanged from r1): rem:ch3-trace-quadratic, eq:Smatrix, def:matrix-coords-ext, eq:Smicro, sec:status-E, app:seeley-dewitt, ass:dictionary, sec:status-N; sec:ch17-done in the anchor only. No new label.
- Stale passages elsewhere: none in the payload's scope. ch03 L158 (n1) is queued for author review, not edited.

```latex
\paragraph{Overall sign of the tree-level transfer of the quartic term on a constant background (not closure).}
Let \(\bar X^\mu\) be Hermitian with \([\bar X^\mu,\bar X^\nu]=\mathrm i\bar\Theta^{\mu\nu}\), where \(\bar\Theta\) is constant, real and non-degenerate, in the irreducible Weyl representation of Remark~\ref{rem:ch3-trace-quadratic}, with the matrix indices contracted by \(\eta\) as in Equation~\eqref{eq:Smatrix}, and with the transverse coordinates of Definition~\ref{def:matrix-coords-ext} vanishing in the background.
For a Hermitian Hilbert--Schmidt fluctuation \(\varphi\) along a transverse direction of Definition~\ref{def:matrix-coords-ext}, which has \(\eta_{II}=+1\), the second-order part of the quartic term of Equation~\eqref{eq:Smatrix}, with its printed coefficient, is
\[
S_\varphi=-\frac{1}{2g_{\mathrm{YM}}^2}\,\eta_{\mu\nu}\operatorname{Tr}\bigl([\bar X^\mu,\varphi][\bar X^\nu,\varphi]\bigr)
=\frac{1}{2g_{\mathrm{YM}}^2}\sum_\mu\eta_{\mu\mu}\bigl\|[\bar X^\mu,\varphi]\bigr\|_{\mathrm{HS}}^2 ,
\]
since the commutator of two Hermitian operators is anti-Hermitian; this identity holds for all Hermitian \(\bar X^\mu\), not only for constant \(\bar\Theta\).
For \(\varphi=W(f)\) with a real Schwartz symbol \(f\), the identity \([\bar X^\mu,W(f)]=\mathrm iW(\bar\Theta^{\mu\beta}\partial_\beta f)\) and the trace pairing of the paragraph on explicit Weyl data give, exactly,
\[
S_\varphi=\frac{1}{8\pi^2g_{\mathrm{YM}}^2}\int\mathrm d^4x\,\rho\,K^{\alpha\beta}\,\partial_\alpha f\,\partial_\beta f,
\qquad
K^{\alpha\beta}=\bar\Theta^{\mu\alpha}\eta_{\mu\nu}\bar\Theta^{\nu\beta},
\qquad
\rho=\lvert\operatorname{Pf}\bar\Theta\rvert^{-1},
\]
with a positive coefficient.
The gauge fluctuations carry the same sign: with the background gauge term of the paragraph on quadratic fluctuations of the rank-\(4\) point, and \(\mathsf a_k=W(f_k)\), the quadratic part is the same expression summed over \(k\) with the weights \(\eta_{kk}\), and with \(\mathsf a^k=\bar\Theta^{k\nu}A_\nu\) the polarisation form \(\eta_{kl}\mathsf a^k\mathsf a^l\) becomes \(K^{\nu\lambda}A_\nu A_\lambda\).
A complex field \(\varphi_1+\mathrm i\varphi_2\) built from two transverse directions gives the dagger contraction with coefficient \(+1/(2g_{\mathrm{YM}}^2)\) and the same sign, whereas the dagger contraction of a Hermitian fluctuation with the printed coefficient gives the opposite sign.
The tensor \(K\) is congruent to \(\eta\), with one negative and three positive eigenvalues.
In a coordinate frame, the Hamiltonian density of a Lagrangian density \(\sigma\,K'^{ab}\partial_af\,\partial_bf\), with \(\sigma=\pm1\) and \(K'\) the components of \(K\) in that frame, is bounded below, for \(K'^{00}\neq0\), exactly when \(\sigma K'^{00}>0\) and the spatial block \(\sigma K'^{ij}\) is negative semidefinite.
By Cauchy interlacing that block of \(K'\) has at least two positive eigenvalues, so for the sign of \(S_\varphi\), \(\sigma=+1\), the energy is bounded below in no frame, while for \(\sigma=-1\) it is bounded below in frames adapted to the cone of \(K\).
The quartic term is even in \(\eta\), so the opposite sign convention for the matrix contraction gives the same \(S_\varphi\).
Hence, with the weight \(e^{\mathrm iS}\) used for Equation~\eqref{eq:Smatrix} in the paragraph on the regulated Lorentzian integral at finite \(N\) in Section~\ref{sec:status-E}, and the weight \(e^{\mathrm iS_L}=e^{-S_E}\) of the rule \(S_E=-\mathrm iS_L\) of Appendix~\ref{app:seeley-dewitt}, under which the kinetic term of Equation~\eqref{eq:Smicro} has positive energy, the transferred kinetic form is \(-(8\pi^2g_{\mathrm{YM}}^2)^{-1}\) times the positive-energy form \(-\rho K^{\alpha\beta}\partial_\alpha f\,\partial_\beta f\) built on the cone of \(K\), a negative multiple.
The escape of the paragraph on the kinetic-sign content of Assumption~\ref{ass:dictionary} in Section~\ref{sec:status-N} that takes the cone of \(K\) as the kinetic structure of Equation~\eqref{eq:Smicro} therefore needs, in addition, the reversal of this overall sign.
These are exact operator identities for Schwartz symbols at tree level and second order, with symbolic and truncated-Fock numerical checks.
They do not treat loops, the fermions, the matter term of Equation~\eqref{eq:Smatrix}, nonconstant backgrounds beyond the identity for \(S_\varphi\) in Hilbert--Schmidt norms, or the field \(\Phi\) of Equation~\eqref{eq:Smicro}, which is not a fluctuation of the matrix coordinates; they do not fix the weight of Equation~\eqref{eq:Smatrix}, derive the dictionary assumption or its sign, and this paragraph does not close Problem~A.
```

## Verification scripts

New or changed in round 2 (all in `proposals/303-a-t1-0-sign-s/`):
- **`apply_snippets_r2.py`** (sha1 46a4d95c…). Applies the four review-r1 snippets verbatim to `payload_src_appH_r1.tex`. Each old string must occur exactly once. Writes `payload_src_appH_r2.tex` (sha1 264f6145…).
- **`make_payload_r2.py`** (sha1 2dbcfbc2…). It runs:
  - the PRE re-hash pin and the full-anchor count (= 1);
  - kit guards with all 23 positive controls;
  - token pins `\varphi` = 12, `\bar` = 16 and `\sigma` = 6, with pin teeth: `\bar` = 15 (the review's projection) and 14 are both rejected;
  - a snippet-presence guard (6 new strings present once, 4 replaced r1 strings absent) with a control;
  - backslash survival with three injected controls (`\rho`, `\sigma`, `\bar`);
  - the no-R1c guard with a control;
  - a no-cite-for-sign guard (`\cite`, 2303.08012, Steinacker, Nishimura) with a control;
  - the canonical splice;
  - POST recomputed by slicing.

  It writes `payload_appH_r2.crlf.tex`, `appH-microscopic-proofs-spliced-r2.tex` and `make_payload_r2.out`.
- **`cert-r2.log`**: the out-of-repo compile certificate.
- **`diff_r1_r2.txt`** (sha1 04d58f14…): unified diff of the payload source, r1 → r2. There are 2 hunks covering exactly the 4 replaced sentences / 5 lines.
- **`verify_303.py`** (unchanged, sha1 3dce7843…). Re-run in round 2: rc 0, ALL PASS, "RESULT s … = −1".

**Reproduction pack** (run from the repo root; each ≤ 10 min):
```
python proposals/303-a-t1-0-sign-s/apply_snippets_r2.py
  -> snippet 1..4: old occurs 1 ; count \bar r2 16 ; \varphi 12 ; \sigma 6
python proposals/303-a-t1-0-sign-s/make_payload_r2.py
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/303-a-t1-0-sign-s/appH-microscopic-proofs-spliced-r2.tex --probe "Overall sign of the tree-level transfer"
python -W error::RuntimeWarning proposals/303-a-t1-0-sign-s/verify_303.py
  -> ALL PASS ; RESULT s ... = -1 ; G5 -1.000000000000 x6
```
Kit lines (verbatim from `make_payload_r2.out` and `cert-r2.log`):
```
PRE re-hash: OK (e23308cfbee821b4166329eeada55eaffda6d512 / 1723546)
full anchor occurrences in PRE: 1
payload guards: CLEAN
CTRL-FIRED bom, bare-lf, bare-cr, control-byte, double-blank, trailing-ws, label:no-such-label-kit,
  display-balance, inline-balance, brace-balance, long-inline, non-ascii, start, closer, closer-count,
  closure-claim, process-language, new-label, escape-tail, inline-split, double-backslash-cmd,
  orphan-name, token-count:\varphi   (23/23 FIRED)
snippet presence: CLEAN (6 new, 4 old absent) ; CTRL-FIRED snippet-old-wording
escape-survival: CLEAN ; CTRL-FIRED escape-survival \rho ; \sigma ; \bar
guard no-R1c: CLEAN ; CTRL-FIRED no-R1c
guard no-cite-for-sign: CLEAN ; CTRL-FIRED no-cite-for-sign
PRE   sha1 e23308cfbee821b4166329eeada55eaffda6d512  1723546 B
INS   sha1 10bd093ad28d044ac41496f704da3ee83a9f1c88  4667 B  CRLF=28
POST  sha1 498748e8d8ced87e355912aeb350528aa39abf5d  1728213 B
anchor PRE line 3061, POST line 3089 ; payload POST lines 3061-3088
POST recomputed by slicing: sha1 498748e8d8ced87e355912aeb350528aa39abf5d  1728213 B  equal=True
token-count:\bar=16 accepted ; CTRL-FIRED token-count:\bar=15 rejected ; CTRL-FIRED token-count:\bar=14 rejected
CERT: sequence pdflatex; bibtex; pdflatex; pdflatex rc=[0, 0, 0, 0]; undefined citations 0, undefined references 0,
  multiply defined 0; bibtex Warning-- 0; Overfull hbox: total 0, > 2.0pt 0, max 0.000pt; 686 pages, 4793319 bytes;
  probe 'Overall sign of the tree-level transfer': 1; git diff --check rc=0 (control FIRED); scratch trees removed: True;
  CERT PASS
```
Byte accounting: 1723546 + 4667 = 1728213, which matches POST.

No BibTeX change, so citecheck does not apply.

## Decisions Taken

1. **A-303-1 (RESEARCHER-DECISION) → Option (B) for this package.** Keep R0 with the printed conventions. The orientation mismatch (s = −1: the KNT orientation for eq:Smatrix versus the positive-energy orientation for eq:Smicro) is recorded only through this payload.
   - **Why not (A) here.** Aligning eq:Smatrix with the Steinacker / positive-energy reduced-YM sign has two consequences. First, Section E's definitions (A)–(C) and their results (the contours R_u, ⟨Tr A_μA_ν⟩ ∝ e^{iπ/4}η, the Anagnostopoulos et al. Wick-rotation statements) and the L10216 lift would have to be restated as their conjugates. That is a core-definition change. Second, it would revive R1c. The author's 2026-12-27 decision on 302 adopted R0 and kept R1c pending exactly this sign. Reviving R1c through a convention change is the author's call, not a within-core researcher choice.
   - **Option (A) is recorded as the recommended follow-up.** It should be a STRUCTURAL fundamentality package, with a full scan, for the author to authorise. It ranks first among the open avenues because, under it, s = +1 in every computed sector and the K-cone escape holds at tree level. It is a convention alignment, not a derivation of the sign clause. **It is not drafted here.**
   - **Rejected:** (A) inside this package. It would mix a convention change into an R0 sub-lemma and pre-empt the author's R1c gating.
2. **Note n1 → batched-correction candidate, not in the payload.** ch03 L158 reads "The first term is the IKKT / reduced-Yang--Mills kinetic term." By the computation of §2, the printed sign together with the e^{iS} weight is the IKKT (KNT) form. Under e^{iS} it equals minus the reduction of positive-energy Lorentzian Yang–Mills. The phrase "reduced-Yang--Mills" therefore holds only up to orientation. That is a fact about existing prose in a core-definition passage, so it is queued for author review in the next batched correction. It is not edited here. Any wording must present the orientation statement as a direct computation without literature attribution (SME Q2).
   - **Withdrawn from round 1.** The r1 §1 sentence "no internal inconsistency follows from that phrase" is withdrawn. The tension is real, and it is latent because ch03 states no weight.
3. **Snippets applied verbatim.** No error was found (§1). The only mechanical correction is the `\bar` pin: 16, not 15.
4. Round-1 decisions 1–4 (fluctuation sector, weight convention, R0-only framing, semiclassical extension kept out) stand.

## Milestone assessment

Routine. This is a DERIVED sub-lemma (the overall tree-level sign within the stated class). It decides the R1c candidate negatively at tree level under the printed conventions. It is not a breakthrough: no critical-path step is derived.

## Status-label recommendation

Critical-path set (ch17 + ledger): A, B, C, D1, E, F, G-derived, N. Affected labels: none. A stays "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

## Author decision needed

- **Authorise or decline the recommended follow-up STRUCTURAL fundamentality package (Option A of A-303-1).** It would state the weight orientation of eq:Smatrix in ch03, aligned with the positive-energy reduced-YM (Steinacker) sign under e^{iS}, and restate Section E definitions (A)–(C), their results and the L10216 lift as conjugates.
  - This would revive R1c at tree level (s = +1).
  - It changes a core definition passage and the R1c gating the author set on 2026-12-27, so it needs author authorisation.
  - Emergence is preserved: η contracts matrix indices only, and no fundamental metric is introduced.
  - It is not drafted here.
- **n1.** Include the ch03 L158 "IKKT / reduced-Yang--Mills" orientation remark in the next batched correction, or leave it as is.

## Remaining open step

Unchanged. Problem A requires one of the following:
- (a) derive ass:dictionary, including its sign clause, which under the printed conventions has the fixed wrong value s = −1 for every quadratic transfer of coordinate fluctuations on constant Θ̄;
- (b) re-derive the other chains without it.

For the sign, one of these is still needed:
- the orientation alignment (Option A, which is a convention rather than a derivation) or an orientation datum from an independently oriented sector (E-gated);
- a derived S_matter kinetic term for (Φ) (gated on A-302-2);
- control of loop terms.

## Special instructions for the gatekeeper

- **Check the diff.** Confirm that `diff_r1_r2.txt` contains exactly the four review snippets and nothing else.
- **Check the pin.** Confirm the `\bar` pin of 16, not 15: snippet m2(b) adds `\bar X^\mu` and `\bar\Theta`.
- **Re-run** the generator and the cert. Re-hash PRE against the live tree before ACCEPT.
- **Must not be asserted:**
  - that the KNT/positive-energy orientation difference is a literature result (it is a direct computation);
  - any citation of arXiv:2303.08012 for the sign;
  - that Option (A) is adopted or drafted;
  - any edit to ch03 L158 in this package;
  - everything listed in round 1 (R1c in manuscript text, the dictionary sign derived, loops, fermions, S_matter or Φ covered, the semiclassical extension).
- **Integrator.** Splice INS immediately before the full anchor `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:` in `chapters/appH-microscopic-proofs.tex`, after re-verifying PRE `e23308cf…`/1723546 and that the anchor count is 1. Expected POST is `498748e8…`/1728213.
- **Draft ledger wording** (the review's draft plus the SME clause): "216 (303 T1(0)): plain eq:Smatrix quartic, printed coefficient, constant Θ̄, zero transverse background: S_φ = +(8π²g²)⁻¹∫ρK∂f∂f for transverse, gauge (bg Feynman) and complex-pair fluctuations; under the definition-(A) weight e^{iS} vs e^{iS_L} the transfer is −(8π²g²)⁻¹ times the K-cone positive-energy form (s = −1); even in η. SME: KNT sign + e^{iS} = −S_std by direct computation (no literature statement). R1c as forwarded fails at tree level; orientation alignment (Option A) recommended as an author-authorised STRUCTURAL follow-up, not a derivation. n1 (ch03 L158) queued for batched correction. A OPEN, no label change."
