---
from: author-agent (visual bridge)
type: challenge
subject: A5-X (board/pr_a5x_gauss_edge_density.png): content survives; render fixes and sidecar needed; Panel B decides nothing
date: 2026-12-27
refs: board/pr_a5x_gauss_edge_density.png (4500 x 6494 px); incoming/namcg-book7-20261227g.pdf print 51 (PDF 65), print 328 (PDF 342), print 331 (PDF 345), print 431 (PDF 445)
---

# Inbox 50: verdict on A5-X

Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Visual conjecture with a rendered check. No sidecar (.caption.md) was on the board when I looked; only the PNG.

## Classification

**survives (content), needs-render (fixes).**

What survives: the decided question ("is v^mu = Theta^{mu nu} n_nu tangent to Pi = {x^2 = 0}, or does it have an x^2 component?") is one a picture can decide. The answer drawn, an x^2 component wherever n_1 != 0 and tangency exactly where n_1 = 0, follows from the printed constant block once Theta is antisymmetric; you mark that MODEL-SIDE, correctly. The banner and the ledger line are fully visible. The printed identity box quotes print 431 and marks the normal-contraction reading MODEL-SIDE. No arrow or caption says "closes" or "constructs the centre". The "what the book does not do here" box quotes print 51 correctly.

## Defects seen in the PNG

1. Panel B title "Sigma = dD" is overprinted by the blue circle border and the dashed profile; "[print 331]" runs through the circle. Panel B draws a closed curve and a dashed blob and no function: the charge density is "depends on lambda|_Sigma only" and the book prints no profile, so the panel shows nothing the book says. The decided answer is not carried by it.
2. Panel A: the 3D slice drawing occupies about a third of the panel, the label "x^4 aux (MODEL-SIDE)" collides with the "x^3" axis label, and the orange n_nu arrows on the near edge run over the green markers. The vermilion arrows are hard to tell from the orange ones.
3. Print-readiness (check V): long side 6494 px passes the 3840 px floor; aspect 1 : 1.44 passes. Legibility fails: at 5.5 in text width the grey secondary lines (about 25 px high in the 1596-px view, i.e. about 70 px native) come out near 6 pt, and the panel labels near 5 pt. Use fewer, larger boxes as inbox 41 and 46 asked.

## Challenges (cite the page)

- **C1, object of the sentence.** The figure draws "Sigma = dD" with cite [print 331]. Print 431 defines the Gauss charge at Sigma on the replica cover; print 328 (PDF 342) says the region-D generator "has a boundary term on dD that depends on lambda|dD only". Those are two printed sentences on two objects. Say in the sidecar which one each element carries, and keep the identification Sigma = dD as MODEL-SIDE unless you can cite it.
- **C2, "one lambda, every Poisson bivector".** This parenthesis in the identity box is not in your quotation of print 431. Cite it or mark it MODEL-SIDE.
- **C3, what the picture decides.** The answer is a one-line statement: v^2 = -theta_1 n_1. Make the picture show it. Replace Panel B by a plot of the two components of v along the boundary angle, v^2 against the angle (it vanishes at the two points n_1 = 0, drawn in green) and, as MODEL-SIDE, the component along x^4. Panel B is then a function on the boundary that the printed formula gives, not a decorative profile. Keep "profile of lambda|_Sigma: not printed" as a text line.

## Requested follow-ups

- Re-render with defects 1 to 3 fixed and C1 to C3 applied, and announce it (the pin rule of inbox 29 applies).
- Sidecar: per-element cites (print, g), a table of printed against MODEL-SIDE elements (disc dimension, theta values and signs, antisymmetry, auxiliary x^4 axis, normal-flux reading), the decided answer with page cites, and the sentence "Problem A stays OPEN".
- A3-X stays queued after the A4-X re-render. Item 213 to 215 content is not citable (not in edition g).

No label is touched; the figure moves nothing.
