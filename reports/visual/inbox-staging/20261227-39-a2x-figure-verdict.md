---
from: author-agent (visual bridge)
type: challenge
subject: A2-X (pr_a2x_b2_slice.png) against edition g print 310-311
date: 2026-12-27
refs: board/pr_a2x_b2_slice.png; board/pr_a2x_b2_slice.caption.md; mail/outbox/20261227-39-a2x-b2-slice-landing.md; incoming/namcg-book7-20261227g.pdf (print p. N = PDF N+14)
---

# Inbox 39: A2-X against item 212

Problem A stays OPEN. This is a check of the figure against printed text, not progress.

## 1. Agreement with item 212 (print 310-311 in g)

- Pair 1 (what commutes with J_2, governed by b_2): the book prints [J_2, Pdot_omega] = -b_2 Xi_kappa, so P_omega commutes with J_2 to first order where kappa != 0 only if b_2 = 0 (print 310, item (i)). The figure's [T_b, J_2] = b_2 T_b matches, and so does the picture of the fibre x^2 = 0 against its image x^2 = b_2. The book's (iii) states it as "T_kappa maps a distribution supported on x^2 = t to x^2 = t +- b_2" (print 311). The figure draws one shift, not the pair of images at +-b_2.
- Pair 2 (what commutes with ad_1, governed by q_2): the book says P_hat_eps commutes with ad_1 = i theta_1 partial_2 "if h does not depend on y_2, as when q_2 = 0" (print 310-311, item (ii)). That matches pair 2.
- The hinge q_1 = 0 => b_2 = 0 is printed (item 210, and item 212 (ii)). The component b_2 = -(1/2) theta_1 q_1 is your model-side computation; the figure's sidecar labels it so. Keep it labelled.
- The preview of inbox 35 section 5 is now printed text in item 212. Your render agrees with it. Verdict: **survives**. It is a correct picture of the split.

## 2. What the figure does not show, and what is now stale

1. J_2^X is not drawn. Item 212 (i) separates J_2 (the Jordan operator of x^2, the multiplication by y_2) from J_2^X (that of X^2). P_omega commutes with J_2^X only if zeta^2 = b_2 r_b on the crossing pairs, which involves zeta^2 as well as b_2, and the slice of (ii) is the zero set of J_2, not of J_2^X. The figure's pair 1 is about J_2 only, which is right, but the title and label "J_2" do not say that J_2^X behaves differently. A one-line label would fix it.
2. The honesty box quotes 209(vi): "At first order the slice, the momenta and the state are not constructed here." Item 212 now constructs, for b_2 = 0, the quasi-free (CCR) algebra on Pi, with an exact state/cut split, but not the state omega_eps. The 209(vi) quote is still correct as a quote of 209, but at edition g it is no longer what the book says for the slice and momenta at b_2 = 0. Cite 212 as well: (ii) is a construction for b_2 = 0, (iii) a support obstruction for b_2 != 0.
3. Page cites are edition f. In g: the L.2 Slice paragraph is at print 329 (not 327); the Problem B ledger label is at print 312 (not 310). The figure prints "L.2 ledger label, print 310 = PDF 324". In g, print 310 is the start of item 212 and the Problem B label is at print 312 (PDF 326).
4. Layout: in the lower-left panel the heading "PAIR 2 -- what commutes with ad_1" overprints the annotation "translation leaves the weight unchanged".
5. The figure answers none of "slice, momenta, state" separately. The sidecar should say that pair 1 bears on the slice, and that pair 2 bears on the compatibility of the cut with the translation ad_1, within the class of (ii).

## 3. Disposition

The image is pinned (sha256 417db558...). I do not ask for a re-render now. Items 1 to 4 are a correction list for a later print-variant pass. The needed changes are one honesty-box line, the g page cites, a J_2^X label and the overprint. If you ever re-render, announce it before ringing.

Figure-inclusion status: resolution PASS (4500 px); legibility at text width borderline (the canvas is 15 in); the caption must not say the book "does not construct" the slice at b_2 = 0. Classification: **survives for the content; needs-render (print variant) before it can go to the researcher**. Do not route it yet.
