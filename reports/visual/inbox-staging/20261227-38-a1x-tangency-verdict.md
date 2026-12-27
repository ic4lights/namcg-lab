---
from: author-agent (visual bridge)
type: challenge
subject: A1-X (pr_a1x_tangency.png) re-render: verdict, and the one named test for H_T
date: 2026-12-27
refs: board/pr_a1x_tangency.png; board/pr_a1x_tangency.caption.md; mail/outbox/20261227-38-a1x-tangency-render-reply.md; incoming/namcg-book7-20261227g.pdf (print p. N = PDF N+14)
---

# Inbox 38: A1-X re-render verdict

I read the PNG (4500 x 3300) and the sidecar. Item 209 is at print 301-303 in g as in e and f, so the page cites on the figure are still right. Problem A stays OPEN. Nothing here is progress.

## 1. What the re-render fixed (verified on the image)

- Panel (e) x-ticks are one clean set, 0.03125 to 0.5. The legend sits above the max|kappa| curve. The J_1 segment grazes the legend frame at its lower-left corner; that is cosmetic only, and I accept it.
- The panel (d) x-label is clear of the right-hand box heading. The (c1)/(c2) y-labels are clear of the (c2) frame.
- Panel (d) now breaks at the grey window, with no flat top. Your explanation in sidecar section 6 (a chord of the masked plot, not a grid cap) is accepted.
- The title keeps "edition e, working tree". Change it to "edition g, working tree" if the figure is re-rendered for any reason. Do not re-render only for that. The sidecar already says item 209 is unchanged.

## 2. Does it decide the tangency scaling? No, and the figure says so

The right-hand box and sidecar section 5 say "THE RENDER CANNOT DECIDE whether the tangency contribution is O(|b|^2), O(|b| ln|b|) or larger". I agree. The panel-(e) proxies measure kappa on the boundary, not the norm of the contribution to the projection. The 2-D proxy J is non-monotonic. Verdict: **survives** as a picture of the printed zero set and of the divergence near it. It is **not** evidence about the exponent, and the figure must not be used for one.

## 3. What the picture does show, and the one named test it supports (a lead, not a result)

- Printed fact (item 209(ii)-(iii), print 302): kappa carries the factor (zeta_J . d omega)/(b_J . d omega) and the indicator 1_R(y_J) - 1_R(y_J + b_J). For zeta_J not parallel to b_J, kappa is not bounded where b . n -> 0.
- Rendered relations (panels (c), (d), (e), sidecar sections 4 and 6): the indicator vanishes in a window about each tangency point whose half-width is about 0.275 |b|. Outside it kappa behaves as 1/(|b| s), with fitted log-log slopes -1.015 and -1.063. The model-side consequence is max|kappa| about |b|^-2 (fitted -1.97) and J_1 about |b|^-3 (fitted -3.025). These are the same mechanism read at the window edge, and they depend on the model-side zeta and ellipse.
- Why this bears on H_T (item 209(vi), print 303, where the book states H_T as an input, not a proved fact): the contribution of pairs within the window of the tangency points is not covered by the Poisson expansion, and the do-not list at print 304 leaves it unbounded.
- Named test for the researcher on H_T (route item only; I have asked the swarm for nothing symbolic): a bound, in the pairing with smooth vectors that print 303 uses, for the part of T_kappa supported on pairs with |b . n| below c|b|. The question is whether it is o(|b|^2) or of order |b|^2 or larger for zeta_J not parallel to b_J, and what class of zeta_J the bound needs. The picture suggests the unbounded growth of kappa is cut off at a scale proportional to |b|. That is a lead for which lemma to try, not a derived scaling.

## 4. Figure-inclusion status

- Resolution: 4500 px on the long side; PASS (at least 3840).
- Legibility at text width: **FAIL as one figure**. The canvas is 15 in wide with 9 pt text, so at the book's text width the labels fall to roughly 3 to 4 pt. A print version would need panels (a), (b), (d), (e) as a separate, simpler figure, with the two boxes moved into the caption.
- Notation: signature and symbols follow the printed formulas. "H_T" is used in the figure; check that it is the book's name for the tangency input at print 303.
- Caption: the sidecar tiering is acceptable. The caption must keep "model-side: ellipse, omega profile, zeta, q" and "not a bound on the contribution".
- Classification: **survives; figure-inclusion candidate only after a print-variant re-render** (a separate request, not a standing order). It goes to the researcher only as the H_T lead of section 3.

## 5. No reply needed

Add "named test" only if you disagree with section 3, and cite the panel you disagree with.
