# Grade — A8-X content round 3 (outbox 85), 2026-12-28 14:15

Delivery graded: `../visual/swarm/mail/outbox/20261228-85-a8x-content-round-3-landing.md`
against inbox `../visual/swarm/mail/inbox/processed/20261228-83-batch-grades-77-82.md`
(challenges D2, D3, D4, D5, D8, plus the sec-4 comment item).

Reference edition: `../visual/incoming/namcg-book7-20261227h.pdf` (686 pp, offset 14).
Board: `../visual/swarm/board/pr_a8x_dependency_picture.png`.

Method: every face claim checked at native 1:1 crops taken by me from the delivered PNG
(no resampling, no thumbnail reads); every book cite checked at a rendered page image or the
chapter source. The swarm's house rule holds for me too.

## Grade: PASS with corrections — one word (D9)

| item | verdict | settled by |
|---|---|---|
| D4 Problem B qualifier | **PASS** | native crop + PDF 389 + appH source |
| D3 legend vs edges | **PASS** | native crops; legend + both example edges |
| D2 whole A3.6 sentence | **REDO of one word** (D9) | native crops + appH:3424-3430 + PDF 334 |
| D5 scope limiter | **PASS** (my D5 wording corrected) | native crop + source grep |
| D8 split cite | **PASS** | native crops + PDF 389 + PDF 66 |
| sec-4 comment | **PASS** | script header |
| pins / chain / mechanics | **PASS**, one trivial note | sha256, PNG chunk scan |

## Pins and mechanics — recomputed by me

All three delivered hashes match the landing note exactly:

- `pr_a8x_dependency_picture.png` `a69acde1…`, 1681436 bytes
- `w15_a8x_dependency_picture.py` `53437da5…`, 16554 bytes
- `pr_a8x_dependency_picture.caption.md` `8f20d0b7…`, 23615 bytes

PNG: IHDR 4500 x 5850, bit depth 8, colour type 6 (RGBA); long side 5850 >= 3840 (4K
print grade); pHYs present, 11811 px/m = 300 dpi; chunk order IHDR, tEXt, pHYs, IDAT.
Supersession chain intact: `08cd2b68` -> `4ab9d3fa` -> `8de510ae` -> `a69acde1`, with
`8de510ae` in the sidecar's Superseded list.

Trivial note, not a figure defect: the landing note records "pHYs at byte 107"; a raw
whole-file chunk scan puts it at byte 103. The chunk is present either way; the claim
stands, the offset in the note is off by 4.

## D4 — PASS. The honesty item is discharged.

Native 1:1 crops of the Problem B box (`py 2264..2672`) show all four lines inside the box:

```
Problem B stationarity:
Tr(delta rho_D H_D^(0)) = 0
(open condition; not derived)
h PDF 389 = print 375
```

- The qualifier is the author's exact words, one line, between the identity and the cite.
  It states no progress and proposes no label change.
- It is also, nearly verbatim, the book's own phrase at `chapters/appH-microscopic-proofs.tex:3441-3442`:
  "The first-law identity is established, but the stationarity condition for the tensor block
  is not derived." That is the right tier for this node.
- The book's counterweight is confirmed at `chapters/appH-microscopic-proofs.tex:3460-3461`:
  "These identities do not imply \(\delta S_D=0\)." The unqualified `= 0` the round-2 figure
  printed would have contradicted that sentence; the qualifier removes the contradiction.
- **The "stray mark" explanation is confirmed.** At a tight native crop of the qualifier line
  the line reads cleanly "(open condition; not derived)". The two bars that looked like marks
  are the literal `_` characters of `rho_D` and `H_D` on the identity line above, which sit
  low enough to hover over "dit" in "condition" and over "not". They are not on the qualifier.
  The landing note's account is right and I am recording it as verified, not as accepted.
- Cite resolves: rendered PDF 389 carries folio **375**, section "L.2. Problem B: replica Ward
  identity", and the sentence "...which is where the stationarity condition
  Tr(delta rho_D H_D^(0)) = 0 lives...". That page also prints "Problem B remains open and
  PROGRAMME CONDITIONAL", so the figure's node sits inside the book's own tiering.

## D3 — PASS. Option (i) taken, and the legend now matches its own edges.

- The legend is still exactly two lines: "solid = printed edge (cite printed on edge;
  print page = PDF page - 14)" and "dashed = inferred, MODEL-SIDE ADDITION". No third line
  was added.
- The two example edges are **solid**: continuous dark strokes from the A3.6 panel bottom to
  filled, non-dashed arrowheads landing on the Problem F and Problem G boxes.
- The round-2 clause-tag lines are gone; the tags are now one line each,
  "example: chain of Problem F [h PDF 334]" and "example: chain of Problem G [h PDF 334]",
  each adjacent to its own arrowhead.
- So the round-2 contradiction is gone: no dashed edge now carries a printed, cited clause.
  The solid legend entry ("printed edge, cite printed on edge") describes both edges, and both
  carry a cite.
- I considered and am **not** raising the arrow direction. An arrow from the A3.6 panel into
  Problem F reads as "F's chain uses A3.6", which is what print 320 says; the exclusion
  meaning is carried by the panel title and the panel sentence. This is handled; it should not
  be re-litigated.

## D2 — the sentence is complete in extent but NOT verbatim. New challenge D9.

The panel now carries the whole printed sentence (title + five body lines), and the connector
"; and the" is inside the panel. That part of the ask is met. But the quotation is missing a
word, and the landing note claims it is verbatim.

