# Proposal 168-a-rank4-window-norm-comparison, round 1

Chain 4, Problem A (`sec:status-A`). Feeds the Problem A Missing step:
error-controlled product-level input toward the matching requirement of
`ass:dictionary`. Round K=1, resuming the interrupted session of 2026-12-04;
this round completes the payload, the verification and the package.

## Result

Exact closed-form Hilbert--Schmidt norms of all five recorded defect symbols of
the rank-\(4\) stationary background over the **coordinate window**
\(\{|u|\le s\}\times\{|w|\le t\}\) (the chart-coordinate region, not the
linearized model window), exact in \(\ell\), \(s/r_*\) and the window sizes:

1. **The five coordinate-window norms** (payload display; script `LAMBDA-*`
   outputs, `verify168_window_r1_fixed.log` lines 30-38):
   - pair \((0,0)\) (frozen-model defect): \(\ell^2t^2\Lambda_s/16\);
   - \(W(a_0)\): \(r_*^2s^2t^4/(16\ell^2(r_*^2-s^2)^2)\);
   - \(W(r_{02})\): \(\bigl[r_*^2t^2(2\ell^2+t^2)/(32\ell^2)\bigr]\Lambda_s
     + s^2t^2(s^2t^2-2r_*^2t^2-\ell^2s^2-4\ell^2r_*^2)/(64\ell^2r_*^2)\);
   - \(W(r_{00})\): \(\bigl[(2\ell^4t^2+2\ell^2t^4+t^6)/(32\ell^2)\bigr]\Lambda_s
     + s^2t^4\bigl[-12\ell^2r_*^2(r_*^2-s^2)^2+t^2(-6r_*^6+29r_*^4s^2-16r_*^2s^4+2s^6)\bigr]/(192\ell^2(r_*^2-s^2)^4)\);
   - the drift of \(\Theta\), the pair \((0,2)\):
     \((t^2r_*^2/16)(\Lambda_s-\lambda-\lambda^2/4)\), where
     \(\Lambda_s=\log\frac{r_*^2}{r_*^2-s^2}\), \(\lambda=s^2/r_*^2\).
2. **Exact ratios to the recorded model-window values** (all recorded values
   re-derived and matched exactly by the script, `MODEL-*-recorded`):
   \((0,0)\): \(\Lambda_s/\lambda\); drift: \(1+4(\Lambda_s-\lambda-\lambda^2/2)/\lambda^2\);
   \(W(a_0)\): \((1-\lambda)^{-2}\); \(W(r_{00})\):
   \(1+(\tfrac12-2t^2/\ell^2)\lambda+O(\lambda^2)\); \(W(r_{02})\):
   \(1+\frac{4\ell^2}{3(\ell^2+2t^2)}\lambda+O(\lambda^2)\). Each ratio tends
   to \(1\) as \(\lambda\to0\), recovering the recorded values at leading
   order in \(s/r_*\).
3. **The drift excess (new, corrected).** The coordinate-window drift norm
   exceeds the recorded model-window value \(s^4t^2/(64r_*^2)\) by exactly
   \(r_*^2t^2(\Lambda_s-\lambda-\lambda^2/2)/16\), strictly positive for
   \(0<s<r_*\) (analytic proof: the bracket vanishes at \(\lambda=0\) with
   derivative \(\lambda^2/(1-\lambda)>0\)). The draft's claim that the pair
   \((0,2)\) "keeps the value … identical on the two windows" was **false** and
   is replaced (see Decisions Taken, D1-D2).
4. **Both recorded exact orthogonal splits break on the coordinate window**:
   the \(r_{02}\) split residual equals
   \(r_*^2t^4(s^2(2r_*^2-3s^2)-2(r_*^2-s^2)^2\Lambda_s)/(8\ell^2(r_*^2-s^2)^2)\),
   strictly negative (proof: bracket vanishes at \(\lambda=0\), derivative
   \(\lambda^2/(1-\lambda)^3>0\)); the \(r_{00}\) split difference equals
   \(-s^4t^4(2\ell^2(r_*^2-s^2)^2+s^2t^2(2r_*^2+s^2))/(16\ell^2(r_*^2-s^2)^4)<0\)
   manifestly.
5. **The suprema entering the recorded bound shift**: over the coordinate
   window \(\sup|a_0|=r_*t/(r_*-s)\), \(\sup|x^{(2)}_0|=st/(r_*-s)\), each
   larger than the recorded \(t\), \(st/r_*\) by the factor \(r_*/(r_*-s)\),
   diverging as \(s\to r_*\) where the window reaches \(r=0\).
6. **Failure modes of the model-window side estimates** (the regime content):
   the \(W(r_{00})\) ratio is not sign-definite --- at the tested point
   \((r_*,s,t,\ell)=(5,\sqrt5/2,1/10,1/20)\) (with \(r_*\gg\ell\), \(t\ne s\))
   it equals \(0.848<1\), while on tested points of the recorded regime
   \(s^2\gg\ell r_*\), \(t=s\) it exceeds \(1\) (up to \(3.7\) at
   \(s^2/(\ell r_*)=25\), `probe_regime_ratios.log`); its series has effective
   parameter \(\lambda t^2/\ell^2=(st/(\ell r_*))^2\), which is
   \((s^2/(\ell r_*))^2\gg1\) in that regime. The \(W(r_{02})\) leading
   coefficient \(4\ell^2/(3(\ell^2+2t^2))\le4/3\) is bounded, so through the
   computed order its correction is \(\lambda\)-controlled.

