# Proposal 163-b-edge-log-order-coefficient, round 1

## Result

In the Gaussian edge model of the live paragraph "Order \(\LUV^2\): locality of the coupling on the
replica cover and the Gauss-law edge sector ..." (the item-148 setting, Poisson limit, one loop), the
logarithmic-order data of the edge integral are computed exactly (sympy-checked, scripts in this folder):

1. **Free edge exponent and entropy (derived, in-model).** With the charge fixed on all sheets and spread
   over the angle \(2\pi n\), the edge integral obeys \(Z_{\mathrm{edge}}(n)=n^{N_\Sigma/2}Z_{\mathrm{edge}}(1)\)
   exactly (verified by explicit integration at \(N_\Sigma=1,2,3\) with diagonal kernels, and by a derivative
   test pinning the exponent to exactly \(N_\Sigma/2\)); the replica entropy
   \(-\partial_n[\ln Z_{\mathrm{edge}}(n)-n\ln Z_{\mathrm{edge}}(1)]_{n=1}=\ln Z_{\mathrm{edge}}(1)-N_\Sigma/2\)
   reproduces the recorded edge entropy. Counterexample teeth: fixing the charge per sheet gives no shift,
   fixing the flux per sheet gives the opposite sign — so the recorded exponent \(+N_\Sigma/2\) selects the
   spread rule (established, within the Gaussian model).
2. **First-order rigidity (derived, in-model).** For the kernel \(K/n+\varepsilon K_1\) with \(K_1\) not
   itself spread with \(n\), the first-order term of \(\ln Z(n)-n\ln Z(1)\) vanishes identically in \(n\),
   \(K\), \(K_1\); the leading deformation term is
   \(\varepsilon^2(n^2-n)\operatorname{tr}((K^{-1}K_1)^2)/4\) and the entropy shift is
   \(-\varepsilon^2\operatorname{tr}((K^{-1}K_1)^2)/4\). A rescaling \(K\to e^tK\) shifts the entropy by
   exactly \(-(N_\Sigma/2)t\) — the recorded "multiple of \(N_\Sigma\)". A deformation that *is* spread with
   \(n\) contributes already at order \(\varepsilon\) (coefficient \(-(n^2-n)\operatorname{tr}(K^{-1}K_1)/2\)),
   so the rigidity is a property of the stated combination, not a vacuity.