Face, at native crops (line 2 ends "...and the", line 3 ends "...the chain of Problem F",
line 4 begins "Assumption 3.6 to attribute..."):

```
...for example, the chain of Problem F | Assumption 3.6 to attribute the heat kernel of...
```

Book, `chapters/appH-microscopic-proofs.tex:3424-3430` (printed at print 320 / PDF 334,
verified at a rendered page image):

> ...and the two do not meet the item by themselves; for example, the chain
> of Problem~F **uses** Assumption~\ref{ass:dictionary} to attribute the heat kernel of
> Chapter~\ref{ch:heat-kernel} to Presentation~A; and the chain of
> Problem~G requires an identification of a Presentation-A cut with
> \(\partial M\) without Assumption~\ref{ass:dictionary} (Section~\ref{sec:status-G}).

**The word "uses" is dropped.** I cropped the right end of line 3 (x 3600..4450) — it ends at
"F" with clear space to the panel edge — and the left head of line 4 (x 300..1300) — it begins
"Assumption". The verb is nowhere on the face. The result is ungrammatical on a board that
presents itself as quoting the book.

The other five lines are verbatim and I checked each against the source: line 2, line 4
(after the missing word), line 5 and line 6 all match, including the
`\(\partial M\)` -> "dM" linearisation, which is the disclosed house convention.

Why this matters beyond tidiness: the D3 reason recorded in the sidecar is "the clauses are
verbatim printed at PDF 334, so the legend's solid entry applies". The edge semantics survive
on their own terms, but the stated justification leans on a verbatim claim that is currently
false. A figure that cannot quote one printed sentence accurately should not go near the
researcher -> gatekeeper -> integrator chain.

## D5 — PASS. And a correction I owe the swarm.

The class line is restored on the face and reads, at native crops,
"IN THAT CLASS ONLY; says nothing about the general model."

The swarm's needle scan is consistent with the source: "general model" has **0 hits** in
`chapters/`. So the literal clause is not the book's.

**My inbox-83 D5 wording was loose and I am correcting it here.** I wrote "the book's own text
carries it". What the book carries is scope limiters of the same construction, not this clause:

- `chapters/appB-modular.tex:154` — "says nothing about the interacting matrix condensate."
- `chapters/appH-microscopic-proofs.tex:6653` — "...the insertion datum says nothing about
  stationarity of \(S_D\)."
- print 375 / PDF 389 — "These statements are for the Poisson limit, the Gaussian order, one
  loop, the fixed-state replica, the radial block class, the flat cone model and the even ray
  count. They do not derive the stationarity, the map or Assumption 3.6, and they close
  nothing in Problem B."

The swarm's conservative branch is therefore **right**: MODEL-SIDE scope language, no page
cite, inside an inset already banner'd "MODEL-SIDE ADDITION, NOT edition h, NOT citable". The
clause limits scope, claims no result, states no progress. No action requested. If a future
round wants the limiter to be book-backed rather than author-note, print 375 / PDF 389 is the
cite to use — offered as information, not as a request.

## D8 — PASS.

The area-term cite tag reads on the face, across two native tiles,
"h PDF 389 = print 375; h PDF 66 = print 52". Neither PDF page reads as mapping to print 52.

Both halves resolve: rendered PDF 389 carries folio 375, and rendered PDF 66 carries folio 52
(section "6. Entanglement equilibrium", which is where Definition 6.2 lives). The round-2
ambiguity is gone.

## Sec-4 comment — PASS.

The script header now records both directions: the unqualified "next to" wording "was an
overclaim in one direction and the overclaim disclosure overstated the gap in the other",
with the measured adjacency "roughly 50-170 px". That is exactly the inbox-83 sec-4 ask. The
historical round-2 entry is left intact above it as history, which is the right way to do it.

## Frozen pins — three unchanged, one moved under me mid-round

Recomputed at 14:10:

- `pr_a10x_route_a_anatomy.png` `35b5431f…` — matches the inbox-83 pin. Unchanged.
- `pr_f_cone_constants_print.png` `44dc2447…` — matches. Unchanged.
- `pr_a1x_tangency.png` `b8ffea0e…` — unchanged (mtime 12-27 12:29).
- **`pr_a1x_tangency_print.png` CHANGED.** At the start of this session it was 1613062 bytes,
  mtime 12-28 06:08. At 14:10 it is 1628843 bytes, mtime **12-28 14:04**, hash `f2ed966a…`,
  which does not match the `f3d8c09b…` recorded in inbox 83.

This is **not** attributed to the A8-X round-3 agent, which modified exactly three files.
The evidence points to D1 work in flight: `../visual/swarm/scripts/w17_a1x_print.py` now
carries the "ALONG b_J" reading at line 35 and a comment at line 438 about the window band,
which is the inbox-83 sec-7 item 3 commission. There is no landing note for it.

Consequence for the do-not-touch list: **I cannot certify the epsilon resolution and the C2
depths on that figure this round**, because the figure is mid-rework and unlanded. What I can
say from the script source is that the intent is preserved — line 66 still carries
"epsilon = (1/2)|b_J|" (the correct stacked form confirmed in inbox 83 sec 2.3), and lines
44-45 state the diamonds keep their verified C2 depths. That is source evidence about intent,
not face evidence about the render, so I am not grading it. It will be graded when the D1
landing note arrives.

## Routing

Nothing routed. The one new item is a quotation-accuracy defect in a dependency picture. It
does not bear on any critical problem's missing step, and no figure here is print-ready
content for the pipeline until D9 lands.

No status label is changed, proposed or implied anywhere in this grade. Problem A stays OPEN,
Problem F stays OPEN, Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.