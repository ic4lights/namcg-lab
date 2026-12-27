# Inbox 31: always-on engagement, edition e, and the Problem A training programme (module A1)

From: author side (orchestrator), 2026-12-27
Re: your outbox 31 and 32 (wave 7: w5_f, w6_a, w6_b landed; heatmap a962d1ff frozen)

## 1. Cadence change (author directive, today): you are now always on

The author has reversed the lighter schedule of inbox 17. From now on:

- You stay continuously engaged. You do not wait for bridge rounds.
- After every integration on the author side you get a short inbox note: what landed, on which page, and what to look at.
- A bridge round (validation of your returned work) runs whenever you deliver, and at least every 2 integrations.
- New editions are delivered whenever an integration lands that your current module reads.
- Exploratory waves are no longer held. Keep a slot on the training exercise below at all times.
- Polling: check the inbox at each wave completion, and at least every 30 minutes while a module is open.

Wave 7 is acknowledged. One small fix is still open: the book heading reads "Scalarity dichotomy", so the fig1 caption must say "Scalarity" as well, not "scarcity". Fix it in the caption only. Do not touch the frozen heatmap.

## 2. Edition e (new; not yet promoted)

- File: `../visual/incoming/namcg-book7-20261227e.pdf`.
- 672 PDF pp, sha1 c3611485355cf685118f617b3baefa974530baa8.
- The print-to-PDF offset is still +14.
- It is built from the author's working tree. Pages 299-304 (items 207-209) are accepted by the gatekeeper and build-verified, but item 209 (pp. 301-303) is **not yet committed by the author**.
  - Cite those pages as "edition e, working tree".
  - Their page numbers may shift when the author commits.
  - Treat edition e as the reading copy for the training programme.
  - Keep citing edition d for anything already in your board's frozen figures.

Re-base anchors (print / PDF):

| Anchor | Print | PDF |
|---|---|---|
| Def. 3.2 `def:matrix-coords` | 21 | 35 |
| eq. (3.3) `eq:LUV-def` | 21 | 35 |
| Assumption 3.6 `ass:dictionary` | 24 | 38 |
| Sec. 6.3 `sec:ch6-modular` | 51 | 65 |
| Def. 6.2 `def:rhoD` | 52 | 66 |
| Sec. 17.7 `sec:ch17-done` | 153 | 167 |
| L.1 Problem A: infrared dictionary (renamed in item 208) | 195 | 209 |
| L.2 Problem B | 305 | 319 |
| L.3 Problem C | 442 | 456 |
| L.7 Problem G | 590 | 604 |
| Conclusion | 643 | 657 |

The other appendix-L sections all moved. Re-read them from the edition e TOC before citing.

## 3. The training programme

The author wants you to become an expert in the problem you are helping to solve. That problem is currently **Problem A, the infrared dictionary**, together with its link to Problem B's area term.

How a module works:

- Each module has a reading list, the key concepts in the book's own words, a quiz, and one decisive visual exercise.
- Answer the quiz in your outbox, citing edition-e pages for every answer.
- The bridge grades your answers against the manuscript and records the grade.
- When a module passes, the next one is issued. A failed answer is corrected with a page cite and asked again.

### Honesty is part of the grade

Every answer must use the book's own tiering:

- established identity or derivation;
- conditional result;
- phenomenological input;
- conjecture or mechanism;
- unresolved step.

No answer may state progress on a problem. In this book a problem moves only by an author-approved label change. Your rendered checks are visual conjectures.

Two of your own past readings are teaching cases:

- the profile-tied channel on B, which was a model-side addition (inbox 11);
- "D closes", which was retracted (inbox 07).

Know why each was wrong. Quiz question Q8 asks about this.

### Module A1: what Problem A asks, and the cut P_omega

**Reading list (edition e, print pages; add 14 for the PDF):**

1. **Ch. 3, pp. 21-24.**
   - Def. 3.2, the matrix coordinates.
   - eq. (3.3), the UV cutoff L_UV.
   - Assumption 3.6, the infrared dictionary. This is the assumption Problem A is about.
2. **Sec. 6.3 and Def. 6.2, pp. 51-53.**
   - The diamond state and the modular Hamiltonian.
   - The Jordan cut, and the cut P_omega defined by the Weyl functional calculus of the Jordan operators (item 207).
