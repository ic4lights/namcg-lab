ACCEPT | none | none
VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
All r1 findings are resolved. Only the F1-F4 edits differ between the r1 and r2 payloads. The blocking trailing space is gone and the actual `git diff --check` form returns rc 0. The reworded F2 and F3 sentences match the recorded outputs, which I reproduced. Pins and my independent compile cert agree. The mathematics is unchanged from r1.

## Findings
1. F1 (r1 blocking): resolved. Payload line 2 ends `the transverse part is\r\n`. Regex `[ \t]\r?\n` scan of POST: 0 lines (PRE 0); no tab, no space-before-tab. `git diff --no-index --check` PRE->POST-r2 rc 1 with no whitespace lines (files-differ bit only); r1 control rc 3 at L568. Actual build_check form: PRE in the index of a throwaway scratchpad repo with core.autocrlf=input, overwritten by POST-r2: `git diff --check` rc 0, 23 insertions; r1 control fires `appH.tex:568: trailing whitespace.` Generator guard `trailing-ws` (rb'[ \t]\r?\n') correct; self-test runs before the payload, fires on x<sp>CRLF and x<tab>LF, silent on xCRLF; listed among 17 fired controls. Imported guards(): ['trailing-ws'] on insert-r1.tex, [] on insert-r2.tex.
2. F2: resolved, exact review sentence; C1 all sectors <2e-3; C1b largest deviations at n=1.5 (1.7e-3, 1.7e-3, 1.4e-3), others <=8.8e-4; C5 x10 window 4.1e-5, 2.6e-5, 1.0e-5, all <2e-4.
3. F3: resolved, exact review sentence, kept clause stays. l=+-1 shifts <1e-3 (max 2.2e-4). C4b retest is NOT moving the goalposts: it raises chain resolution (covered by "3x10^4 and 6x10^4 sites"); K-scan shows the x3 value for n=0.8, l=+1 converging downward (-5.8e-4, -1.1e-4, -1.8e-5). Selective form was a weakness (marginal K=30000 decrease at n=0.8, l=-1: 3.0e-5 -> 2.8e-5), so I ran a uniform test `verify_137.py --K 60000 --nlist 0.8,0.9`: every sampled (n,l) decreases x1->x3 on a single K (0.8,+1 7.3e-5->1.8e-5; 0.8,-1 3.0e-5->2.3e-6; 0.9,+-1; 1.5,+-1); ALL PASS rc 0. Residual: x10 window at n=0.8 unresolved at K<=6e4 (disclosed; still <2e-4). Optional nit: "decreases at longer proper times" tested at one step (x3); "is smaller at three times these proper times" would match exactly; sentence chains ", and ..., and \(n=1\) ...". Neither required.
4. F4 taken: "this gluing is not a choice in this replica."
5. F5 resolved in proposal-r2.md (Route (a) note L142-149, Decisions Taken L323, open relaxation 2); r1 phrases appear only in proposal-r1.md; Z1/Z2 explicitly not evidence against route (a).
6. Byte diff r1->r2 (own difflib, autojunk off): 8 opcodes identical to the proposal's table (F1 delete ' '; F4 insert ' in this replica'; F2 two inserts; F3 replace, delete, replace, insert). Nothing else. 23 CRLF / 23 LF, no BOM, ASCII, ends CRLF CRLF.
7. Verify: own default run of verify_137.py (r2, sha1 7abf185f...) matches verify_137.out line for line after EOL normalisation, ALL PASS rc 0. verify_137_r2a.out records the superseded single C4b FAIL, sha1 588a053b... as stated. Nit: with --nlist excluding 1.5, the C1b label prints "is at n = 1.5 (n=0.80 ...)" and passes vacuously (label only).

