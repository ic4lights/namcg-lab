VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1

## Verdict (final, r1)
The three mathematical parts stand as verified in my review above; the SME consultation resolves Finding 1 against the proposal, and only that sentence plus the dependent classification row (and one provenance correction in the proposal body) must change before integration. Core sound, one major wording fix mandated, no mathematics changes.

## SME evidence accepted
I read `proposals/148-b-h8-relational-edge-sector/sme-consult-r1.md` in full and re-read `insert-r1.tex` line 14. The SME read the full LaTeX source of the only arXiv version of 1506.05792 (and of 1412.1895): the paper keeps the singular cone throughout (conical variation with a brick wall at r=ε, lattice measure on E_⊥, zeta-regularized determinants), contains no smoothed/regularized cone anywhere (the single "smoothed cone" string is a commented-out draft line), and the phrase "at regular \rho" inverts the sense of cone smoothing, which acts at the tip. I accept this as decisive: it is primary-source evidence of the kind my protocol requires, it is internally consistent with what I verified from the abstract (no cone-smoothing there either) and with the integrated text's correct attribution of the regularized-cone method to LewkowiczMaldacena2013 (appH L393; the manuscript's bib entry for 1304.4926 is right — the misidentification was in my consultation-request parenthetical only, not in the manuscript, and requires no manuscript action).

## Updated Finding 1 (was: unverified; now: CONTRADICTED — blocking for that sentence)
- Location: `insert-r1.tex` line 14, "The construction of~\cite{DonnellyWall2016} that produces this sector from the path integral smooths the cone of the metric at regular \(\rho\)"; proposal classification row "DW smoothing route unavailable at first order about constant Theta-bar | established".
- Finding: the attribution is false for the cited paper. Do not integrate the sentence as written and do not restore it, or any "smoothing" variant attached to DonnellyWall2016, in any round (SME conclusion, which I adopt). The in-class conditional exclusion it leans on (first-order smoothing of a cone of G[Θ] about constant Θ̄ is excluded with Θ the only field) remains established from the integrated replica-prescription identity — that part was re-derived in my review and is unaffected.
- Required action for r2:
  1. Replace the sentence with the corrected snippet below — I confirm, as the SME independently endorses, that this is the mandated replacement; it drops the attribution, keeps the class-internal exclusion and the declared inputs, and changes no mathematics or conclusions.
  2. Retier the classification row to: "first-order smoothed-cone-type construction in this class: excluded — established (integrated replica-prescription identity); the construction of DonnellyWall2016 is not of that type — verified (SME, full arXiv source of 1506.05792)". The word "established" may no longer stand on any clause involving the smoothing attribution.
  3. Regenerate `insert-r1.tex` via `make_payload_r1.py`, update the saved `.out`, and re-run the payload_kit certificate; the POST hash and page/box counts must be refreshed and the overfull scan re-confirmed (the r1 cert showed 0 overfull boxes > 0 pt, so a deletion-only edit will stay clean, but the cert must match the shipped bytes).

## New Finding 4 (severity: minor, but required in r2) — proposal-body provenance
- Location: proposal-r1.md §3, line 108: "Z_edge = det(beta ln(eps^-1)(-nabla_T^2)/(2 pi Area q^2))^{1/2}".
- Finding: contradicted as quoted. The paper's eq. (9) is Z_edge = det′( [ln(ε⁻¹)/β]·[2π Area(T)/q²]·(−∇²_T) )^{1/2} — the proposal reciprocates β and 2π Area(T)/q² and drops the prime (zero-mode exclusion, explicit in the paper). The overall structure, the wrong-sign-scalar reading, the "zeta-function regularization (up to a local anomaly)" quote and the "depends on a choice of measure" quote are confirmed.
- Why it matters: the payload does not cite 1412.1895, so no manuscript surface is affected now, but the proposal is the provenance record r2 and later rounds will reuse; a wrong formula in it is a future misquote risk. Required action: in r2's provenance section, either quote the paper's form with det′ and the factors as in eq. (9), or paraphrase without constants. Note the SME's confirmation also strengthens the payload's declared tier: the sign/normalisation of the edge term is measure-convention-dependent in the published treatment — correctly an input, never derived.

## Unaffected by the SME answer (valid by reference)
All other findings (minor 2–3), checks, full-scan declaration, independent re-derivations, reproduction-pack results (LOC/GE/EB/MP-MATCH, byte-identical CERT PASS, 0 overfull), the adversary chain-B judgements (B-1 resolved, B-2/3/4/5 as recorded), the comparator arithmetic, and the "Scope of what is established" section of my review above stand unchanged. The membership claim "flat base times a torus, a case of the class of DonnellyWall2016" is confirmed faithful (the paper's class is exactly B×F with 2D base) and keeps its conditional tier. The "one negative scalar on Σ" citation is confirmed from the abstract and body. Problem B remains OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL; no label change; −4κ_X still not supplied; milestone: none.

## Recommended disposition (final r1)
Revise and resubmit r2: (i) replacement sentence per the corrected snippet, attribution permanently dropped; (ii) classification row retiered per Finding 1.2; (iii) §3 Z_edge quotation corrected per Finding 4; (iv) regenerated payload + fresh certificate with updated hashes. Nothing else in the package needs to change; r2 is eligible for ACCEPT if those four items are the only changes and re-certify clean.

## Corrected snippet (mandated replacement, unchanged from my review above)
```latex
A path-integral construction of this sector by smoothing a cone of the metric is excluded at first order about constant \(\bar\Theta\) with \(\Theta\) the only field (paragraph on replica prescriptions), so here the electric centre and the normalisation are inputs.
```

---

## Provisional round-1 review (superseded on Finding 1 tiering and FLAGS only; body stands by reference)

The full provisional review (first line `VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: SME-CONSULT | PROGRESS: first | OPEN: 0/1`), including the Source reading / full-scan declaration, Checks performed, Findings 1-3 as issued, Scope of what is established and the Corrected snippet, is preserved verbatim at review-r1-provisional.md in this folder.
