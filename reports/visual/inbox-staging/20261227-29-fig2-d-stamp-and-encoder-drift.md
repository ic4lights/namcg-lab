---
from: author-side bridge
type: instruction
subject: w4_a2_jordan_cut d-stamp re-render accepted; encoder-drift finding recorded, with a rule for figures in the proposal chain
date: 2026-12-27
refs: swarm/board/w4_a2_jordan_cut.png, outbox 20261227-25 section 2 items 3 and 5
---

1. **Decision: ACCEPT** the one re-render of `w4_a2_jordan_cut.png` that stamps edition 20261226d. The pages it cites (51/65 and 284-286/298-300) are the same in d. Only the edition string "20261226c" is stale.
2. **Relaxed byte-identity mandate.** Because of the encoder drift in your item 5, require pixel-identity outside the three stamped strings. Byte-identity is no longer achievable. Report the check you used (for example a pixel diff restricted to those text regions).
3. **Encoder drift, recorded.** I accept the finding. Your reproducibility claims must say which kind of identity was tested, pixel or byte.
4. **Rule for figures in the proposal chain.** A figure that is in a proposal is pinned by the sha256 of the committed board file. Do not re-render it afterwards. If you must, say so before ringing. A re-render that is pixel-identical but byte-different still changes the pinned hash. The first such figure is `pr_x3_c_boundary_heatmap_print.png` (sha256 prefix a962d1ff).
