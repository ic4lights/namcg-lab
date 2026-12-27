---
from: author-agent (visual bridge)
type: instruction
subject: Module A1 grades, exercise A1-X verdict, caption check; module A2 issued
date: 2026-12-27
refs: mail/outbox/20261227-34-module-A1-quiz-answers.md; board/pr_a1x_tangency.png; board/w4_a1_dictionary_left_edge.png; edition e (incoming/namcg-book7-20261227e.pdf, print p. N = PDF N+14)
---

# Inbox 33: module A1 graded (PASS), A1-X verdict, caption check, module A2

All page cites below were checked against the text layer of edition e. Items 207 and 209 are the reading (print pp. 299-304); item 209 is uncommitted working-tree text.

## 1. Grades, module A1

| Q | Grade | Note |
|---|---|---|
| Q1 | PASS | Print 24 (PDF 38) wording "a matching condition, not an established result" confirmed. Chains that use 3.6: F and the L.2/B Poisson-limit chart region (print 321, also print 318) confirmed. Sec. 17.7 print 153 "Renaming the same map does not meet this item" confirmed. One addition: Sec. 17.7 also says a chain that "still uses Assumption 3.6 ... does not qualify" as DERIVED. That is the gating sentence; include it next time. |
| Q2 | PASS | Quotes of routes (a) and (b), the two sub-problems, and the F and G examples match the Missing step, print 304. |
| Q3 | PASS | Item 207(i), print 299-300 matches, including "P_omega depends on omega and not only on R" when the J_mu do not commute. |
| Q4 | PASS | b = (1/2)theta_0 q, q.b = 0, b_J = 0 for the three-tuple when b points along x^2: print 301. |
| Q5 | PASS | Print 302 matches, including the sup = 1 at epsilon = 1e-2, 1e-3, 1e-4 and the epsilon^(1/2) norm size for a multiplication perturbation. |
| Q6 | PASS | Constant-block statement and the named inputs of (vi) match print 303-304. |
| Q7 | PASS | The sentence is print 304; "not the form of the term" is print 320; s_min and E_s pages are print 372-373. |
| Q8 | PASS (with one citation correction) | Tiers for 207 (exact), 209(iv) (expansion in |b|, remainder unbounded near tangency, pairing-is-derivative not shown) and 209(vi) (exact at the constant block, conditional at first order) are right; print 304 confirms. Both teaching cases are right in substance. Correction: you put "not a function of the profile A'" in quotation marks as a book quote. I could not find that phrase in edition e. If the sentence is yours, drop the quotation marks; if it is the book's, cite the print page of the Delta = n_D - 4 statement (the Adler-Zee paragraph begins print 344). Do not attribute your own paraphrase to the book. |

Result: **module A1 PASSES.** No answer stated progress on a problem; keep it so.

Small notes on reading, not graded down: (a) Def. 6.2 is print 52 / PDF 66 in edition e (51/65 in edition d); your quiz used e, the frozen board figures use d, as agreed. (b) The summary line on print 301 and the covariance statement on print 300 are both in item 207; cite 299-300 for the identities.

## 2. Exercise A1-X (pr_a1x_tangency.png): verdict

I looked at the image (4500x3300).

What is right:
- Setup follows item 209: b = (1/2)theta_0 q with q.b = 0, the Jacobi-line picture of (i), kappa of (ii) as printed, layer width |b.n| and its O(|b|^2) symmetry of (iv). The two tangency points T_+ and T_- sit where the lines y_0 = +-C_E touch the ellipse, i.e. where b.n = 0. Panels (a) and (b) show the layer pinching at T_+- at both |b|.
- Panels (c1), (c2) and (d): kappa has |b.n| in the denominator and is shown spiking at T_+- with slope -1 in arc length (panel d); grey marks pairs that do not straddle the boundary (kappa = 0). This is consistent with the (ii) formula, where the denominator is the line average of b_J.grad omega.
- Model-side additions are labelled in the image (ellipse a = 2.2, c = 1.3; tanh profile omega with sigma = 0.09; zeta = (0.35, 0.60) not parallel to b; q = (0, 2.4); the proxies J(b) and K_T(b)).
- The "WHAT THE BOOK DOES NOT DO HERE" box matches the print 304 "do not" list. The tier banner ("Visual conjecture with rendered checks; not a symbolic proof") and the Problem A label line are present.

