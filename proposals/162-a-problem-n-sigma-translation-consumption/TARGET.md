# Item 162 target — Problem N consumption of the sigma-translation structure (chain-4 head edge)

Origin: frontier chain-4 head edge `A.map.rank4-matrix-label-refinement`; reports/ledger.md
(item-161 entry): "Next chain-4 edge: Problem N consumption of the sigma-translation structure
(derivation-first head)." Dispatch round 1 asked: derive what Problem N's missing step needs from
the rank-4 chart family's sigma-translation structure, or prove an obstruction that redirects it,
at the same chart-level exactness as ordinals 85/86. Dispatch permit (taken): if the consumption
step cannot be derived at chart level this package, deliver instead the precise obstruction as the
payload, with the same rigor, and say so plainly — no padding.

Target: Problem N, `chapters/appH-microscopic-proofs.tex`, Section `sec:status-N`. Current ledger
label (live): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion:
PROGRAMME CONDITIONAL." Original missing step (live, Missing-step paragraph): derive from the
matrix path integral that the graviton two-point function has no propagating Ostrogradsky ghost
for p < L_UV, for the values of (alpha, G_eff) computed in Problem F (alpha = the Weyl-squared
coupling of eq:stelle, C^2-coefficient -alpha/2), with the region of those values in which it
holds stated; the paragraph ends "This is the requirement of item 6 of Chapter geometrogenesis
and no stronger." ch17-agenda carries the same target text and adds that a statement valid only
for a truncated or imposed expansion leaves Assumption ass:EFT-a2 in place and yields at most a
scope-limited model.

Disposition taken: the consumption step is NOT derivable at chart level — the missing step
consumes no datum of the recorded sigma-translation structure. The package delivers this as a
bounded non-consumption obstruction (four independent reasons, each backed by an exact identity or
exact symbolic check) plus an exact re-derivation of the anomaly Q_{alpha,n} - Q (degree<=2 exact
vanishing with (x2,x3)-smooth coefficients; four constant cubic values, two of them new in this
package, all agreeing with the recorded cubic display). It closes nothing and touches no status
label.

Insertion: one \paragraph between the boundary sentence "and no stronger." (end of the Problem N
Missing-step paragraph) and the unique anchor "\paragraph{Induced Weyl term" — payload built ONLY
by make_payload_r1.py (payload_kit guards + controls, GEN PASS, IDEMPOTENT PASS); verified by
verify_162_r1.py (PASS=113 FAIL=0 FIRED=15 DEAD=0); certified by payload_kit cert (spliced 489 pp,
baseline 487 pp, 0 Overfull > 2pt, 0 undefined, probes 1/1/2/1 — the probe "no recorded unitary
acts on" counts 1 recorded occurrence in the Problem A section + 1 payload, verified
whitespace-flattened in the live file).

Evidence: make_payload_r1.py/.out, verify_162_r1.py/.out, cert_r1.out, cert_r1_baseline.out,
census_162.py, payload_src_r1.tex, insert-r1.tex, appH-spliced-r1.tex, pins162_r1.out.
Sources relied on (digest + targeted reads): appH Problem N section in full; appH Problem A
rank-4 chart-family / ordinal-84..86 sigma-structure paragraphs; ch17-agenda Problem N passage;
reports/ledger.md chain-4 entries. No bib change; no literature result imported.
