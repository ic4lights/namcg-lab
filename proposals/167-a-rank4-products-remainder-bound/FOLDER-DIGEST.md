# FOLDER-DIGEST 167-a-rank4-products-remainder-bound (r2)

Verdict-ready summary: exact chart-vs-frozen products remainder on the A_{4,12}
stationary background. Central claim (established, symbolic): with T(v)=y_*+v,
f_k=x_k o T, a_k=x_{*k}+(Dx(y_*)v)_k, the gap r_kl=f_k star f_l - a_k star_{Theta(x_*)} a_l
equals a_k star x^{(2)}_l + x^{(2)}_k star a_l + x^{(2)}_k star x^{(2)}_l (the recorded
N-components' symbols) for all 16 pairs at a generic freeze point, its Poisson sector is
exactly the bivector drift (i/2)(Theta_kl(x)-Theta_kl(x_*)) o T, and on the recorded frame
p_*=0, zeta_*=(r_*/ell,0) and model window the HS norms ||W(r_00)||^2, ||W(r_02)||^2 have
closed forms with exact orthogonal splits, a derived bound
||W(r_00)||^2 <= (4A_0^2+Q_W^2+ell^2)||N_0||^2 + (ell^4/4)||I||^2 whose gap is a manifestly
nonnegative window density, and relative defects ell^4/t^2 (const part) and
s^2(4t^2+Q_W^2+ell^2)/(2 r_*^2) (N part, erratum-corrected; at t=s equals
2s^4/r_*^2 + ell^2 s^2/(2 r_*^2) + s^6/(2 r_*^4)).
Closes nothing: Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL; no
H_D/U_ent identification; no kappa selection; Q and Q_* never interchanged.

Round 2 (review-r1: ACCEPT WITH REQUIRED REVISIONS, findings 1 blocking / 2 major / 3 minor):
the ratio sentence is corrected to the gatekeeper's verbatim snippet, the generator now pins
that text with positive control CTRL-S5 (FIRES), and the r2 bytes below supersede the r1 bytes
as the integration candidate. r1 artifacts are kept byte-frozen for audit.

## Byte accounting (appH chain)

- PRE  chapters/appH-microscopic-proofs.tex  sha1 db4ea3286cc37f0630ecaad74741e53521058c73  1,039,156 B
  (re-verified live at r2 generation; working tree untouched)
- anchor line `\paragraph{Products of the frozen local model at the stationary point.} Fix \(y_*=(\zeta_*,p_*)\) with`
  unique at byte 83,336 (line 644), blank-line preceded
- r2 INTEGRATION CANDIDATE:
  - INS  payload-r2.tex       sha1 966011194940e6bb3f8935614aaa46badf62b664  4,018 B (CRLF=70)
  - POST appH-spliced-r2.tex  sha1 75492d2df57f50283819a254824396b7111a352e  1,043,174 B = PRE+INS
    (anchor POST line 714; payload POST lines 644-713)
  - differs from the r1 pair by exactly the 43-byte ratio-sentence swap (3 src lines 61-63)
- r1 generation, KEPT FOR AUDIT (NOT integrable - carries the false 1/t^2 ratio sentence):
  - INS  payload-r1.tex       sha1 7279a02037b7c77dbd767e41ce3fef017d1a0510  4,061 B
  - POST appH-spliced-r1.tex  sha1 2912cc74c302b832391c00b084a2149e8231c041  1,043,217 B
    (audit-pinned by pins167_r2.py: "PIN R1-AUDIT ... OK (kept for audit)")
- earlier superseded bytes: INS 4057 B c0d0fe54.../POST 1,043,213 B cded2b7a... (CERT FAIL:
  one Overfull hbox 65.7 pt); INS 4022 B 7352e288.../POST dd647fe6... (earlier CERT FAIL).

## Compile certificates

- r2 (cert_r2.out): payload_kit cert on 75492d2.../1,043,174: rc=[0,0,0,0]; undefined
  citations 0, undefined references 0, multiply defined 0; Overfull hbox total 0 (>2.0pt: 0);
  493 pages; probe 'Products remainder of the frozen comparison' = 1; git diff --check clean,
  injected control FIRED; CERT PASS.
- r1 (cert167_r1.log): CERT PASS on 2912cc74... compile-wise, but those bytes embed the false
  ratio sentence (review-r1 finding 1) - compile-clean is not content-clean; superseded by r2.

## Files

- TARGET.md                 dispatch target and hypothesis-class statement (written first)
- proposal-r1.md            round-1 proposal (historical record; Erratum s^5 typo superseded)
- review-r1.md              gatekeeper review: ACCEPT WITH REQUIRED REVISIONS; Corrected snippet
- proposal-r2.md            round-2 diff proposal (findings disposition, new pins, cert)
- payload_src_r2.tex        r2 payload source (LF, ASCII) 3,947 B
- payload-r2.tex            r2 generated CRLF payload (INS above)
- appH-spliced-r2.tex       r2 spliced chapter for cert (POST above); working tree NOT modified
- make_payload_r2.py        r2 generator: kit guards + CTRL-S1..S4 + ratio-text pin + CTRL-S5
- pins167_r2.py             r2 pins + text pins + r1 audit pins (PINS_EXIT=0)
- make_r2_edits.py          asserted byte-surgery patch creating the r2 files from r1 copies
- make_r2.log / pins_r2.log r2 generator (CTRL-S5 FIRE) and pins (exit 0) logs
- cert_r2.out               r2 CERT PASS record
- run167_capped5.log        r2 OFFICIAL verifier log: MOY167 PASS=43 FAIL=0 TEETH_FIRED=15
                            (118.9 s), run_capped rc=0 wall=119.9s; verifier bytes unchanged
- payload_src_r1.tex payload-r1.tex appH-spliced-r1.tex make_payload_r1.py pins167_r1.py
- edit_proposal_r1.py / edit_proposal_r1b.py   recorded proposal-edit patch scripts (asserted anchors)
- proposal-r1 logs: run167_capped4.log (r1 official 43/0/15, gatekeeper-reproduced),
  run167_capped3.log (FAIL=3: exposed the N-ratio erratum), run167_capped2.log /
  run167_capped.log (CAPPED rc=124 disclosures), run167_final.log (POLICY-STOPPED background
  run per orchestrator directive 2026-12-04), cert167_r1.log, run167.log (stale, trail only)
- verify167_remainder.py    sympy verification A-F (PASS/FAIL/TEETH_FIRED counters, teeth
  CTRL-*); unchanged since the r1 erratum fix and the gatekeeper re-run

## Reproduction (repo root)

1. python -I proposals/167-a-rank4-products-remainder-bound/make_payload_r2.py
2. python -I proposals/167-a-rank4-products-remainder-bound/pins167_r2.py
3. python -I scripts/run_capped.py --timeout 300 -- python -u -I proposals/167-a-rank4-products-remainder-bound/verify167_remainder.py
4. python -I scripts/payload_kit.py cert C:/Users/redgi/Projects/cert167-scratch chapters/appH-microscopic-proofs.tex=proposals/167-a-rank4-products-remainder-bound/appH-spliced-r2.tex --probe "Products remainder of the frozen comparison"

ERRATUM STATUS: RESOLVED in r2. The r1 certified relative N-ratio carried a spurious 1/t^2;
the r2 payload carries the gatekeeper-corrected ratio s^2(4t^2+Q_W^2+ell^2)/(2 r_*^2) with the
s^6/r_*^4 residual term, text-pinned in the generator (CTRL-S5 fires on the injected 1/t^2
variant) and re-pinned on the written artifacts by pins167_r2.py.

No files outside proposals/167-a-rank4-products-remainder-bound/ were changed; no git writes;
working-tree chapters/ untouched (PRE sha1 re-pinned by pins167_r2.py).