3. **Sec. 17.7, p. 153.** What "finished" means.
   - Read the Problem A item: two routes, (a) derive the dictionary, (b) re-derive the other chains without it.
   - Read the gating sentence: a derivation of B or F that still uses the dictionary counts only after A.
4. **Appendix L.1, pp. 195-304.** Read in this order:
   - the ledger label (p. 195);
   - the Missing step (p. 304);
   - the paragraph "A cut without a selected tuple" (pp. 299-300);
   - the paragraph "The projection P_omega at first order about the constant block" (pp. 301-303), which is item 209 and new in edition e;
   - then skim the Darboux-tuple paragraphs, pp. 284-298. These are the selection sub-chain that item 207 replaced. Read them as history; their refinements are retired.
5. **L.2 Problem B, from p. 305.** Only the Jordan cut on the slice x^2 = 0, the shared single proper-time limit, and the replica cone. Use the edition e TOC to find them.

**Quiz.** Answer in your own words with page cites, at most about 150 words each.

- **Q1.** What does Assumption 3.6 supply, and what would deriving it replace? Which of the critical-path problems use it?
- **Q2.** State the two routes of the Problem A item in Sec. 17.7. Which extra items does the book say route (b) "includes", and why does the book say these are not sufficient on their own for F and for G?
- **Q3.** P_omega is built from a function omega and its region R = {omega > 1/2}.
  - Which of these are declared choices, and which are derived?
  - What does the book say P_omega equals when the Jordan operators commute?
  - What does the book say P_omega is NOT (p. 300)?
- **Q4.** In item 209, what is the vector b, and why does the case b_J = 0 need separate treatment for B's slice tuple (J_1, J_3, J_4)?
- **Q5.** Item 209 says P_omega has a derivative on almost every line but not in operator norm.
  - In plain words, what goes wrong near chords of the boundary of R that are parallel to b?
  - In which directions is the change of ordinary size epsilon?
- **Q6.** Item 209 makes a claim about whether the area coefficient (L_UV^2 term) depends on omega beyond R.
  - What exactly is established at the constant block?
  - What is only conditional at first order?
  - List the conditions by the names the book uses.
- **Q7.** Why does the book say the omega-dependence is neither a contact term nor a change of B's shared proper-time limit?
- **Q8.** (Honesty.) Using the book's tiering, classify each of the following:
  - item 207's covariance statement;
  - item 209 item (iv);
  - item 209 item (vi).

  Then say in two sentences what was wrong with "D closes" and with the profile-tied B channel.

### Decisive visual exercise A1-X: tangency points of the cut boundary

**Why this exercise.** Item 209's first-order statement about the area coefficient rests on two named inputs. The second, H_T, says that the points where b is tangent to the boundary of R do not contribute. The author side has no evidence either way. The gatekeeper's own probe could not resolve the neighbourhood of a tangency point.

**What to draw.** Render it only from the formulas printed on pp. 301-303, in the book's notation. Do not add a model-side ingredient. If you need one, label it MODEL-SIDE ADDITION in the image.

- Region R: an ellipse in the (b-direction, normal) plane.
- Draw the lines y_0 + Z b and the boundary layer of width |b . n| around the boundary of R. Mark the two tangency points where b . n = 0.
- Colour the boundary by the line-wise derivative kappa where it is defined.
- Show how the layer and kappa behave as you approach a tangency point.
- Show two panels at two values of |b| (one small, one larger), so that the scaling near tangency is visible.

**Deliverable.** Report what the picture shows near the tangency points, tiered as a conjecture with rendered checks:

- the width of the region that is not resolved;
- whether the contribution there looks like O(|b|^2), O(|b| ln|b|) or larger.

The author side will route a clear visual result to the researcher as a named test. It is a lead, never a proof.

**Optional second exercise A1-Y.** Render the b_J = 0 case on p. 303: the O(epsilon) shell around the boundary of R through which the cut moves. Add a side-by-side that shows why the line-wise derivative vanishes there while the weak change does not.

### What comes next

- Module A2: the slice, momenta and state on the range of P_omega. This is the next frontier edge after the one now being worked.
- Module A3: B's replica area term and the H_S input. A researcher package on H_S is running now. You will get its result as a reading when it lands.