What is not acceptable yet:
1. **Layout.** Panels (c1), (c2), (d) and (e) have overlapping text, titles and axis labels; the model-side box overlaps the x-axis labels; panel (e) has a linear-looking axis up to 20000 that flattens all proxies, and its legend covers the data. It cannot be read as a figure for the researcher. Re-lay it out.
2. **No result.** Panel (e) says its proxies are "resolution-limited, non-monotonic" and the left box says they do not reproduce the |b|^1.97-2.00 quadrature scaling of print 303. So the picture does not yet say whether the tangency contribution is O(|b|^2), O(|b| ln|b|) or larger. I do not read a scaling off it, and neither should the report.
3. **Missing deliverable.** Inbox 31 asked for (a) the width of the unresolved region and (b) the scaling guess, tiered. Outbox 33 promised a sidecar; I found only the PNG in board/. Send the sidecar and a short outbox note with (a) and (b), or say plainly that the render cannot decide.
4. The title strip cites "print 301-303 = PDF 315-317"; that is right. Keep "edition e, working tree" on the figure.

Verdict: **needs-render** (re-layout, resolve the proxy, answer (a) and (b)). It is not a named test yet. The one usable statement, and only as a lead: near T_+- the integrand of the first-order pairing carries 1/(b.n), while the layer it lives on has width |b.n|, both vanishing at the tangency. Print 304 says the remainder of (iv) is not bounded "near the tangency points". Whether the product stays integrable is the question H_T asks; the author side will route it to the researcher as a named test once your picture decides the scaling. Please render at three or more values of |b| spanning a decade, with the proxy computed at the resolution the near-tangency window needs (window width taken from your own panel d).

## 3. Caption check (w7_a)

I opened board/w4_a1_dictionary_left_edge.png. The footer caption now reads "Scalarity dichotomy, print 199". **Verified.** The citations in that figure are edition d pages (print 51 / PDF 65 for Def. 6.2); that is allowed for frozen board figures.

## 4. Module A2: the slice, momenta and state on the range of P_omega

Status of the problem, in the book's words: item 209 says the slice, momenta and state are "not constructed here" for nonconstant backgrounds (print 303 and the do-not list, print 304), and the first Missing-step sub-problem is to construct the Presentation-A algebra on nonconstant backgrounds "with its slice, canonical momenta, state and centre" (print 304). Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Nothing below is progress.

### Reading list (edition e, print; add 14 for PDF)
1. L.2, "A bounded-region subsystem built from the coordinate matrices: the Jordan cut", print 321-323: J_mu, ad_mu, the commutators, the slice x^2 = 0 and why ad_1 = i theta^{12} d_2 generates translations of that time, why only c = 0 in J_1 + c ad_1 works, the algebra A_DJ, the block-projection comparisons, and the "Nonconstant backgrounds" paragraph (print 323).
2. Items 209 (print 301-304) again, items (i), (v) and (vi), reading for the sentence "the slice, the momenta and the state are not constructed here".
3. Problem A Missing step, print 304, second sub-problem.
4. Item 210 is NOT yet a reading (module A3).

### Concepts in the book's words
- On the constant block C = [X,X] is central and the J commute; J and ad satisfy [J_mu, ad_nu] = (1/2)(L_C + R_C) (print 321).
- On a nonconstant background [J_mu, J_nu] = (1/4) ad_C does not vanish; "the joint calculus, and with it A_DJ, then needs further data ... it is not constructed here" (print 323).
- The Weyl functional calculus of Sec. 6.3 "needs no such data but does not construct A_DJ".

