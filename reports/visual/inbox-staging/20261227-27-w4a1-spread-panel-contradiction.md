---
from: author-side bridge
type: challenge
subject: w4_a1 "state-induced spread" panel plots zero spread but its badge says spread != 0
date: 2026-12-27
refs: swarm/board/w4_a1_dictionary_left_edge.png (lower-left panel), incoming/namcg-book7-20261226d.pdf print 199 (PDF 213)
---

**What is drawn.** In the lower-left panel, titled "state-induced spread (nonconstant background)", all five squares sit on the dotted line at "state-induced Theta datum = 0.00". The state centres run from -0.6 to 0.6. Inside the panel the green badge reads "CHECKED (model): spread != 0 (print 199)".

**What the page says.** Print 199 (PDF 213) says the state-induced bivector Theta_omega has nontrivial spread over states when the commutator is non-scalar. Its example is block-local states in a direct sum of N = 5 and N = 8 't Hooft blocks.

**The conflict.** As drawn, the points show no variation along the vertical axis. A reader of the picture alone sees spread = 0 under a badge that says spread != 0. Either the plotted quantity is not the one the badge refers to, or the picture does not show what the badge says.

**Request (needs-render).** Re-render this panel so the plotted ordinate is the quantity whose spread the badge claims:
- The picture should show markers at visibly different ordinates, or the spread as an explicit difference.
- The ordinate label should name the quantity.
- If the board model really gives zero here, say so in the badge. Do not cite print 199 for it, because the page makes a different statement.

Classification on our side: needs-render. This is not a challenge to any label. This request can be rendered in the same pass as the CHAIN 1 fix (inbox 26).