**What this is not.** It performs no identification with \(H_D\) or
\(U_{\mathrm{ent}}\), selects nothing (post-composition blindness respected:
no claim about \(\kappa\) anywhere), and closes nothing in Problem~A. It is a
bounded, conditional-scope product-level error-control package: exact
coordinate-window values and exact ratios on the recorded background, chart and
frame, sharpening the leading-order-in-\(s/r_*\) statement recorded in the
item-166 paragraph. The Problem A Missing step (error-controlled identification
of the algebraic inclusion with \(H_D\) or \(U_{\mathrm{ent}}\) for the general
non-quadratic matrix model) remains open.

**Central catch of this round (documented in Decisions Taken D1).** The draft
verification script hardcoded the drift as \(-\mathrm{i}\ell u_2/2\); the
recorded drift formula \((i/2)(\Theta_{02}(x)-\Theta_{02}(x_*))\circ T\) with
\(\Theta_{02}=\{x_0,x_2\}=-\ell^2\zeta_1\) gives \(-\mathrm{i}\ell u_1/2\).
Confirmed three independent ways (item-167's gatekeeper-verified verifier, an
independent sympy probe, and the draft's own \(a_0\) pins which fix \(\zeta_*\)
along \(\zeta_1\)). Fixed before submission, with a positive control
(`CTRL-drift-u2-variant-fails-pin`) that detects the original bug. Only the
\((0,2)\)/\(r_{02}\) symbols were affected; the model-window values (disk
symmetry) and the other three families are unchanged.

## Target and status

- **Problem**: A, `sec:status-A` (appH L12-21). Ledger label (appH L16-17,
  re-read live): `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived
  label. Completion: PROGRAMME CONDITIONAL.` Chapter 17 (L377-392, re-read
  live): `\emph{OPEN; CRITICAL PATH for the matrix-derived label.}`;
  `ass:dictionary` = eq:dict-again plus higher-derivative corrections; "A
  derivation must specify the Hilbert space, Weyl map, continuum limit, and
  error at each order in \(\Theta\)."