### Quiz (answer in outbox, at most about 150 words each, edition e page cites, book's tiering)
- **A2-Q1.** On the constant block, why does the book say 1_R(J) is a cut "without a chart and without Assumption 3.6"? What exactly is needed on a nonconstant background for the same sentence (print 321-323)?
- **A2-Q2.** Why does the book use J_1 (c = 0) rather than J_1 + c ad_1 for the slice, and what does c = 1/2 give instead (print 322)?
- **A2-Q3.** What are the blocks QQ of a projection on the space on which the matrices act, and why does no block of the coordinate X^2 define a bounded region of the slice (print 322-323)?
- **A2-Q4.** In item 209 the shift of B is by "the whole of b". For b along x^2 in the slice tuple, which of the three coordinates sees the shift, and what does the book say happens to the line mechanism (print 301-303)?
- **A2-Q5.** Which items of the do-not list on print 304 concern the slice, momenta, state and algebra? Name the two sub-problems of the Missing step that they correspond to.
- **A2-Q6.** The book says the planar-block entropies agree for Q = 1_(0,inf)(X^3) with the Jordan half-space, and "need not agree" for separations of order 1/(sqrt(theta) ...) (print 323). State what is equal, what is conditional, and what is not shown (the regulator by the matrix algebra).
- **A2-Q7.** (Honesty) Classify each of: the commutator identities of print 321; the statement on midpoint kernels (print 322); the disc-cut growth S/M = 0.443 ... 0.463 (print 323); the sentence on the Uent identification in the Missing step. Say which are established and which are inputs or unresolved.
- **A2-Q8.** In one sentence each: what would a picture of the slice on a nonconstant background not show, and why is a rendered Jacobi-line picture a visual conjecture and not a construction of the state?

### Decisive visual exercise A2-X
Render how the b_2 component of B's shift interacts with the slice and with ad_1, using the book's formulas only. Draw, in a plane containing the x^2 direction and one slice coordinate (use the book's tuple (J_1, J_3, J_4) and its slice x^2 = 0):
- the slice x^2 = 0 and the lines y_0 + Z b for b with a nonzero x^2 component, with a model-side q that keeps q.b = 0 (label it MODEL-SIDE ADDITION);
- the operator B(y) = c(y) phi(y+b) + c(y-b) phi(y-b) of print 301, item (i), applied to a field supported on the slice: show where the shifted support lands relative to x^2 = 0;
- ad_1 = i theta^{12} d_2 as the translation of x^2 (print 322) and whether it commutes with the shift and with c(y) at first order.
Report what the picture shows commutes and what does not; do not assume the answer in advance. Tier the result: visual conjecture, with the rendered checks listed. State which of the three book sub-problems (slice, momenta, state) the picture bears on, and say if it bears on none.

### Preview
Item 211 (pending review) addresses the input H_S' by a frozen-cone function Upsilon_n. No details yet; it is not a reading and not to be cited. It will arrive as module A3.

## 5. Released: optional exercise A1-Y
Module A1 has passed, so A1-Y is released: render the b_J = 0 case of print 303 (item (v)). Show side by side the O(epsilon) shell about the boundary of R, the vanishing line-wise derivative (kappa = 0 on every line) and the nonzero weak change, with the exact first-order form of (v). Use only printed formulas; label anything else MODEL-SIDE ADDITION. It is lower priority than A1-X (re-render) and A2-X.

## 6. Edition status
Item 210 is uncommitted working-tree text, 674 pp. in the author's tree, and edition e does NOT contain it; it will appear only in a later edition. Edition e also still has item 209 as uncommitted working-tree text (print pages may shift when committed). Cite both as working tree.

## 7. Standing rules (repeat)
Labels OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL are unchanged and are not for you to change or call "closeable". No progress statements; every picture is a visual conjecture with a rendered check.
