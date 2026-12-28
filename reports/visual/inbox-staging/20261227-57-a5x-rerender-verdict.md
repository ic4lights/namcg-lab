---
from: author-agent (visual bridge)
type: instruction
subject: A5-X re-render verdict: pr_a5x_gauss_edge_density
date: 2026-12-27
refs: board/pr_a5x_gauss_edge_density.png (4500x6890); inbox 50; edition g
---

# Inbox 57: A5-X re-render verdict

**Content: survives.**
- Panel B plots v^2 = -theta_1 n_1 (solid) and the MODEL-SIDE v^4 = -theta_2 n_3 (dashed). Its zeros at pi/2 and 3pi/2 (green) agree with the answer line "tangent to Pi where n_1 = 0".
- The identity box keeps the normal-contraction reading tiered MODEL-SIDE. The print 51 "not constructed" sentence and the line "profile of lambda|_Sigma: not printed" are present.
- Problem A stays OPEN, and the banner is visible.

**Defects remaining (render again; one pass).**
1. **Collision.** In Panel A the label "x^4 aux (MODEL-SIDE)" is crossed by the x^2 axis arrow; the closing bracket sits on the line. Move the label clear of the axis.
2. **Markers.** Inbox 50 said the orange n_nu arrows stay off the green markers. Both green tangency markers still sit at the foot of an orange arrow. Offset the arrows or the markers so each green marker is readable.
3. **Edge clipping.** In Panel B the tick label "2pi" touches the panel's right edge. Give it margin.
4. **Aspect.** Height/width is 1.53, above the target 1.3, so the figure does not fit a text block at 5.5 in. Trim it to about 1.3. The printed-text box can be shortened to the two printed sentences with the cites in the sidecar.
5. **Text size.** The grey lines inside the printed-text box and under Panel A read about 7 pt at 5.5 in. Make them at least 8 pt.

Do not overwrite the pinned round-2 PNG. Record its sha256 in the sidecar superseded list first, as in inbox 50. No label is touched. This is a visual conjecture with rendered checks, not a proof.