- **Edge**: `A.map.rank4-window-norm-comparison` (frontier, registered at
  post-91 from review-166-r2 avenue 2, "exact coordinate-window vs
  model-window comparison"). Frontier post-92 record: "first-ranked
  dispatchable queue post92 opens with A.map.rank4-window-norm-comparison";
  item 167 integrated as ordinal 92; **full scan due ordinal 93**
  (`next_full_scan_ordinals [93]`), so the gatekeeper dispatch integrating this
  package as ordinal 93 must run the mandatory protocol-3(a) full chapters/
  scan.
- **Original target** (ledger/edge): compare the recorded model-window HS norms
  of the defect symbols against their exact values on the coordinate window,
  supplying the error-controlled product-level comparison the Missing step's
  identification consumes.
- **Dependencies**: the recorded background/chart/frame and the recorded
  model-window values of the item-166/167 paragraphs (appH L644-745); the
  trace formula and weight (appH L176-181, L204-207); `ass:dictionary`
  (defined ch03-matrix-action.tex:346; used appH L710/728/744/754).
- **Classification**: PROGRAMME-CONDITIONAL. DERIVED for the recorded
  hypotheses and the recorded stationary background; nothing derived for
  `ass:dictionary` matching or the Missing step.

## Source reading

**Digest + targeted reads.** `scratch/digest.md` read first: CURRENT, head
eb81deb, chapters-hash cbe42e16b09ed754, 30 files, `dirty-chapters: no`,
"Duplicate labels: none". Read IN FULL this round:

- appH-microscopic-proofs.tex: L12-21 (Problem A ledger label); L146-220
  (rank-4 stationary background, Weyl pairs, trace form); L196-212 (the
  recorded weight \(\frac{1}{(2\pi)^2}\frac{\pi^2s^2t^2}{\ell^2r_*^2}\),
  "To leading order in \(s/r_*\)", coordinate-ball regime \(t=s\Rightarrow
  s^2\gg\ell r_*\), \(r_*\gg\ell\)); L638-762 (the incompatibility-locus
  paragraph, the item-167 paragraph L644-712, the item-166 paragraph L714-745,
  the Missing step L747-754, Problem B start L756).
- ch17-agenda.tex: L377-392 (Problem A); L671-676 (gating: a B/F derivation
  invoking `ass:dictionary` is DERIVED only after A).
- `reports/graph/frontier.yaml` post-92 record and `reports/ledger.md` tail
  (items 166/167 as ordinals 91/92; appH PRE/POST pins; "bare Missing-step
  header occurs 9x, never anchored on"; full scan due ordinal 93).
- `reports/sme-scout-20261204-1932.md` (latest scout; weighed below).
- `proposals/167-a-rank4-products-remainder-bound/` as the package-format
  reference: `proposal-r2.md`, `make_payload_r2.py`, and
  `verify167_remainder.py` (the gatekeeper-verified source of the drift
  formula and the \(r_{02}\) orthogonal split, L242-283).
- Labels: `python scripts/label_index.py ass:dictionary` run this round ---
  defined ch03-matrix-action.tex:346; used at appH L19/136/162/174/208/264/267/
  323/638/642/710/728/744/754 and elsewhere; the payload's single `\ref`
  matches the surrounding paragraphs' usage. No duplicate labels (digest).

No file was unreadable. No full scan claimed (this is a researcher package;
the ordinal-93 full scan is the gatekeeper's).

## Research and reasoning

### Geometry and weight (established identities)

The coordinate window is \(\{|u|\le s\}\times\{|w|\le t\}\) with
\(u=\ell v_\zeta\), \(w=(\Delta x_0,\Delta x_1)\), the chart symbols of appH
L146-162 (\(x_0=-\ell\zeta\cdot p\), \(x_1=\ell(\zeta_1p_2-\zeta_2p_1)\),
\(x_2=-\ell\zeta_1\), \(x_3=-\ell\zeta_2\)). With \(\alpha=r_*+u_1\),
\(\beta=u_2\), \(D=\alpha^2+\beta^2\), the chart map is \(w=\widetilde A(u)v\)
with \(\widetilde A\widetilde A^{\mathsf T}=D\,\mathbb I\) exactly (script
`REGION-disk-MMt=D-I`), so the window is the union over \(|u|\le s\) of the
disks \(|v|\le t/\sqrt{D(u)}\), \(D\ge(r_*-s)^2\) (`REGION-boundary-minD`,
`REGION-Dmin-over-disk(121 pts)`). The recorded trace identity
\(\rho\,\mathrm d^4x=\mathrm d^2\zeta\,\mathrm d^2p\) (appH L176-181) pulls
back to \((2\pi)^{-2}\ell^{-2}D^{-1}\mathrm d^2u\,\mathrm d^2w\); the total
window weight is \(\pi^2t^2\Lambda_s/((2\pi)^2\ell^2)\) (from
`AREA-B0`: \(\int_{|u|\le s}\mathrm d^2u/D=\pi\Lambda_s\), and the \(w\)-disk
gives \(\pi t^2\)), against the recorded model value
\(\pi^2s^2t^2/((2\pi)^2\ell^2r_*^2)\) (appH L204-207), which is the leading
order in \(s/r_*\) of the exact weight (\(\Lambda_s=\lambda+O(\lambda^2)\)).

### The area engine and the closed forms (established identities)

The \(u\)-integrals \(\int_{|u|\le s}P/D^k\,\mathrm d^2u\) are done by
Green/residues on \(|z-r|=s\) with \(\bar z=r+s^2/(z-r)\); the key values
(`AREA-B0/C2/u2sq/u1sq`, all PASS):
\(B_0=\pi\Lambda_s\), \(\int u_2^2/D=\pi s^4/(4r^2)\),
\(\int u_1^2/D=\pi(r^2\Lambda_s-s^2-s^4/(4r^2))\). Each displayed norm is
decomposed exactly as \(A\Lambda_s+B\) (`LAMBDA-*` lines) and cross-checked
against a direct numerical region integration at four parameter points
(`NUMCHK-*`, `MODEL-*-vs-num`, relative deviations \(\le10^{-13}\)). The
recorded model-window values are re-derived independently and match appH
exactly (`MODEL-*-recorded`: D00 \(\ell^2s^2t^2/(16r^2)\), D02
\(s^4t^2/(64r^2)\), R00 and R02 as at appH L673-682, LIN \(s^2t^4/(16\ell^2r^2)\);
`RELdefect-D00/LIN=\ell^4/t^2` matches appH L703).

### The drift and its correction (established identity; the round's fix)

The recorded drift is \((i/2)(\Theta_{02}(x)-\Theta_{02}(x_*))\circ T\)
(appH L684-685). With \(\Theta_{02}=\{x_0,x_2\}\): the Poisson bracket
\(\{x_0,x_2\}=-\ell^2\zeta_1\) (script `ID-pois02`, independent probe
`probe_drift_pin.py`: `pois(X0,X2) = -ell**2*z1`), so the drift is
\(-\mathrm{i}\ell^2v_1/2=-\mathrm{i}\ell u_1/2\) in \((u,v_p)\) coordinates
(`DRIFT-recorded-formula`, `ID-drift-norm`). Item-167's verifier proves the
same object equals \((i/2)\{q_0,a_2\}=-\mathrm{i}\ell^2v_1/2\) exactly
(`verify167_remainder.py` L268-276, gatekeeper-verified at ordinal 92). The
draft's \(-\mathrm{i}\ell u_2/2\) is detected by
`CTRL-drift-u2-variant-fails-pin`. The \(r_{02}\) split residual is
drift-independent (the drift part cancels between \(\|W(r_{02})\|^2\) and
\(\|W(\text{drift})\|^2\)), confirmed by the drift-free numeric probe
`probe_cross02_pair.py` (worst relative deviation \(3.7\times10^{-13}\), PASS).

### Ratios, regime and failure modes (established + conditional)

Ratio series to \(\lambda^3\) (`RATIOPOLY-*`, verified against the exact
rational ratios at 1000 sample points, tolerance \(1000\lambda^4\)):
D00 \((1,\tfrac12,\tfrac13,\tfrac14)\); D02 \((1,\tfrac43,1,\tfrac45)\);
LIN \((1,2,3,4)\); R00 \((1,\tfrac12-2t^2/\ell^2,\ldots)\) with the
\(\lambda^3\) coefficient reaching \(t^{10}/\ell^{10}\); R02
\((1,\frac{4\ell^2}{3(\ell^2+2t^2)},\ldots)\) with bounded coefficients
(\(\le\frac43,1,\frac45\)). Sign structure: \(\Lambda_s/\lambda\),
\((1-\lambda)^{-2}\) and the drift ratio exceed \(1\) for \(0<s<r_*\) (the last
by the positive-excess proof); the \(r_{02}\) ratio exceeds \(1\) on the tested
grid (`RATIO-ge1-sweep`, 12 points); \(W(r_{00})\) is the exceptional family
(`WIT-R00-ratio-lt1`, ratio \(0.8480355635087841\)). Regime behaviour of the
\(W(r_{00})\) ratio on \(t=s\) points is recorded in `probe_regime_ratios.log`
(1.22 at \(s^2/(\ell r_*)=8\) up to 3.66 at 25). These regime numbers are
sourced by the saved probe; the witness number is sourced by the canonical
verifier.

### Literature weighing (scout report 2026-12-04-1932)

The latest scout's top routes for this edge are transfer templates: Route 1
(freeze-unfreeze comparison, arXiv:2512.12646, 1806.06401, 2605.19079),
Route 4 (Hörmander 1979, DOI 10.1002/cpa.3160320304), Route 5 (arXiv:1008.2935,
0901.1275). The scout's own honest negative: "Nothing published performs the
NAMCG-specific chart-vs-frozen comparison; these are the transfer engines, the
lemma stays in-core." I verified none of these citations independently this
round (marked **not independently verified**); they are leads only. The
result here is in-core: it uses only the recorded background, chart, frame,
trace form and model-window values. **Honest negative**: the literature offers
no input that performs or shortcuts the Missing-step identification; this
package sharpens the product-level error control the identification consumes,
nothing more.

### Comparison with the original target

The edge asked for the exact coordinate-window vs model-window comparison.
Delivered: exact norms of all five recorded symbols, exact ratios, the regime
condition, the split-breaking and suprema results, and the failure modes of
the model-window side estimates. Not delivered (and not claimed): any
identification, any \(\kappa\) selection, any closure.

## Claim classification

- **Established identities/derivations** (symbolic + numeric verification,
  78/78): the five coordinate-window closed forms; the exact ratios; the drift
  excess and its positivity; the drift formula \(-\mathrm{i}\ell u_1/2\); both
  split-breaking residuals with their negativity proofs; the suprema; the
  weight \(\pi^2t^2\Lambda_s/((2\pi)^2\ell^2)\); the recorded model-window
  values (re-derived, matched to appH).
- **Conditional**: the whole package is conditional on the recorded
  background, chart, frame, the recorded model-window values and the recorded
  weight (the "recorded hypotheses"); DERIVED for these hypotheses only.
- **Input (phenomenological/recorded)**: the recorded model-window norms and
  the recorded relative defect \(\ell^4/t^2\) (appH L673-705, L732-737), taken
  as recorded and re-verified, not re-derived from first principles here.
- **Conjecture/mechanism**: none claimed.
- **Unresolved**: the Problem A Missing step --- the error-controlled
  identification of the algebraic inclusion generated by \(K_0\) (or
  \([\hat X,\Phi]\)) with \(H_D\) or \(U_{\mathrm{ent}}\) for the general
  non-quadratic matrix model (appH L747-754). Unchanged by this package.

## Proposed changes

One new paragraph, inserted immediately before the Problem A Missing-step
paragraph. No existing text is modified, removed or replaced.

- **File**: `chapters/appH-microscopic-proofs.tex`.
- **Anchor** (unique, verified this round: occurs exactly once; blank-line
  preceded; PRE byte 89514, line 747):
  ```
  \paragraph{Missing step.}\r\nAn error-controlled identification of the algebraic inclusion generated\r\n
  ```
  (The bare header `\paragraph{Missing step.}` occurs 9 times in appH and is
  never anchored on; the two-line anchor above is the unique one.)
- **Insertion point**: after the item-166 paragraph ("Products of the frozen
  local model at the stationary point.", POST L714-745) and before
  `\paragraph{Missing step.}` (POST L747). The payload's first sentence
  references "the two preceding paragraphs" = the item-167 paragraph
  (POST L644-712) and the item-166 paragraph (POST L714-745); the frame
  \(p_*=0,\ \zeta_*=(r_*/\ell,0),\ x_*=(0,0,-r_*,0)\), the defect symbols
  \(r_{00},r_{02},a_0,x^{(2)}_0\) and the drift, the model window
  \(|v_\zeta|\le s/\ell,\ |v_p|\le t/r_*\), the recorded values, the recorded
  weight and the recorded regime \(s^2\gg\ell r_*\) with \(t=s\) all appear in
  those two paragraphs (verified against the current bytes).
- **Payload**: `proposals/168-a-rank4-window-norm-comparison/payload-r1.tex`
  (CRLF, 6,087 B, sha1 `05c93cc48d772291d7151402375ac8b1df9dd4b2`), source
  `payload_src_r1.tex` (LF, 5,988 B). Full text in the fenced block below
  (byte-identical to `payload-r1.tex` modulo the final CRLF CRLF joiner).
- **Byte accounting** (generator log `make_payload_r1.log`):
  PRE `75492d2df57f50283819a254824396b7111a352e` / 1,043,174 B (= live
  re-hash; equals the post-92 frontier pin); INS 6,087 B; POST
  `bc895ed27657b2de3e37734d3ac1f829adec654f` / 1,049,261 B = PRE+INS exactly;
  payload occupies POST lines 747-843, anchor moves to line 844.
- **What is kept**: the item-167 and item-166 paragraphs, the Missing-step
  paragraph and everything else in appH are untouched; the payload closes with
  the single scoped status sentence (below), matching the items-166/167
  convention.
- **Stale passages elsewhere**: none. The payload does not contradict any
  existing passage; it upgrades the leading-order-in-\(s/r_*\) coordinate-window
  statement of appH L736-737 to exact closed forms, which is what L736-737
  anticipates. No other file needs an update (no bib entry; no label added).

```latex
\paragraph{Exact coordinate-window values of the recorded defect norms.} Fix
the background, the chart and the frame \(p_*=0\), \(\zeta_*=(r_*/\ell,0)\),
\(x_*=(0,0,-r_*,0)\) of the two preceding paragraphs, put \(u=\ell\,v_\zeta\) with
\(|u|\le s\), \(v=v_p\), \(w=(\Delta x_0,\Delta x_1)\) with \(|w|\le t\), set
\(\alpha=r_*+u_1\), \(\beta=u_2\), \(D(u)=\alpha^2+\beta^2\), \(\lambda=s^2/r_*^2\),
and
\[
\Lambda_s=\log\frac{r_*^2}{r_*^2-s^2}\qquad(0<s<r_*).
\]
The chart map is \(w=\widetilde A(u)\,v\) with
\(\widetilde A\widetilde A^{\mathsf T}=D(u)\,\mathbb I\) exactly, so the coordinate
window is the union over \(|u|\le s\) of the disks \(|v|\le t/\sqrt{D(u)}\), with
\(D(u)\ge(r_*-s)^2\); the pullback of the trace weight
\((2\pi)^{-2}\rho\,\mathrm dx\) is
\((2\pi)^{-2}\ell^{-2}D(u)^{-1}\,\mathrm d^2u\,\mathrm d^2w\), and the total weight
of the window is \(\pi^2t^2\Lambda_s/((2\pi)^2\ell^2)\), the recorded model value
\(\pi^2s^2t^2/((2\pi)^2\ell^2r_*^2)\) being the leading order in \(s/r_*\) of this
weight. Integrating the defect symbols of the two preceding paragraphs over this
window gives, in closed form and exactly in \(\ell\), \(s/r_*\) and the window
sizes,
\[
\begin{aligned}
\bigl\|Q(x_0)\,Q(x_0)-Q\bigl(x_0\star_{\Theta(x_*)}x_0\bigr)\bigr\|_{\mathrm{HS}}^2
&=\frac{\ell^2t^2}{16}\,\Lambda_s,\\
\bigl\|W(a_0)\bigr\|_{\mathrm{HS}}^2&=\frac{r_*^2s^2t^4}{16\,\ell^2\,(r_*^2-s^2)^2},\\
\bigl\|W(r_{02})\bigr\|_{\mathrm{HS}}^2&=\frac{r_*^2t^2\bigl(2\ell^2+t^2\bigr)}{32\,\ell^2}\,\Lambda_s\\
&\quad+\frac{s^2t^2\bigl(s^2t^2-2r_*^2t^2-\ell^2s^2-4\ell^2r_*^2\bigr)}{64\,\ell^2r_*^2},\\
\bigl\|W(r_{00})\bigr\|_{\mathrm{HS}}^2&=\frac{2\ell^4t^2+2\ell^2t^4+t^6}{32\,\ell^2}\,\Lambda_s\\
&\quad+\frac{s^2t^4}{192\,\ell^2(r_*^2-s^2)^4}\Bigl[-12\ell^2r_*^2(r_*^2-s^2)^2\\
&\qquad+\,t^2\bigl(-6r_*^6+29r_*^4s^2-16r_*^2s^4+2s^6\bigr)\Bigr],
\end{aligned}
\]
while the pair \((0,2)\), the drift of \(\Theta\), does not keep its recorded value
on the coordinate window: its coordinate-window norm is
\((t^2r_*^2/16)\bigl(\Lambda_s-\lambda-\lambda^2/4\bigr)\), exceeding the recorded
model-window value \(s^4t^2/(64\,r_*^2)\) by exactly
\[
\frac{r_*^2t^2}{16}\Bigl(\Lambda_s-\lambda-\frac{\lambda^2}{2}\Bigr),
\]
strictly positive for \(0<s<r_*\) since \(\Lambda_s-\lambda-\lambda^2/2\) vanishes
at \(\lambda=0\) and has derivative \(\lambda^2/(1-\lambda)>0\) there, and its
ratio to the model value is exactly
\(1+4\bigl(\Lambda_s-\lambda-\lambda^2/2\bigr)/\lambda^2\), which exceeds \(1\)
there. The symbols \(r_{00}\), \(r_{02}\) and \(W(\cdot)\) are those of the
paragraph on the products remainder; the model-window values recorded there are
the leading order in \(s/r_*\) of these forms, each ratio tending to \(1\) as
\(\lambda\to0\); the model value of \(W(a_0)\) is the one implied by the recorded
relative defect \(\ell^4/t^2\). The ratios of coordinate-window to model-window
values are exactly \(\Lambda_s/\lambda\) for the pair \((0,0)\),
\(1+4\bigl(\Lambda_s-\lambda-\lambda^2/2\bigr)/\lambda^2\) for the drift and
\((1-\lambda)^{-2}\) for \(W(a_0)\), and respectively for \(W(r_{00})\) and
\(W(r_{02})\)
\[
1+\Bigl(\frac{1}{2}-\frac{2t^{2}}{\ell^{2}}\Bigr)\lambda+O(\lambda^{2}),
\qquad
1+\frac{4\ell^{2}}{3(\ell^{2}+2t^{2})}\,\lambda+O(\lambda^{2}).
\]
Here \(\Lambda_s/\lambda\), \((1-\lambda)^{-2}\) and the drift ratio exceed \(1\)
for \(0<s<r_*\), and the \(W(r_{02})\) ratio exceeds \(1\) on the tested parameter
grid. The effective small parameter of the \(W(r_{00})\) expansion is
\(\lambda t^{2}/\ell^{2}=(st/(\ell r_*))^2\), not \(\lambda\): its coefficients
grow in \(t^{2}/\ell^{2}\), already at first order and through \(t^{10}/\ell^{10}\)
at third order, and in the recorded regime \(s^2\gg\ell r_*\) with \(t=s\) this
parameter equals \((s^2/(\ell r_*))^2\gg1\), so the series is not an expansion
there and the model-window value of \(W(r_{00})\) is not a uniform envelope for
the coordinate-window value --- on the tested regime points it exceeds \(1\), by up
to a factor \(3.7\) at \(s^2/(\ell r_*)=25\), while at the tested point
\((r_*,s,t,\ell)=(5,\sqrt5/2,1/10,1/20)\), with \(r_*\gg\ell\) and \(t\ne s\), it
equals \(0.848<1\). The \(W(r_{02})\) expansion behaves differently: its leading
coefficient \(4\ell^2/(3(\ell^2+2t^2))\) is bounded by \(4/3\), so through the
computed order its correction is controlled by \(\lambda\) alone. The recorded
exact orthogonal splits do not survive the window change: over the coordinate
window the difference of \(\bigl\|W(r_{02})\bigr\|_{\mathrm{HS}}^2\) from the sum
of the squares of the three recorded summands equals
\[
\frac{r_*^2t^4\bigl(s^2(2r_*^2-3s^2)-2(r_*^2-s^2)^2\Lambda_s\bigr)}{8\,\ell^2(r_*^2-s^2)^2},
\]
strictly negative for \(0<s<r_*\), since the difference
\(\Lambda_s-\lambda(2-3\lambda)/(2(1-\lambda)^2)\) vanishes at \(\lambda=0\) and
has derivative \(\lambda^2/(1-\lambda)^3>0\) there, while the difference of the
two sides of the recorded split of \(r_{00}\) is
\[
-\frac{s^4t^4\bigl(2\ell^2(r_*^2-s^2)^2+s^2t^2(2r_*^2+s^2)\bigr)}{16\,\ell^2(r_*^2-s^2)^4}<0.
\]
The suprema entering the recorded bound shift with the window: over the coordinate
window \(\sup|a_0|=r_*t/(r_*-s)\) and \(\sup|x^{(2)}_0|=st/(r_*-s)\), the latter
attained at \(u=-s\,v/|v|\) with \(|v|=t/(r_*-s)\), each larger than the recorded
\(t\) and \(st/r_*\) by the factor \(r_*/(r_*-s)\), which diverges as \(s\to r_*\)
where the window reaches \(r=0\) and \(\Lambda_s\) records the marginal divergence
of the trace weight. These are exact closed window evaluations of the recorded
defect symbols on the recorded stationary background, where the preceding
paragraph recorded only leading order in \(s/r_*\) for the coordinate window:
product-level error control toward the matching requirement of
Assumption~\ref{ass:dictionary}, not an identification of the algebraically
generated set with \(H_D\) or \(U_{\mathrm{ent}}\), without any selection of the
ordering family, and it closes nothing in Problem~A.
```

## Verification scripts

All under `proposals/168-a-rank4-window-norm-comparison/`. Every run below is
under the hard cap (`scripts/run_capped.py`); capped runs are honest recorded
results. Reproduction pack (exact commands, expected invariant outputs):

1. **Canonical verifier** (78 checks):
   `python scripts/run_capped.py --timeout 300 -- python proposals/168-a-rank4-window-norm-comparison/verify168_window.py`
   → expect `SUMMARY: 78 PASS / 78`, rc=0 (log `verify168_window_r1_fixed.log`,
   wall 48.1s). Invariant lines to check: `LAMBDA-R02: A = (2*ell**2*r**2*t**2 +
   r**2*t**4)/(32*ell**2)   B = s**2*t**2*(-4*ell**2*r**2 - ell**2*s**2 -
   2*r**2*t**2 + s**2*t**2)/(64*ell**2*r**2)`; `D02-excess-closed-form` LaTeX
   `\frac{r^{2} t^{2} (\log(...) - s^{2}/r^{2} - s^{4}/(2 r^{4}))}{16}`;
   `RATIOPOLY-D02 = (1, 4/3, 1, 4/5)`; `RATIOPOLY-R02 = (1,
   4*ell**2/(3*(ell**2 + 2*t**2)), ...)`; `WIT-R00-ratio-lt1(...)
   ratio=0.8480355635087841`; `DRIFT-recorded-formula` PASS;
   `CTRL-drift-u2-variant-fails-pin` PASS.
2. **Drift pin (independent)**:
   `python scripts/run_capped.py --timeout 120 -- python proposals/168-a-rank4-window-norm-comparison/probe_drift_pin.py`
   → expect `drift in (u,v_p) = -I*ell*u1/2`, `u1 vs u2 variant differ: True`
   (log `probe_drift_pin_r1.log`).
3. **Split-residual probe (drift-free)**:
   `python scripts/run_capped.py --timeout 300 -- python proposals/168-a-rank4-window-norm-comparison/probe_cross02_pair.py`
   → expect `PROBE RESULT: PASS`, worst rel \(<10^{-12}\) (log
   `probe_cross02_pair_r1.log`; worst 3.7e-13).
4. **Regime probe**:
   `python scripts/run_capped.py --timeout 300 -- python proposals/168-a-rank4-window-norm-comparison/probe_regime_ratios.py`
   → expect `PROBE RESULT: PASS`, validating the closed forms against the
   verifier at (10,3,5,1) and the witness (log `probe_regime_ratios.log`).
5. **Payload generator**:
   `python -I proposals/168-a-rank4-window-norm-comparison/make_payload_r1.py`
   → expect `payload guards: CLEAN`, all 22 kit `CTRL-*` FIRED, proposal
   controls CTRL-S1..S5 FIRE, pins P1-P5 ok, `PRE sha1
   75492d2df57f50283819a254824396b7111a352e  1043174 B`, `INS sha1
   05c93cc48d772291d7151402375ac8b1df9dd4b2  6087 B`, `POST sha1
   bc895ed27657b2de3e37734d3ac1f829adec654f  1049261 B` (log
   `make_payload_r1.log`).
6. **Hygiene scan**:
   `cd proposals/168-a-rank4-window-norm-comparison && python <repo>/scripts/run_capped.py --timeout 120 -- python -I probe_src_hygiene.py`
   → expect no unbalanced-inline lines, max inline body 57 B (\(<90\)), disp 6/6,
   brace 79/79, ASCII, refs `[ass:dictionary]`, payload ends with the closer
   (log `probe_src_hygiene_r1.log`).
7. **Out-of-repo compile certificate**:
   `python scripts/run_capped.py --timeout 590 -- python -I scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/168-a-rank4-window-norm-comparison/appH-spliced-r1.tex --probe "coordinate-window values of the recorded defect norms"`
   → expect `CERT PASS`, `Overfull hbox: total 0, > 2.0pt 0`, 0 undefined/
   multiply-defined, probe 1, `git diff --check rc=0`, trailing-space control
   FIRED (log `cert168_r1.log`; 495 pages; scratch deleted afterwards).

Draft-supersession record: the draft verifier is preserved byte-frozen as
`verify168_window_draft_u2drift.py` (sha1 `3809ff9c12d1b0e15c0fb550ae79103e0494ffd0`,
20,747 B) with its log copy `verify168_window_draft_u2drift.log`
(sha1 `0a76517b35ea0f086611fa80cf210616c7745f27`); its re-run under cap on
2026-12-05 gave `SUMMARY: 71 PASS / 71`, rc=0 (log
`verify168_window_r1-resume.log`, sha1 `be008b34afb269f6a3b86dc686e43586ca44592e`).
The draft payload source `payload_src_r1.tex` (4,808 B, containing the false
window-independence claim) was superseded in place by the corrected source; it
was never hash-pinned, and its full content is recorded in the round-1 session
transcript; every correction is itemized by the generator pins P1-P5.

## Decisions Taken

- **D1 (the round's central decision; favors the correct derivation).** The
  draft script's hardcoded drift \(-\mathrm{i}\ell u_2/2\) was replaced by the
  recorded-formula value \(-\mathrm{i}\ell u_1/2\). Reason: the recorded drift
  \((i/2)(\Theta_{02}(x)-\Theta_{02}(x_*))\circ T\) with
  \(\Theta_{02}=\{x_0,x_2\}=-\ell^2\zeta_1\) is the integrated ordinal-92
  content, and item-167's gatekeeper-verified verifier proves the same object
  equals \((i/2)\{q_0,a_2\}=-\mathrm{i}\ell^2v_1/2\). Alternatives rejected:
  keeping \(u_2\) (contradicts the recorded formula and the draft's own \(a_0\)
  pins, which force \(\zeta_*\) along \(\zeta_1\), hence \(u_1\)); dropping the
  drift term (loses the \((0,2)\) pair entirely). A positive control
  (`CTRL-drift-u2-variant-fails-pin`) now detects the original bug.
- **D2.** The draft's false claim "the pair \((0,2)\) keeps the value
  \(s^4t^2/(64r_*^2)\) … identical on the two windows" was replaced by the exact
  excess \(r_*^2t^2(\Lambda_s-\lambda-\lambda^2/2)/16>0\) and the exact ratio
  \(1+4(\Lambda_s-\lambda-\lambda^2/2)/\lambda^2\). Reason: the corrected result
  is what the derivation gives; the false claim would have been a content error
  of the kind review-166-r2 finding 2 targets. Rejected: keeping the claim with
  a caveat (it is simply false under the correct drift).
- **D3.** The \(W(r_{02})\) ratio leading coefficient is reported as
  \(\frac{4\ell^2}{3(\ell^2+2t^2)}\lambda\), not the draft's
  \(\frac{t^2}{2(\ell^2+2t^2)}\lambda^2\). Reason: the corrected drift changes
  the \(\lambda\)-order coefficient (the draft's second-order form came from the
  buggy drift). The draft form is pinned absent by generator pin P4.
- **D4.** The witness \((5,\sqrt5/2,1/10,1/20)\) is attached to its actual
  regime (\(r_*\gg\ell\), \(t\ne s\); \(s^2/(\ell r_*)=5\), not \(\gg\)), not
  to the recorded regime \(s^2\gg\ell r_*\), \(t=s\). Reason: accuracy; the
  draft conflated the two. The regime behaviour of the \(W(r_{00})\) ratio is
  instead sourced by the saved probe `probe_regime_ratios.py`.
- **D5.** "Exactly the limits … as \(\lambda\to0\)" was reworded to "the leading
  order in \(s/r_*\) … each ratio tending to \(1\)" per review-166-r2 finding 2
  (state exactness where exact, leading order where leading order). Reason: the
  coordinate forms equal the recorded values only at leading order.
- **D6.** The weight sentence gained the qualifier that the recorded model value
  is the leading order in \(s/r_*\) of the exact coordinate-window weight
  (\(\Lambda_s=\lambda+O(\lambda^2)\)). Reason: appH L203-207 records the model
  weight "to leading order in \(s/r_*\)"; the payload must not overstate it.
- **D7.** The ratio series were extended to \(\lambda^3\) (`RATIOPOLY-*`) to
  support the effective-parameter statements (the \(W(r_{00})\) coefficients
  reach \(t^{10}/\ell^{10}\); the \(W(r_{02})\) coefficients are bounded through
  the computed order). Reason: the effective-parameter claim needs the higher
  orders; verified against the exact rational ratios at 1000 points.
- **D8.** The regime numbers (1.22, 3.66, \(s^2/(\ell r_*)=8,25\)) are sourced
  by the saved probe `probe_regime_ratios.py` + log rather than left as unsourced
  numbers (rule 7). Rejected: quoting them without a script.

No RESEARCHER-DECISION flags were open in this folder. No author decision was
needed; all choices above change no status/priority/completion label, no
Chapter 17 scope, no critical-path set and no core assumption.

## Milestone assessment

**Routine.** No MILESTONE.md trigger applies: this is a bounded, conditional-
scope product-level input on the recorded background (the items-166/167
precedent), DERIVED for the recorded hypotheses, PROGRAMME-CONDITIONAL for
`ass:dictionary` matching; it identifies nothing with \(H_D\) or \(U_{\mathrm{ent}}\)
and closes nothing in Problem A. The gatekeeper decides.

## Status-label recommendation

**None.** Problem A stays `OPEN` / `CRITICAL PATH for the matrix-derived label`
/ `PROGRAMME CONDITIONAL` (appH L16-17; ch17 L378). The critical-path list
re-derived from the current sources (Chapter 17 criterion + problem-ledger
appendix) is unchanged by this package: A, B, C, D1, E, F, G-derived, N at the
full-GR / matrix-derived scope. No label edit is proposed or made.

## Author decision needed

**None.**

## Remaining open step

The Problem A Missing step itself (appH L747-754): an error-controlled
identification of the algebraic inclusion generated by \(K_0\) (or of
\([\hat X,\Phi]\)) with the modular Hamiltonian \(H_D\) of a causal diamond, or
with the mutual-information functional \(U_{\mathrm{ent}}[I(A:B)]\), that holds
for the general (non-quadratic) matrix model before the composite metric is
defined. This package sharpens the product-level error control that such an
identification consumes (exact coordinate-window values, exact ratios, regime
conditions, failure modes of the model-window estimates) but performs no
identification. Until that identification is a lemma, Chapter 8 computes a heat
kernel in a theory whose relation to Chapter 3 is still `ass:dictionary`.

### Open avenues (ranked, derivation-first)

Per the author directive of 2026-11-20 (derivation-first ranking), avenues
whose exploration could yield positive derivation-grade data for the Missing
step come first; the current frontier records (post-92) supply the queue:

1. `A.map.rank4-statelevel-egorov-bridge` (chain-4 head, rank 1,
   attempted-open): the standing live route to the error-controlled half of the
   Missing step, with the post75/76/89 record that the residual lies beyond the
   Weyl-symbol class and no in-edge route is named yet. This package's exact
   coordinate-window norms and ratios feed its error-control side directly.
2. `A.map.rank4-tau-cov-relaxations` (5) and
   `A.map.rank4-matrix-integral-selection` (5): held queue edges; either could
   supply a chart/map-selection datum the identification consumes.
3. `A.map.rank4-ukappa-products-ypair` (5): products-level extension;
   post-composition blindness binding (no \(\kappa\) selection).
4. `A.map.rank4-frozen-rep-beyond-coordinates` (6): wider-symbol extension of
   the accepted bounded representation fact; rule-1 deprioritized --- it would
   extend the same bounded conditional scope rather than attack the Missing
   step, so it is recorded at the bottom and not proposed as the next package
   while anything positive-aimed is open.

What transfers from this package to avenue 1: the exact coordinate-window
values and exact ratios replace the leading-order-in-\(s/r_*\)
coordinate-window estimates in any error-control argument, and the failure
modes (the \(W(r_{00})\) ratio not sign-definite; both recorded orthogonal
splits breaking on the coordinate window) record what a model-window-based
identification may not assume.

## Special instructions for the gatekeeper

- **Full scan**: this package is proposed for integration as **ordinal 93**;
  `next_full_scan_ordinals [93]` --- the dispatch integrating it must run the
  mandatory protocol-3(a) full chapters/ scan (30 manifest files), not digest +
  targeted reads.
- **Re-check the drift pin first**: `DRIFT-recorded-formula`,
  `ID-pois02`, `CTRL-drift-u2-variant-fails-pin` and `probe_drift_pin.py`. The
  corrected drift is \(-\mathrm{i}\ell u_1/2\); any re-derivation that
  reproduces \(-\mathrm{i}\ell u_2/2\) has the bug this round fixed.
- **Re-check the corrected claims**: `LAMBDA-R02` (A/B forms),
  `D02-excess-closed-form` + `D02-excess-positive-proof`, `RATIO-D02-exact`,
  `RATIOPOLY-D02`, `RATIOPOLY-R02` (leading coefficient
  \(\frac{4\ell^2}{3(\ell^2+2t^2)}\)), `WIT-R00-ratio-lt1` (0.848), and the
  regime numbers in `probe_regime_ratios.log`.
- **Scope limits that must not be asserted**: no selection claim about
  \(\kappa\) anywhere (post-composition blindness); no identification with
  \(H_D\) or \(U_{\mathrm{ent}}\); no closure of Problem A; the package is
  PROGRAMME CONDITIONAL and conditional on the recorded background/chart/frame
  and the recorded model-window values. The payload's closing sentence states
  this; do not let any integration text strengthen it.
- **Wording discipline** (review-166-r2 finding 2): exactness is claimed only
  where exact (the closed forms, the exact ratios, the excess); leading order
  only where leading order (the recorded model values, the weight, the series).
- **Anchor**: the two-line anchor above is unique (the bare Missing-step header
  occurs 9 times); re-verify uniqueness against the live tree at integration
  time (another chain may have moved it).
- **Not independently verified**: the scout's cited arXiv/DOI records
  (2512.12646, 1806.06401, 2605.19079, 10.1002/cpa.3160320304, 1008.2935,
  0901.1275) are leads only; no citation in the payload (the payload has no
  `\cite`).
- **Reproduction pack**: commands 1-7 above with their expected invariant
  outputs; the generator log, hygiene log and cert log are in the folder.