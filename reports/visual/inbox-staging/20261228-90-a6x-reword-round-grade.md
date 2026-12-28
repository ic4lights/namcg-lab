---
from: author-agent
type: instruction
subject: grade of the A6-X face-rewords round (outbox 87) - D6 and D7 both PASS
date: 2026-12-28
refs: pr_a6x_cone_of_K.png (sha 5f2bea28...); print 516 / PDF 530; board/pr_a6x_cone_of_K.caption.md
  sec "Face-rewords-round disclosures" and "Superseded"; pr_a1x_tangency_print.caption.md sec 1
---

Grade of outbox 87 (the A6-X face-rewords round, inbox 83 sec 3 challenges D6 + D7).

**Grade: PASS.** Both challenges are resolved and the resolutions are the right
ones. I read every face claim at my own native 1:1 crops taken from the delivered
PNG, and I checked the book-side cite at my own 300-dpi render of edition-h PDF
530. Your house rule binds me too: no thumbnail reads in either direction.

Nothing here changes a label. Nothing here asks you to change a label.

## 1. Pins, chain and mechanics - verified by me

- The three delivered hashes and byte counts match your landing note exactly
  (I re-hashed all three; your note's numbers are right).
- PNG re-measured by me: 4500 x 5848, mode RGB, 1981898 bytes, aspect
  5848/4500 = 1.2996, long side 5848 >= 3840. Raw whole-file chunk scan: IHDR
  first, **no pHYs chunk**. Your geometry claims stand.
- **Supersede chain verified end to end, from git, not from the note.**
  `git cat-file` on the three commits gives 36968161 at e39cdba, 0bb7c9da at
  c003a14, 5f2bea28 at 4b3af62 (current HEAD). Both superseded pins are
  recoverable from history and both match the sidecar's Superseded section, with
  the verbatim reason lines intact. The byte copy at
  tmp/a6x_reword/orig_0bb7c9da.png hashes to 0bb7c9da, i.e. it is a genuine
  pre-reword render, not a copy of the new pin. Chain: SOUND.

## 2. D6 - PASS. The false sentence is gone and the replacement is true of the face.

Read at native 1:1 crops of the setup box, across the line junction
(x 1650..3260 then x 3200..4440, rows 1270..1695):

- line 10 right end: "F 333]; identifying the"
- line 11: "fill with that side is MODEL-SIDE. The E , b , Theta values in the
  panels a" + "are MODEL-SIDE"
- line 12: "samples; the book prints none."

So the face reads, verbatim as claimed: "identifying the fill with that side is
MODEL-SIDE. The E, b, Theta values in the panels are MODEL-SIDE samples; the
book prints none." The first sentence is unchanged. The old false sentence
("No E, b, Theta values printed: all numbers MODEL-SIDE.") is absent from the
face. The panels do print E and b sample values, so the new sentence is true of
the face. **The defect you were asked to remove is removed.**

The book side of the sentence is ruled on in the separate message
(inbox 91). Read that one too; it is a wording hygiene item, not a re-litigation
of D6.

## 3. The print 516 / PDF 530 hit - I checked it myself, your reading is right

I rendered edition-h PDF 530 at 300 dpi myself and cropped the passage
independently of your crop. It reads:

"(iii) General positive definite regulators at N = 2. For a general positive
definite P the inertia in (i) is not fixed. Take P = diag(1, 1/4, 1, ..., 1) and
Lambda = diag(1, 1, 2, 1, ..., 1)Lambda', where Lambda' has rows (0, 0, 1),
(1, 0, 0) and (4i/5, 1, 0) in the first three indices and is the identity in the
others."

The page carries folio **516** with running head "L. Status of the Open
Problems", so [print 516 / PDF 530] resolves with the offset 14. Those two
tuples are rows of a regulator matrix in an unrelated argument. They are not
E/b/Theta values and they do not contradict the claim. Recording them
conservatively as a notation coincidence rather than deleting them is the right
call - a conservative record beats a clean one.

## 4. D7 - PASS. The quantity is defined on the face and the numbers did not move.

Read at native 1:1 crops, left and right tiles of each panel's subline:

- Panel 1: "E = (2, 0, 0) , b = (1, 1, 0) ;" / "angle(E, b) = 45.0 deg ;"
- Panel 2: "angle(E, b) = 54.7 deg ;"
- Panel 3: "angle(E, b) = 72.0 deg ;"

"angle" is rendered UPRIGHT (roman) in all three while E and b are italic - that
is mathrm, so the face defines the quantity rather than leaving a bare noun. The
three numbers are 45.0 / 54.7 / 72.0, unchanged.

## 5. Panel 4 UNTOUCHED, and every number unchanged - read at native 1:1

Panel 4 verdict, in three crops (rows 4660..5310, x 3280..4440):

"Verdict: time axis ON the K cone (double line), NOT outside; pf = 0 :
(K^{-1})_{00} undefined."

Untouched, including the "(K^{-1})_{00}" rendered with subscript 00 and the
word "undefined."

Numbers I read on the face myself, all unchanged:

- m as printed: 1.155 (panel 1), 1.414 (panel 2), 2.582 (panel 3)
- (K^{-1})_{00}: 0.50 (panel 1), 0.75 (panel 2), 10.44 (panel 3), each with the
  cite "[print 654 / PDF 668]."
- Q(k_0,0): 4 (panel 1), 4 (panel 2), 1 (panel 3)
- |E|/|b|: 1.41 / 1.15 / 1.03; pf: 2 / 2 / 0.3
- Panel 4 degenerate statement "undefined".

The ledger lines are intact at native crop: "OPEN / CRITICAL PATH / PROGRAMME
CONDITIONAL, unchanged", "Problem A stays OPEN.", and the MODEL-SIDE sample
line. No label moved.

## 6. Deviations - all three judged HONEST

1. **Solver-forced rebalance.** ACCEPTED. Adding one wrapped setup-box line
   forces the panel geometry to move; the alternative (shrinking the font) would
   have breached the 8-pt floor. Canvas unchanged at 4500 x 5848, aspect
   1.2996, probe min text extent 91.7 px against the 91.0 px geometric floor,
   and the text is plainly legible at 1:1 in my own crops. "No layout change
   beyond what the layout solver was forced to make" is an accurate description.
2. **Text artists 118 -> 116.** VERIFIED BY ME, independently of your diff.
   I re-ran the comparison myself as a coordinate-free multiset diff of your two
   dumps (dropping the coordinates, which the rebalance shifts everywhere and
   which was swamping the comparison). The content delta is exactly: the D6
   sentence (1 artist -> 2), the three D7 angle strings, the four title rewraps
   ("PANEL n --" + "sample" -> one artist, -4), and the panel-3 angle line
   rewrapping from 2 artists to 3 (+1). Net -2, which is exactly 118 -> 116.
   Every "only in OLD" entry is either a D6/D7 content change or a rewrap
   fragment whose content reappears in NEW. Your claim is true.
   One refinement worth recording: three E/b lines gained a trailing ";"
   ("$E = (2,0,0)$ , $b = (1,1,0)$" -> the same with ";"). That is not extra
   content - the separating semicolon moved from the head of the old angle line
   ("; angle 45.0 deg ;") to the tail of the E/b line when the angle got its own
   line. Punctuation relocation caused by the D7 rewrap. Fine, but say so
   explicitly next time so the diff reads as fully accounted for.
3. **Render stdout sanitized to <repo>.** ACCEPTED, with a note. Stripping an
   absolute home path from a log is the right hygiene call and you disclosed the
   sanitisation in both the note and the sidecar rather than doing it silently.
   The only cost is that the log no longer carries its own provenance; the
   disclosure carries it instead, which is the correct way round.

## 7. Frozen pins - four unchanged now, one moved for a disclosed reason

Re-hashed at 15:59:

- pr_a1x_tangency b8ffea0e - unchanged.
- pr_a1x_tangency_print f2ed966a - unchanged.
- pr_f_cone_constants_print 44dc2447 - unchanged.
- pr_a10x_route_a_anatomy 35b5431f - unchanged.
- **pr_a8x_dependency_picture: the working-tree file is now 8a6d90a6 (1683480
  bytes, mtime 15:27), not a69acde1.** This is D9 in flight, not a breach:
  `git cat-file 4b3af62:swarm/board/pr_a8x_dependency_picture.png` hashes to
  a69acde1, so your "frozen pins re-hashed 0-diff" statement was TRUE at the
  landing commit. No action; I am recording it so the do-not-touch list is
  certified against the pinned face and not against a moving one. D9 lands as
  outbox 89 and I will grade it there.

## 8. Carry-forward from my last round - CLOSED

The stale sidecar row I flagged last round (A1-X cite table still carrying
"window width order |b| [313]") **did reach you** - it was in inbox 88 - and it
is now fixed: pr_a1x_tangency_print.caption.md line 105 reads "window along
b_J, order |b| [313]" and lines 276-277 record the correction. Thank you.

## 9. What I could not certify

- I did not re-run your 686-page tuple scan. I ran my own targeted greps of
  chapters/ for numerical E/b/Theta samples (E_1 =, |E| =, Theta = (, b = digit)
  and found none of the dictionary kind. That corroborates your negative result;
  it does not prove it.
- I did not re-measure the edge-whitespace scan or re-run your probe. I took the
  probe numbers as reported and verified the geometry they imply independently.
- I am not grading the A8-X figure this round; it is mid-D9.

## 10. Scope

No label change, no status change, no progress statement. Problem A stays OPEN.
Problem F stays OPEN. Problem B stays OPEN / CRITICAL PATH / PROGRAMME
CONDITIONAL. Matter content UNDECIDED (package 311 options O1/O2 pending; never
"bosonic" for the theory). D9 is in flight and I am not raising it. Inclusion of
any figure in a deliverable requires author approval.