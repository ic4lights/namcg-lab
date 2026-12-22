# Proposal 257-b-pa-locality, round 2

## r1 -> r2 diff summary (review-r1 findings)

| Finding | Severity | Change in the payload (payload_src_r1.tex -> payload_src_r2.tex, by `make_src_r2.py`, each replacement asserted exactly once) |
|---|---|---|
| F1 | major | Snippet (a) applied verbatim. The sentence starting "At \(j=0\) the only datum ..." now says the doubled metric is the double of the half-space. It is continuous across Pi in coordinates normal to Pi, and its chart components with one index normal to Pi change sign. The frozen model is the n-sheeted cover of the double of a half-space with constant G(y), which is R^4 with that metric (piecewise-linear isometry, `verify_double_r2.py`). Snippet (b) applied verbatim: "gives the doubled data a kink on \(\Pi\), or a jump of a coefficient of dimension at least one, and the normal of \(\Pi\) is then a preferred direction;". |
| F2 | major | Snippet (c) applied verbatim after "Equations~(48)--(49) of~\cite{Solodukhin2011}". H_loc is now tied to the existing locality assumption for jumping coefficients: appH L3933, paragraph "The reduced density matrix along directions that break the reflection of the slice", which lies below the insertion point, so "below" is correct. That assumption now covers the closed surface. |
| F3 | minor | "gives the value \(-0.0108\) at \(n=2\)" became "gives about \(-0.01\) at \(n=2\), near the value \(-0.0108\) of the corresponding Bessel problem". FEM h-extrapolation gives -0.00786 / -0.00978, and the Bessel value is -0.01080. The quoted-decimals guard is now {-0.01, -0.0108}, and the quote-check has 3 new evidence rows. |
| F4 | minor | Snippet (d) applied verbatim as the first sentence of the closing paragraph. The phrase "with the local expansion assumed above in its place" is removed. |
| F5 | minor | "If the limits depend on the configuration" became "If the limits depend on the configuration and enter pointwise". |
| F6 | minor (style) | No action, as the review directs. |
| S1, S3 | scan | No payload change. S3 is addressed by snippet (c), because the new paragraph now names the L3933 assumption that L3759 is read with. S1 is recorded as a follow-up below. |
| S2 | scan | **Not folded in.** F2 is fully met by snippet (c): the new paragraph now points to the existing assumption and does not restate it. Re-anchoring L3739 ("is then a sum ... \cite{Solodukhin2011}") would change the evidential tier of an integrated passage, a second hunk with its own anchor. It is recorded as follow-up FU-1 (see Remaining open step). |

Nothing else changed: the anchor, the labels, the citation, the closer and the scope sentences are all as in r1. The mathematics of r1 is unchanged. The only changes are the five wording corrections, and none adds an assumption.