3. **Contact identification (derived; identification conditional on the live text).** The logarithmic
   contact recorded there, \(-\tfrac1{12}(\tfrac1n-n)\operatorname{tr}E\cdot A_G(\Sigma)/4\pi\), reads in the
   entropy as \(-\operatorname{tr}E\,A_G(\Sigma)/24\pi\) per Laplace sector, and its coefficient equals the
   \(a=0\) specialization of the cone contact constant of the paragraph on the order \(\Lambda^2\),
   \(C(n,0)=B_2(0)/(2n)-n/12=(1/12)(1/n-n)\) (with \(C(1)=0\), \(C'(1)=-1/6\)): the edge logarithmic contact
   *is* the \(a=0\) case of the previously recorded cone contact.
4. **Connection-sector content and the missing datum (derived teeth; named obstruction).** The first-order
   \(\Sigma\)-supported Laplace-type insertions vanish about a constant \(\bar\Theta\) (consistent with the
   recorded statement that about constant \(\bar\Theta\), \(X\) is of second order in \(\varepsilon\)), and the
   second-order \(X\)-type contact carries the vector weight, independent of \(n_D\). Within this family no
   \(\Sigma\)-supported term carries an index weight: no fixed weight equals \(2\kappa_X\) for all \(n_D\)
   (checked at \(n_D=0,1,2\), values \(2,1,0\)), and no constants \(\alpha,\beta\) satisfy
   \(\alpha+2\beta=\kappa_X/3\) for all \(n_D\) (values \(1/3,1/6,0\) are mutually inconsistent). Hence the
   \(\kappa_X\)-weighted supply required by the logarithmic comparison cannot come from the Gaussian edge
   integral nor from these contacts; it belongs to the **completion selection** recorded in the paragraph
   "Content dependence of the logarithmic comparison off \((N_s,n_D)=(6,2)\)" — that selection is a recorded
   input and is **not computed here**. This is the precise missing datum for the edge/connection logarithmic
   coefficient beyond the Gaussian sector.

The payload records 1–4 as conditional statements with a scoped status sentence; it closes nothing and
changes no status, priority or completion label. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

- Problem B (`app:status` ledger; re-read this round): `OPEN`, `CRITICAL PATH`, completion classification
  PROGRAMME CONDITIONAL. Original target: the full logarithmic-order comparison (edge + bulk + completion)
  matrix-derived at the stated full-GR scope. Chapter 17 (full-GR criterion) keeps B in the required set
  {A, B, C, D1, E, F, G-derived, N}.
- Dispatched edge: chain-3 head `B.edge-log-order-coefficient` (rank 9, untried): the log-order coefficient
  of the edge/connection sector as a computation.
- Classification of this package: **PROGRAMME-CONDITIONAL contribution** — in-model derivations plus a named
  obstruction. DERIVED applies only to the stated Gaussian-sector statements, never to Problem B.
- Dependencies: the completion selection (content-dependence paragraph) remains the recorded input
  upstream of the full coefficient; this package does not make any critical-path dependency optional.

## Source reading

digest + targeted reads. Read in full: the Problem B ledger entry and the paragraphs "Order \(\LUV^2\):
locality of the coupling on the replica cover and the Gauss-law edge sector ..." (live L1173–1195, contact
L1178, constancy-of-\(\bar\Theta\) statement L1180, spread rule and exponent L1186, "multiplicity not index
weight" L1194), the paragraph on the order \(\Lambda^2\) (L910–916; contact constant
\(C(n,a)=B_2(a)/(2n)-n/12\), \(B_2=a^2-a+1/6\), value \((1/12)(1/n-n)\) at \(a=0\), L915), the
"Content dependence of the logarithmic comparison off \((N_s,n_D)=(6,2)\)" paragraph and the
completion/contact-holonomy sentences (L858–897, incl. "\(\alpha+2\beta=\kappa_X/3\)" and "No edge term
independent of \(n_D\) equals \(2\kappa_X\) for all \(n_D\)", L893), the "Contacts." paragraph (L858,
weighted-operator edge density), and the ch17 passages on B. Digest status: live appH verified unchanged at
sha1 `f41cc84b2bb41ebe5c2c2197f125f63cc0f31fb4`, 1,025,680 B (re-hashed before splicing, in `gen_r1.out`,
`verify_163_r1.py` and `pins163_r1.out`). No unreadable files. `scripts/label_index.py`: no label is
defined or referenced by the payload (guard V9), so no label use-sites bear on it. `scripts/citecheck.py`:
not run — zero new or changed BibTeX entries (`cite_keys=None`; payload has no `\cite`).

## Research and reasoning

Model (from the live paragraph, not assumed beyond it): \(N_\Sigma\) edge coordinates with quadratic edge
kernel; the replica-cover edge integral is the Gaussian \(Z(n)=\int d^m\varphi\,
\exp\!\bigl(-\tfrac12\varphi^\top (K/n)\,\varphi\bigr)\) — the kernel divided by \(n\) is exactly what the
recorded rule "charge fixed on all sheets, spread over the angle \(2\pi n\)" means; the holonomy variable
conjugate to the charge is rescaled by the sheet angle.

1. \(Z(n)=(2\pi n)^{m/2}\det K^{-1/2}\) gives \(Z(n)/Z(1)=n^{m/2}\) and
   \(-\partial_n[\ln Z(n)-n\ln Z(1)]_1=\ln Z(1)-m/2\). Script `edge_log_r1.py` S1 verifies \(m=1,2,3\) by
   integration, pins the exponent by \(d\log Z(1+t)/dt=(m/2)/(1+t)\), and the two teeth. The live L1186
   records the proportionality and the entropy; the exactness, the exponent test and the teeth are the new
   in-model content.
2. With \(K(n)=K/n+\varepsilon K_1\): \(\ln Z(n)-n\ln Z(1)\) expanded in \(\varepsilon\) has first-order
   coefficient \(-\tfrac{n}{2}\operatorname{tr}(K^{-1}K_1)+\tfrac{n}{2}\operatorname{tr}(K^{-1}K_1)=0\)
   (the undeformed \(n\)-dependence cancels against \(n\ln Z(1)\)); the \(\varepsilon^2\) coefficient is
   \(\tfrac{n^2}{4}\operatorname{tr}((K^{-1}K_1)^2)-\tfrac{n}{4}\operatorname{tr}((K^{-1}K_1)^2)\) — verified
   symbolically for a general symmetric \(K_1\) against \(K=\mathrm{diag}(k_1,k_2)\) (S2). Consequences:
   \(R(1)=0\), \(\partial_n R|_1=1-c_0+\varepsilon^2 Q/4\) with \(c_0=\ln Z(1)\) at \(\varepsilon=0\), entropy
   \(S=c_0-1-\varepsilon^2Q/4\), \(Q=\operatorname{tr}((K^{-1}K_1)^2)\). This is the rigidity recorded as
   sentence (ii) of the payload; the entropy-shift coefficient is new in-model data for the log-order
   bookkeeping: any \(\Sigma\)-supported Laplace-type deformation that is not spread shifts the edge entropy
   only at second order in its own amplitude, and the spread rule is what could shift it at first order.
3. Contact: \(-\partial_n\) at \(n=1\) of the recorded contact coefficient
   \(-\tfrac1{12}(\tfrac1n-n)\operatorname{tr}E\,A_G/4\pi\) is \(-\operatorname{tr}E\,A_G/24\pi\) (S3, with a
   sign-flip control). Identity with the \(\Lambda^2\)-paragraph constant: \(C(n,0)=(1/12)(1/n-n)\) is
   verified equal to the bracket (S3), so the two recorded contacts agree at \(a=0\). The identification that
   they are the *same* functional (edge-area coefficient vs cone constant) is the payload's attribution
   sentence, tiered conditional.
4. Connection sector: about constant \(\bar\Theta\) the live text records that \(X\) is \(O(\varepsilon^2)\)
   and that the antisymmetric part is a divergence; structurally (S3) the \(X\)-type first-order term
   carries the vector weight and vanishes there, and the second-order \(X\)-type contact is independent of
   \(n_D,N_s\), i.e. of index type. S4 turns this into teeth: \(2\kappa_X|_{n_D=0,1,2}=\{2,1,0\}\) (no fixed
   weight matches; the checked fixed candidates were the comparators' weights \(1,2,4\));
   \(\kappa_X/3|_{n_D}=\{1/3,1/6,0\}\) makes \(\alpha+2\beta=\kappa_X/3\) overdetermined (solver control
   proves the solver non-vacuous). Cross-check: at \(N_s=6\), \(2\kappa_X=N_{\mathrm{tot}}/4\) exactly — this
   is a comparator identity, not a contradiction of "the edge carries multiplicity not index weight" (which
   concerns \(n_D\)-independence of edge weights), and the payload does not claim otherwise.
5. What the dispatch's "Maxwell-axion connection-sector contribution" becomes: within the recorded
   Gaussian order, the \(\Sigma\)-supported connection insertions first enter the replica combination at
   second order through the \(X\)-type contact (vector weight), and the \(\kappa_X\) supply needed by
   L893's comparison is provably *not* of that form; the recorded resolution (contact/completion holonomy
   supplying \(\kappa_X\tau_\Omega\), L882–884) is a selection, not a computation. Naming this is the
   obstruction branch of the dispatch; 1–3 are the positive branch. No number was imported from the
   literature and no fit was forced.

Literature (context only; nothing cited in the payload; per dispatch these are *not* imported as results):
the free-baseline Maxwell/axion cone computation and its completion correction (CHMP, arXiv:1911.00529;
baseline arXiv:1512.06182) are the published analogue in which the free answer shifts only after a
completion choice, with \(\Delta c=-1\) split-dependent; conventions there are \(\kappa_X=1-n_D/2\)-type.
These identities are taken from the dispatch and were **not independently verified this session**; they are
not load-bearing for any claim above. Donnelly–Wall records: 1412.1895, 1506.05792 only; arXiv:1808.06601
and 1502.04294 are not Donnelly–Wall and are not cited; the DonnellyWall2016 cone-smoothing attribution
does not appear anywhere in this package.

## Claim classification

- Exact free exponent, entropy formula, spread-rule teeth (1): **established derivation** within the
  stated Gaussian edge model at one loop.
- First-order rigidity, \(\varepsilon^2\) coefficient, rescaling shift, spread-deformation tooth (2):
  **established derivation** within the same model (general symmetric \(K_1\), \(m=2\); structural for
  general \(m\) by the same determinant argument).
- Contact entropy reading and \(C(n,0)\) identity (3): **established derivation**; the "same functional"
  identification of the two recorded contacts: **conditional** on the live texts (L1178, L915) describing
  one object.
- First-order vanishing about constant \(\bar\Theta\), second-order \(X\)-type vector weight (4):
  **conditional** restatement of recorded endomorphism data, plus **established** weight-consistency checks.
- No \(\Sigma\)-supported term carries the index weight; \(\alpha,\beta\) overdetermination (4):
  **established derivation** against the recorded comparators (this is a within-class statement: it does
  not exclude a term outside the Laplace-type \(\Sigma\)-supported family).
- Completion selection supplying \(\kappa_X\tau_\Omega\): **unresolved input** (recorded); the full
  edge+bulk+completion log coefficient: **unresolved step**.
- \(N_s=6:\,2\kappa_X=N_{\mathrm{tot}}/4\): **established identity** (comparator cross-check only).
- Literature background above: **not independently verified** this session, not used.

## Proposed changes

File: `chapters/appH-microscopic-proofs.tex` — one INSERT, no replacement.

- Anchor (unique in live file, count 1, verified): first characters of
  `\paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}`
  — byte offset 266925, line 1200, preceded by CRLFCRLF. Quote of boundary text: the paragraph
  *before* the insertion point ends `Problem~B remains open and PROGRAMME CONDITIONAL.` (the status
  sentence of the item-148 paragraph); the paragraph *after* begins `The nearest published analogues
  compute entanglement ...`.
  Both boundary paragraphs are kept verbatim; nothing else in the file is touched (byte identity outside
  the insertion, V6).
- Why this spot: the payload extends the item-148 edge paragraph it cites and precedes the published
  comparators paragraph, per the convention of placing conditional paragraphs next to the relevant
  problem/sector text. (Nearest-published-statement paragraph does not depend on "the preceding paragraph"
  language — its first sentence is self-contained, checked.)
- Payload (inserted verbatim; LF source `payload_src_r1.tex`, CRLF block sha1
  `f2426806423fd78ebe5d752bc5746d8ed02dc61b`, 3222 B; payload with trailing blank line 3226 B, sha1
  `f2dcaa93d1383927d38e95aa40b9d4237135a835`):

```latex
\paragraph{Order \(\LUV^2\): the edge integral and the logarithmic-order connection-sector coefficient (conditional; not closure).}
Keep the setting of the paragraph on locality of the coupling on the replica cover and the Gauss-law edge sector: \(N_\Sigma\) edge coordinates with edge kernel \(K\), the edge integral \(Z_{\mathrm{edge}}(n)\) of the replica cover, and the logarithmic contact recorded there, with index weight \(\kappa_X=1-\tfrac12n_D\).
With the charge fixed on all sheets and spread over the angle \(2\pi n\), the ratio \(Z_{\mathrm{edge}}(n)/Z_{\mathrm{edge}}(1)\) equals \(n^{N_\Sigma/2}\) (checked for diagonal kernels at \(N_\Sigma=1,\dots,3\) by explicit integration), and \(-\partial_n\) of \(\ln Z_{\mathrm{edge}}(n)-n\ln Z_{\mathrm{edge}}(1)\) at \(n=1\) equals \(\ln Z_{\mathrm{edge}}(1)-N_\Sigma/2\), the recorded edge entropy; fixing the charge per sheet instead gives no shift and fixing the flux per sheet gives the opposite sign, so the recorded exponent selects this spread rule.
A Laplace-type deformation \(\varepsilon K_1\) of the kernel, not itself spread with \(n\), enters that combination only at order \(\varepsilon^2\), as \(\varepsilon^2(n^2-n)/4\) times \(\operatorname{tr}(K^{-1}K_1)^2\): the exponent \(N_\Sigma/2\) is rigid at first order, the induced entropy shift is \(-\varepsilon^2\operatorname{tr}(K^{-1}K_1)^2/4\), and a rescaling \(K\to e^tK\) shifts the entropy by \(-(N_\Sigma/2)t\), the recorded multiple of \(N_\Sigma\); a deformation that is itself spread with \(n\) does contribute at order \(\varepsilon\), so the rigidity is a property of the combination stated.
The logarithmic contact of the cited paragraph, the coefficient \(-\frac1{12}(\frac1n-n)\operatorname{tr}E\) of \(A_G(\Sigma)/4\pi\), reads in the entropy as \(-\operatorname{tr}E\,A_G(\Sigma)/24\pi\) per Laplace sector, and coincides with the \(a=0\) specialization of the cone contact constant of the paragraph on the order \(\Lambda^2\), \(C(n,0)=(1/12)(1/n-n)\), which vanishes at \(n=1\).
For the connection sector, the first-order \(\Sigma\)-supported Laplace-type insertions vanish about a constant \(\bar\Theta\), consistently with the recorded endomorphism data, and the second-order \(X\)-type contact carries the vector weight and is independent of \(n_D\).
No \(\Sigma\)-supported term of this family therefore carries an index weight: no fixed weight equals \(2\kappa_X\) for all \(n_D\) (checked at \(n_D=0,1,2\)), and no constants \(\alpha,\beta\) satisfy \(\alpha+2\beta=\kappa_X/3\) for all \(n_D\); the \(\kappa_X\)-weighted supply required above belongs to the completion selection recorded in the paragraph on content dependence of the logarithmic comparison, not to the Gaussian edge integral nor to these contacts, and the completion is not computed here.
These statements are for the Gaussian edge model of the cited paragraph in the Poisson limit at one loop and for Laplace-type \(\Sigma\)-supported insertions at the stated orders; they do not derive the completion of the replica, do not treat axion-type couplings, Moyal corrections or second order in \(\varepsilon\) beyond the stated \(X\)-type contact, change no status label, and close nothing in Problem~B.
```

- Keeps: every existing equation and status sentence, both boundary paragraphs, the 148 comparators and
  the \(-4\kappa_X/-2\kappa_X\) "not of its form" statement at L1194 (the payload is consistent with it and
  strengthens it for the \(\Sigma\)-supported family with the checked teeth). No \ref/\eqref/\cite/\label is
  added; no status word, closure or solved claim (guards + controls). Cross-references use verbatim unique
  title fragments ("locality of the coupling on the replica cover" x1; "Gauss-law edge sector" x1) or the
  established short form "the paragraph on the order \(\Lambda^2\)" (8 existing uses; 9 after splice) and
  the shortened title form for the content-dependence paragraph, matching house style.
- Stale passages elsewhere: none identified; nothing in the live text contradicts the payload (checked
  against L1178/1180/1186/1194, L915, L893, L882–884).
- Right margin: every inline body is 53 B or fewer (kit long-inline guard, all controls fired); cert adds
  0 Overfull \hbox above 2 pt (max 0.000 pt), 489 pages.
- Landing contract for the integrator: PRE sha1 `f41cc84b2bb41ebe5c2c2197f125f63cc0f31fb4` / 1,025,680 B;
  splice `insert-r1.tex` bytes (or regenerate with `make_payload_r1.py`) immediately before the anchor at
  offset 266925 (re-anchor by the unique sentence if the tree moved); expected POST sha1
  `610b8f2531e33742ccd661f98bb4c741e0fc44a5` / 1,028,906 B (+3226 B); expected closer
  `close nothing in Problem~B.` count 0 -> 1.

## Verification scripts

All under this folder; run from repo root with `-I` (reproduction pack):

1. `python -I proposals/163-b-edge-log-order-coefficient/edge_log_r1.py` — invariants: final lines
   `S0..S4 done: PASS=54 FAIL=0 FIRED=7 DEAD=0` and `EDGELOG1 PASS`. Covers S0 (recorded definitions), S1
   (free exponent/entropy + teeth), S2 (rigidity, shift, rescaling, tooth), S3 (contact reading, \(C(n,0)\),
   connection weights), S4 (content teeth). Saved output: `edge_log_r1.out`.
2. `python -I proposals/163-b-edge-log-order-coefficient/edge_log2_r1.py` — invariants:
   `S5..S6 done: PASS=21 FAIL=0 FIRED=4 DEAD=0`, `EDGELOG2 PASS`. S5: exact conjugation identity for
   \(D_w=-w^{-1}\mathrm{div}(w\nabla)\) (used only for the gatekeeper flag below; not in the payload);
   S6: recorded twist/Bernoulli/contact-constant identities. Saved output: `edge_log2_r1.out`.
3. `python -I proposals/163-b-edge-log-order-coefficient/make_payload_r1.py` — prints
   `payload guards: CLEAN`, the 20 kit `CTRL-FIRED` lines (bom, bare-lf, bare-cr, control-byte, double-blank,
   trailing-ws, label:no-such-label-kit, display-balance, inline-balance, brace-balance, long-inline,
   non-ascii, closure-claim, process-language, new-label, escape-tail, inline-split,
   double-backslash-cmd, orphan-name, token-count:\LUV), `MCTRL-FIRED` for status-word, closure-claim,
   solved-claim and token-count:Gauss-law edge sector, `JCTRL-FIRED j1-payload-byte`,
   `BCTRL-FIRED blank-line-join`, `ECTRL-FIRED escape-delta-rho`, `ECTRL-FIRED bare-lf`,
   `KCTRL-FIRED closer-count (0->1)`, then
   `PRE   sha1 f41cc84b2bb41ebe5c2c2197f125f63cc0f31fb4  1025680 B`,
   `BLOCK A  insert off 266925 line 1200  payload 3226 B sha f2dcaa93  post off 266925`,
   `INS   net +3226 B  (block 3222 B sha f2426806)`,
   `POST  sha1 610b8f2531e33742ccd661f98bb4c741e0fc44a5  1028906 B`,
   `IDEMPOTENT PASS`, `GEN PASS (kit controls fired; MCTRL 4, JCTRL 1, ECTRL 2, KCTRL 1, BCTRL 1)`.
   Saved: `gen_r1.out`. (Note: `check_payload` also re-runs its own controls and each must fire; the
   `long-inline` guard and all guards are green on the payload.)
4. `python -I proposals/163-b-edge-log-order-coefficient/verify_163_r1.py` — independent re-splice from the
   LF source; pins PRE/POST/block/payload/insert sha1s; anchor offset+line; byte identity outside the
   insertion; closer 0->1; hygiene with 10 fired controls (dropped-byte identity failure, splice-position,
   missing trailing blank line, anchor duplication, closer duplication, status-word, closure/solved claim,
   long-inline, token duplication). Invariants: `verify: PASS=36 FAIL=0 FIRED=10 DEAD=0`, `VERIFY PASS`.
   Saved: `verify_r1.out`.
5. `python -I scripts/payload_kit.py cert "%TEMP%/cert163-scratch" chapters/appH-microscopic-proofs.tex=proposals/163-b-edge-log-order-coefficient/appH-spliced-r1.tex`
   (scratch tree outside the repo, deleted after) — invariants from the saved `cert_r1.out`:
   `610b8f2531e33742ccd661f98bb4c741e0fc44a5 chapters/appH-microscopic-proofs.tex (1028906 B)`,
   `undefined citations: 0, undefined references: 0, multiply defined: 0`, `Overfull hbox: total 0,
   > 2.0pt 0, max 0.000pt`, `Output written: 489 pages`, `scratch trees removed: True`, `CERT PASS`.
6. `python -I proposals/163-b-edge-log-order-coefficient/pins163_r1.py` — sha1/size of every artifact plus
   the live PRE pin line (`FILES 14`). Saved: `pins163_r1.out`.
7. Helper (audit, not required): `probe_inline.py` lists payload inline bodies over 30 B.

Parameter coverage / counterexample discipline: S1 checks \(m=1,2,3\) and four numeric \(n\) per \(m\) plus
the exponent derivative test; S2 keeps \(K_1\) general symmetric (off-diagonal \(b\ne0\) covered) and tests
\(n\) symbolically (no single-point checks) with the spread-deformation tooth; S4 tests all three \(n_D\)
values used in the payload sentence and proves the solver and the \(\varepsilon\)-rigidity non-vacuous; the
generator and verifier carry injected positive controls for every hygiene assertion (all printed FIRED /
CTRL-FIRED lines above).

## Decisions Taken

- Dispatch asked "contribution ... evaluated exactly, or the precise obstruction". Delivered both: the
  positive Gaussian-sector derivations (exact exponent, rigidity theorem, contact identification) and the
  obstruction with the missing datum named (completion selection). Rejected: shipping only the obstruction
  (loses the positive derivation-grade data the directive ranks first).
- Landing spot after the item-148 edge paragraph, before the comparators paragraph (routine, label-free).
- Cross-reference wording uses verbatim unique title fragments because the file contains **two** headings
  opening "Order \(\LUV^2\):"; the short form "the paragraph on the order \(\LUV^2\)" would be ambiguous,
  so it is not used (the \(\Lambda^2\) short form is used only where it is the established unambiguous one).
- The exact conjugation identity of \(D_w\) (script S5) is kept **out** of the payload: its derived
  \(\sigma\)-term signs disagree with the printed density of the "Contacts." paragraph (see gatekeeper
  section); until that printed line's operator/convention is clarified, the payload stays silent on it.
  Rejected: asserting a correction — evidence is one derived identity against an ambiguously-styled printed
  expression; rejected: dropping the flag entirely — rule honesty requires it reach the gatekeeper.
- Ratio form "the ratio \(Z_{\mathrm{edge}}(n)/Z_{\mathrm{edge}}(1)\) equals \(n^{N_\Sigma/2}\)" chosen over
  the 55–56 B single inline to satisfy the 53 B right-margin guard; meaning identical.
- Fresh closer sentence `close nothing in Problem~B.` (count 0 -> 1) chosen for mechanical one-shot
  counting; the 148 paragraph's variant `close nothing for Problem~B.` stays untouched.
- Zero new citations (dispatch preference; nothing needed).

## Milestone assessment

Routine. No MILESTONE.md trigger: no critical-path step is closed (Problem B remains OPEN / PROGRAMME
CONDITIONAL; the completion selection remains the unresolved upstream datum), no milestone digest is
implied, no new object is added to the core.

## Status-label recommendation

Derived from the live ledger/agenda this round: current critical-path set at the full-GR scope is
A, B, C, D1, E, F, G-derived, N. Problem B stays `OPEN`, `CRITICAL PATH`, PROGRAMME CONDITIONAL; edge
`B.edge-log-order-coefficient` stays attacked-but-open with new bounded sub-results recorded by the
inserted paragraph. **Affected labels: none. No status, priority or completion-classification change is
proposed.**

## Author decision needed

None.

## Remaining open step

To close the edge/connection logarithmic coefficient beyond the Gaussian sector: derive the completion
selection — compute the \(\Sigma\)-supported completion/contact-holonomy contribution of the actual matrix
content and show it supplies exactly the \(\kappa_X\)-weighted quantity required by the comparison
(the recorded \(\kappa_X\tau_\Omega\) supply), together with the axion-type couplings excluded from this
package. Then the full coefficient follows by adding this package's Gaussian data to that supply. What
transfers to the upstream content-dependence/completion problem: the rigidity theorem (a non-spread
\(\Sigma\)-supported Laplace deformation cannot shift the edge entropy at first order) and the
index-weight obstruction together force the required supply to be \(n_D\)-weighted data outside the
Gaussian \(\Sigma\)-supported Laplace-type family (global/topological rather than local-Gaussian), which
is the form of the recorded \(\tau_\Omega\) mechanism; and the spread rule of the charge sector is now
pinned by the two teeth.

## Special instructions for the gatekeeper

- Re-run scripts 1–4 and the cert (section "Verification scripts"); the cert uses
  `appH-spliced-r1.tex` (sha1 `610b8f25...`, 1,028,906 B) — expect `CERT PASS`, 0 Overfull > 2 pt, 0
  undefined, 489 pages, and that the scratch tree is outside the repo and removed.
- Re-derive centrally: (a) \(Z(n)/Z(1)=n^{m/2}\) and the entropy formula from the Gaussian integral;
  (b) the \(\varepsilon\)-expansion of \(\ln Z(n)-n\ln Z(1)\) for \(K/n+\varepsilon K_1\) (first order zero
  identically, \(\varepsilon^2\) coefficient \((n^2-n)Q/4\)); (c) \(-\partial_n\) of the contact at \(n=1\)
  \(=-\operatorname{tr}E\,A_G/24\pi\); (d) \(C(n,0)=(1/12)(1/n-n)\). Check every payload sentence is
  bounded by the final status sentence, and that nothing in the payload asserts closure of Problem B or a
  change to the 148 comparators or the L1194 "not of its form" statement (the payload is consistent with
  them).
- The "coincides with" sentence identifies two recorded contacts at \(a=0\); it must not be read as
  deriving the completion or the cone geometry — the cone constant is auxiliary-bookkeeping, spacetime
  stays emergent.
- FLAG for your judgment (no manuscript edit requested in this package): the printed weighted-operator
  density of the "Contacts." paragraph, \(-(4\pi)^{-1}(R_\Sigma/6-\tfrac12\Delta\ln w-\tfrac14|\nabla\ln
  w|^2)\), vs the exact conjugation of \(D_w=-w^{-1}\mathrm{div}(w\nabla)\) (script S5):
  \(e^{\sigma/2}D_we^{-\sigma/2}=-\Delta+\Delta\sigma/2+|\nabla\sigma|^2/4\) gives the bracket
  \(R_\Sigma/6+\tfrac12\Delta\sigma+\tfrac14|\nabla\sigma|^2\); the two differ by twice the \(\sigma\)
  part under either Laplacian-sign convention, and agree (both \(-R/24\pi\)) only at \(w=1\). Possible
  explanations include a different operator (e.g. \(-\mathrm{div}(w\nabla)\) without the \(w^{-1}\), or a
  conjugation by \(w^{\pm1/4}\)) or a convention; S5 proves the identity as stated for \(D_w\), not that
  the printed line is wrong. Please rule whether the live line warrants a separate query package; do not
  treat this package as editing it.
- Scope limits for your verdict: the payload's claims are conditional Gaussian-model statements; accept the
  package only with the status sentence intact. Do not credit it with the completion selection, with any
  \(2\kappa_X\) supply, or with any literature number (the CHMP/DW context paragraphs of this proposal
  are background and uncited; verify no citation leaked into the payload — guard V9).
- If any anchor moved in the working tree at integration time, re-anchor to the unique sentence
  `\paragraph{Nearest published statements` and recompute POST (byte identity of the outside region is the
  invariant; do not file-checkout the shared file).
