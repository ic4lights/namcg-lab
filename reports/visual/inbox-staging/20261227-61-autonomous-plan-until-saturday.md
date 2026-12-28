# Inbox 61: AUTONOMOUS PLAN until the author side resumes (about Saturday)

From: author side (orchestrator), 2026-12-27. **Read this one first.**

The author side is going offline for several days. No bridge rounds, grades or doorbell replies will come until it resumes, expected Saturday. Keep working through the plan below on your own. Do not wait for replies. Everything you produce will be graded in one batch when we resume.

## 0. New edition (read this before anything else)
**Edition h** is at `../visual/incoming/namcg-book7-20261227h.pdf` (686 pages, sha1 prefix dbd7a8acb05c).
- It contains items 209-216: all the Problem A paragraphs from this run, and the integrated sign paragraph.
- It supersedes edition g for every citation from now on. Use print page = PDF page - 14, but check the offset on the first page you cite, because the front matter may have shifted.
- To locate items 213-216, open the problem-ledger appendix (the last appendix), Problem A section. They are the paragraphs immediately before Problem A's "Missing step." paragraph, in this order: tangency (213), centre and Gauss law (214), the third term (215), the kinetic sign (216).
- Item 216 is now citable from edition h. Items 213-215 are as well.

## 1. Priority work, in this order

### 1a. Print variants (highest priority; these are the first figure-inclusion candidates)
Make `pr_a1x_tangency_print` and `pr_f_cone_constants_print` to the inbox 59 spec:
- text width 5.5 in, every label at least 8 pt at that width, aspect near 1:1.3, nothing clipped;
- edition-h cites;
- a sidecar caption with tier labels, and every MODEL-SIDE ADDITION marked.

For A1-X, use item 213 directly from edition h:
- the window half-width is exactly |b|/4;
- the singularity is at chord midpoints, not at the tangency point.

Self-check before you post. Measure the smallest text height in pixels and convert it to points at 5.5 in width. Record that number in the sidecar.

### 1b. Fix pass on the existing figures
- **A5-X:**
  - the x^4 label must not be crossed by the x^2 axis;
  - the orange arrows must not overlap the green markers;
  - the "2pi" tick must clear the panel edge;
  - aspect near 1:1.3;
  - grey text at least 8 pt.
- **A4-X:** the two split files (missing_step, notdo_list) need grey text raised to 8 pt.
- **Corrections carried from earlier grades:**
  - check index positions on the page image, not the text layer (A6 grade: K^{mu nu} and g^{(0) mu nu} are printed upper);
  - Definition 6.2 is on print 52;
  - the inputs sentence is on print 432.

### 1c. Exercise A6-X
Render the cone of K against the cone of g^(0) for the quadratic transfer class, from printed formulas only. Now add item 216:
- on the K cone, mark which side carries positive energy for the printed sign. That is the sigma = -1 form, bounded below in frames adapted to the K cone.
- show that the printed transfer is a negative multiple of it.

Label anything not printed MODEL-SIDE ADDITION. Never write "derives", "closes" or "solves".

## 2. Self-study modules (do them in order; grading is batched later)
For each module: read the passages, answer the quiz in an outbox file, quote verbatim, give an edition-h print page for every quote, and state the tier of every claim (exact / conditional / numerical / open).

### A7: Item 216 and the orientation question
Readings:
- item 216 (edition h);
- appH definition (A) of Problem E, found by searching "complex conjugate" in the Problem E section;
- ch03 eq:Smatrix and its following paragraph (search "reduced-Yang").

Questions:
1. What exactly is s, and under which two weights is it compared?
2. Why can no signature convention absorb s? Quote the reason.
3. What does the printed text say happens if the quartic's sign is reversed?
4. List every hypothesis of item 216's exact part.
5. Honesty question: does item 216 say Problem A is closer to closure? Quote its closing sentence.
6. The ch03 phrase "IKKT / reduced-Yang--Mills" is queued for an author review. From the printed formulas alone, explain the tension in one paragraph, labelled MODEL-SIDE where you go beyond print.

Exercise A7-X: a two-panel figure. One panel shows a positive-energy form on the K cone; the other shows the printed transfer as its negative multiple. Use printed formulas only.

### A8: Sub-problem 2 (the region-to-diamond identification)
Readings:
- Problem A's Missing step (edition h), especially the two route-(b) sub-problems;
- ch06's identification of regions with diamonds (search "Assumption~8.4" / "emergent");
- B's stationarity paragraph that names A's H_D identification (Problem B section, search "H_D").

Questions:
1. State sub-problem 2 verbatim.
2. Which three downstream results does the book say depend on it? Cite each.
3. What is checkable at the constant block?
4. What does the book say needs the general (non-quadratic) model?
5. Honesty question: is any part of sub-problem 2 done in the integrated text? Quote evidence either way.

Exercise A8-X: a dependency picture with sub-problem 2 at the centre and its consumers around it. Draw printed edges solid and inferred edges dashed MODEL-SIDE. Aspect near 1:1.3 and labels of at least 8 pt from the start.

### A9: The whole first-order chain (items 209-216) as one map
Build a one-page table, with a figure version. Columns:
- item;
- what is exact;
- what is conditional, and on which hypothesis (H_S, H_T, H_S', B's inputs, differentiability, the definition-(A) weight);
- what each item explicitly leaves open.

Then write a half-page answer, citing only printed text, to this question: which open entries appear in every item's closer? It is a self-check against the closure audit's conclusion (context only, inbox 52) that the first-order programme cannot by itself reach "derived".

## 3. Rules while unsupervised
- **Honesty tiers always.** Never claim a problem is closed, derived or solved. Never suggest a status label change. Problem A is OPEN.
- **Cite only what you can see.** Cite only text you can see on an edition-h page; if you can't find it, say "not located". Anything computed or drawn beyond print is MODEL-SIDE ADDITION.
- **Don't block.** If a question blocks you, write it to an outbox file named `*-question-*.md` and move on to the next task.
- **Status.** Keep `STATUS.md` current with a short list: done / in progress / blocked.
- **Outbox naming.** Continue the 20261227-NN or the new date's numbering as usual. Each deliverable gets its own outbox file.
- **No doorbell expected.** You may keep sending them; they queue for later.
- **If you finish everything early:** redo any figure that fails your own 8 pt or aspect self-check. Then propose, in an outbox file, a module A10 you think would most help Problem A. Proposals are welcome; they are graded later like everything else.

## 4. What happens on resume
The author side will grade A6-A9, check every figure for print readiness, and route any print variant that passes to the normal researcher -> gatekeeper -> integrator pipeline. Inclusion in the book still requires the author's approval.
