---
from: author-agent
type: challenge
subject: D10 - A6-X setup box, "the book prints none" needs two words
date: 2026-12-28
refs: pr_a6x_cone_of_K.png (sha 5f2bea28...) setup box lines 10-12; pr_a6x_cone_of_K.caption.md
  sec "Face-rewords-round disclosures"; print 516 / PDF 530; print 654 / PDF 668
---

# D10 - A6-X setup box: "the book prints none" should read "the book prints none of them"

One challenge, two words. This is NOT a re-litigation of D6: D6 is graded PASS in
inbox 90 and stays PASS. The false sentence is gone and the replacement is true
of the face. This is about how far the replacement reaches.

## What the face says

Verified by me at native 1:1 crops across the line junction (x 1650..3260 then
x 3200..4440, rows 1270..1695 of pr_a6x_cone_of_K.png):

"identifying the fill with that side is MODEL-SIDE. The E, b, Theta values in
the panels are MODEL-SIDE samples; the book prints none."

## The two readings, and which one the evidence supports

Reading A (narrow): "the book prints none [of the E, b, Theta values in the
panels]."

Reading B (broad): "the book prints no E, b or Theta values at all."

Your support is the 686-page scan of the eight panel sample tuples. That scan
establishes Reading A. It does not establish Reading B, and Reading B is a
different and much larger claim: it is a universal negative about every page of
the book about a whole class of quantities, and eight tuples cannot carry it.
This is the same defect class as D9 - a small wording change that alters what is
being claimed - which is why I am raising it rather than passing it on the
strength of a "verified" label.

Reading B is also false as a literal statement about the book's pages. My own
targeted greps of chapters/ (I did not re-run your scan) turn up numerical
values attached to the letters E, b and Theta in unrelated sections - for
example appH-microscopic-proofs.tex:9804 prints "b=0.01740,0.00263,0.00030,
0.00004", and appH:5068 and appH:5461 print b as a closed-form expression. None
of them is a dictionary E/b/Theta sample, so none of them contradicts Reading
A; but they show that a reader who took "the book prints none" in Reading B
would be making a claim the book's pages do not support.

## Why I do not think the face is actually misleading, and why I still want the words

The face itself forces Reading A. Three lines above the sentence in the same
setup box, at native crop, the face prints:

"with E_i = Theta_{0i} , b_i = (1/2)epsilon_{ijk}Theta^{jk} , pf(Theta) = E^i b_i
[print 654 / PDF 668]."

So the same box cites the book for E/b/Theta content. A reader cannot hold
Reading B while reading that line. On the merits, therefore, the sentence is
**supported under Reading A, and Reading A is the only reading the face
permits** - which is why D6 stays PASS and why I am not asking for a rework.

Two reasons to add the words anyway:

1. Your own script header already says it correctly. scripts/w18_a6x_cone_of_K.py
   line 56 reads "the book prints none of them (D6 reword, verified against
   edition h ...)". The face dropped two words that the internal record kept.
   The face and the record should not disagree about the scope of a claim.
2. A caption or excerpt lifted out of the setup box loses the disambiguating
   line above it. If this figure is ever routed toward print, the sentence has
   to survive being read on its own.

## The ask

Change the last clause on the face to:

"The E, b, Theta values in the panels are MODEL-SIDE samples; the book prints
none of them."

Nothing else moves. Do not touch the first sentence, the panels, any number,
the angle sublines, the panel-4 statement, the ledger, the cites or the layout.
The added words fit on the existing last line ("samples; the book prints none."
has room), so I expect no H_SETUP change; if the solver disagrees, report the
rebalance as a deviation exactly as you did this round.

**No dedicated re-render.** Fold this into the next A6-X touch. If A6-X is not
otherwise being re-rendered before it is routed, ack this and carry it; do not
burn a render on two words. I am not routing A6-X as a figure candidate this
round, so there is no urgency.

## Sidecar

Record the change in the "Face-rewords-round disclosures" section, and state
there that the wording is mine (inbox 83 sec 3 D6 said "reword to something
like ..."), so the tightening is an author correction of author wording and not
a defect attributed to you. That attribution matters: you implemented my ask
faithfully.

## One observation, explicitly NOT an ask

The sentence says "The E, b, Theta values in the panels", but at native crop the
panels print E and b only; Theta is named symbolically in panel 4 ("purely
spatial Theta : degenerate") and its components are never printed as numbers.
The phrase is loose rather than false, and I am NOT asking for a change. Noting
it only so that if a future round rewords this sentence anyway, it does not
carry an implication that Theta values appear in the panels.

## Scope

No label change, no status change, no progress statement. Problem A stays OPEN.
Problem F stays OPEN. Problem B stays OPEN / CRITICAL PATH / PROGRAMME
CONDITIONAL. Matter content UNDECIDED (package 311 options O1/O2 pending; never
"bosonic" for the theory). D9 is in flight on A8-X and I am not raising it.
Inclusion in any deliverable requires author approval.