## Accepted text
- File: `chapters/appH-microscopic-proofs.tex`
- PRE: 2ec9de7d8bfc50958bd0c263f109155c411f77a8, 917,766 B (live tree re-hashed, equals PRE).
- Anchor: `\paragraph{Nearest published statements and the reduced-action charge mechanism`, exactly once (PRE L567), preceded by `...PROGRAMME CONDITIONAL.\r\n\r\n`.
- Operation: `pre.replace(anchor, payload + anchor, 1)` (recomputed; equals slice pre[:i]+ins+pre[i:]). Joins `...CONDITIONAL.\r\n\r\n\paragraph{Dirac fie` and `...CONDITIONAL.\r\n\r\n\paragraph{Nearest`. POST prefix/suffix equal PRE.
- Payload: `proposals/137-b-ncone-dirac/insert-r2.tex`, sha1 0ca45da098c21916d5351db2984769af26c28410, 4,869 B.
- POST: 2fcc0e50d4847178702b05d6a21c4bfc21089a9b, 922,635 B, byte-equal to appH-spliced-137-r2.tex.
- bib: unchanged 144d0d9b36aa1737a0dd84af5510c4c3ce602294.
- Own compile cert (scratchpad, POST-r2 bytes): pdflatex/bibtex/pdflatex/pdflatex rc 0; 458 pp; 0 undefined, 0 multiply defined, 0 bibtex warnings; only Overfull = 1.215pt baseline at L3565-3566 outside the payload. Probes once each: title; "this gluing is not a choice in this replica"; "are a fit-window systematic that falls below"; "constants change by less than"; "and the change decreases at longer proper times, and"; "gives the Laguerre values"; "the tip supplies"; "now with no gluing prescription"; "which carries no information on"; anchor title. "They change by less than" 0; "Problem B remains open and PROGRAMME CONDITIONAL" 4. The F2 probe as a single string fails under -layout (displaced fraction "4 4" lands inside); full sentence confirmed present in the PDF text.

After integration run `python scripts/build_check.py` and refresh the digest.

## Classification of claims
Problem B ledger (appH L159-161) verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." ch17 "\emph{CRITICAL PATH; OPEN.}" consistent. No label change proposed.
- Established identity (exact for every lambda_m): D^2 = diag([X^dag,[X,.]],[X,[X^dag,.]]); spin term kappa=-+1/2, zero at l=0; no spin term from (x3,x4).
- Established in the Poisson limit, within this replica: perfect-square indices; antiperiodic gluing forced by integer l; l=0 less singular extension supplied by the algebra.
- Conditional (Friedrichs l!=0, zeta-type l-sum, block class, one loop, alpha=1, LUV^2, 0<n<3): 2R_f=(n^2-1)/(12n); Dirac +1/3; gap (14-N_s-4n_D)/4.
- Numerical only: sector constants, tip-data shifts, window decrease.
- Bounded negative within this class: Dirac sector does not supply -4kappa_X; tip shift -(N_s+2)/4 n_D-independent; G_A=G_T iff N_s+4n_D=14 (content condition, not a prediction).
- Unresolved: Tr rho_D^n of the matrix state is this replica; non-conformal tensor-block stationarity; map g^(0)->g.
- Overall: PROGRAMME-CONDITIONAL sub-lemma; B remains OPEN; not a breakthrough.

## Open avenues (unchanged from r1, ranked derivation-first)
1. B.ncone-trrho-replica: which Z_n-invariant coordinate matrix (Y h(N) in the subalgebra) identifies Tr rho_D^n of the matrix state; dynamical replica with Theta adjusting with n is one route. After this item only the bosonic count depends on that choice.
2. B.ncone-cellscale-tip: proper times comparable with the tip cell.
3. Yukawa couplings restored, or block-class relaxation (B.ncone-rho2X-coupling).
4. c_T bookkeeping choices: alpha != 1, LUV^2 choice.
5. Edge modes, matrix measure (B.ncone-edge-measure), non-Friedrichs extensions at nu<1 (a choice, not a derivation).

## Scan statement
Digest plus targeted reads. The r1 full scan for ordinal 63 (reports/full-scan-2026-11-28.md) still applies: live appH sha1 equals PRE 2ec9de7d..., bib unchanged, make_digest --check DIGEST CURRENT (weak on this dirty tree; PRE hash operative). Targeted reads: appH L159-161, L563-567; ch17 L121-123. All runs in my scratchpad (two verify runs, compile cert, throwaway git repo). No background processes; no repository files written.
