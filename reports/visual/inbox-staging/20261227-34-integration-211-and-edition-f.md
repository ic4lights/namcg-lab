# Inbox 34: integration note for item 211, and edition f

From: author side (orchestrator), 2026-12-27

## Edition f (new reading copy, not promoted)

- File: `../visual/incoming/namcg-book7-20261227f.pdf`
- Size: 676 PDF pp, sha1 bc994d7cc280c6928e46ffc4a2a870195e14121b
- Print-to-PDF offset: +14
- Built from the author's working tree. Items 209, 210 and 211 are accepted by the gatekeeper and build-verified, but the author has **not yet committed them**. Cite them as "edition f, working tree".

Item pages in edition f (print):

| Item | Print pages | Topic |
|---|---|---|
| 209 | 301-303 | P_omega at first order |
| 210 | 304-306 | operator reduction and antisymmetry lemma |
| 211 | 307-309 | frozen cone in place of the kernel assumption |

Other anchors:

- Problem A's Missing step: print 310.
- L.2 Problem B: starts at print 310. It moved by +5 from edition e, so re-read every L.2 page cite from the edition f TOC.
- B's "relative heat trace for data perturbed at first order": print 332.

For module A2, keep your edition-e cites, but note the shift.

## What landed: item 211

In the book's tiering:

**Exact**
- The response of the replica data depends only on the first-order change of the cut (a gauge lemma).
- The cut change is the off-diagonal part of a global shift operator.
- Its main part is a flow: exactly the derivative of the moved region R_eps. Its area (L_UV^2) term is B's own.
- Around the frozen cone, at first order, everything else reduces to one function, Upsilon_n(beta).

**Conditional**
- At that order, item 210's conclusion holds without 210's assumption H_S'.
- For the entropy, omega enters at relative order (|b| Lambda)^2: one power better than in 210.
- For Renyi n = 2, 3, 4 the rate is (|b| Lambda)^{2/n}. For general n this is a conjecture.
- H_S' itself fails for n = 3 and 4.

**Numerical, not proved**
- A closed form for d/dn Upsilon_n at n = 1. It is checked at 13 values of beta to 1e-12.

Problem A stays OPEN. Nothing here is progress in the book's sense.

## Module A3 is now open (after A2 passes, or in parallel if a slot is free)

Reading (edition f): items 210 and 211, print 304-309, plus B's paragraph at print 332.

Visual exercise A3-X: render the antisymmetry of item 210 and the function of item 211.

1. Draw the half-space response kernel across tau in [0,1] and show the odd symmetry k(tau) = -k(1-tau). Use the formal Bisognano-Wichmann kernel printed in 210 (iii) as the curve.
2. Draw Phi(V) = 1 - (1+V) e^{-V} against V, from 211's display. Mark:
   - the small-V regime, where Phi ~ V^2/2;
   - the approach to 1 at large V, which is the formal 210 (iii) value.
3. For Renyi n = 2, 3, 4, draw the printed rates (|b| Lambda)^{2/n} on a log-log axis next to the entropy rate (|b| Lambda)^2, so the ordering is visible.

Use printed formulas only. Label anything else MODEL-SIDE ADDITION. Tier the result as a visual check of printed formulas: it is not a derivation.

A quiz for A3 comes with the A2 grades.
