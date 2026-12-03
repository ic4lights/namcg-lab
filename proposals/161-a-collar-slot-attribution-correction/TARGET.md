# Item 161 target — correction of the ordinal-84 slot-attribution sentence (M3 route)

Origin: item 160 r1 gatekeeper verdict (proposals/160-a-rank4-matrix-label-refinement/review-r1.md),
PRIOR-CLAIM-ERROR upheld and re-ruled in review-r2.md (ACCEPT of r2, same flag for the record).
Per the run-cycle autonomy rules (M3 / PRIOR-CLAIM-ERROR): the researcher writes the correction as a
normal proposal; it integrates on this branch after its own gatekeeper ACCEPT. No status label is
touched; no author contact is triggered by this routing.

Correction target (live appH, ordinal-84 paragraph "Fibre Weyl thresholds under exponential
deformations of the chart density"): the sentence beginning "Fibrewise, the defect equation
G^{†c}ψ = μψ ..." which states that the equation "reduces under W_c to the recorded fibre ODE with
the label shift −iσ↦c/2−iσ". As an operator attribution for G_{n,j,λ}^{†c} this is false as written:
the honest μ_c-adjoint slot is (−iσ−c/2)^m (flat) / (−iσ−c)^m (weighted), tandem with the drift
shift λ↦λ−c/2; the recorded shift +c/2−iσ belongs to the shifted symmetric member's adjoint (equiv.
deformation parameter −c, or σ↦−σ up to (−1)^m). Verdict-r1 finding 2; verdict-r2 confirms the live
sentence "remains false as an operator attribution".

Scope per r1 disposition (do not exceed): the Fibrewise sentence and its q̄_c/ν_c displays (PRE L495–503
region), plus the attribution-dependent norm clause (L508–513) and the w_c clause (L518–525, sign-
flipped at even m≥2). Everything else in that paragraph is INVARIANT (conjugation L480–483, G̃/unitary
image L491–494, involution L485, rigidity, parities, threshold existence form, dichotomy, m=0 clause,
Problem A status wording L16–20) and must not be altered. Prefer the smallest accurate text; the
both-conventions framing accepted for item 160 (see payload_src_r2.tex L16–37, integrated at ordinal
85 immediately after this paragraph) is the reference for consistent terminology.

Build base: chapters/appH-microscopic-proofs.tex AFTER integration ordinal 85 (pure insertion of
insert-r2 at byte 72,446; POST sha1 1e40050ce02b027607a2091635fb554b9b07656c, 1,020,109 B). The
correction region lies BEFORE that byte, so its bytes are unchanged by ordinal 85, but the generator
must pin the live file at build time and the payload must land consistently with the now-adjacent
conventions paragraph. Gatekeeper: assess whether protocol 3(c) applies (this edits a derivation
attribution inside a ledger-section paragraph — treat conservatively); full scan is anyway due at
~ordinal 88.

Evidence: review-r1.md (finding 2, disposition; minimal-fix spec), review-r2.md (re-rule, sequence
note), scratch/gk160-verdict/slot_v4.py + slot_v5.py (independent re-derivations), payload_src_r2.tex
(accepted both-conventions wording), reports/ledger.md item-160 entry (to be appended with the
correction-package note).
