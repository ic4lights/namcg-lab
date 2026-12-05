# Byte-surgery edits to proposal-r1.md (erratum + official capped-run record).
# Run: python -I proposals/167-a-rank4-products-remainder-bound/edit_proposal_r1.py
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'proposal-r1.md')
d = open(p, 'r', encoding='utf-8', newline='').read()

def rep(old, new, cnt=1):
    global d
    assert d.count(old) == cnt, (old[:80], d.count(old))
    d = d.replace(old, new)

old1 = r'''1. `python -I verify167_remainder.py` (single capped run; sympy; the official log is
   `run167_final.log`). Expected final line:
   `MOY167 PASS=<N> FAIL=0 TEETH_FIRED=<M>  (<t> s)` (counts filled after the official run; FAIL
   must be 0).
   The monomial Moyal kernel uses an expand-based exact zero test (expand(p)=0 iff p=0 in the
   coefficient ring Q(ell,I); a first version used per-coefficient sp.simplify and stalled beyond any
   usable cap on the composed quadratic-section pairs - disclosed and superseded here; all
   mathematical checks keep their own simplify/expand comparisons). Disclosed capped runs: two
   earlier launches of this verifier were killed while stuck inside that per-coefficient simplify
   (no check output was lost from the final run; the final run below is the official one).
   Must include the FIRE lines CTRL-A/B/Z/J/K/C/... and "ok" lines for: chart element
   identity (16 pairs), drift decomposition (16 pairs), N-generated remainder (16 pairs),
   q-star algebra, Lagrange identity, telescoping + negative tooth, frame closed values,
   orthogonality splits, bound gap positivity, relative defects, CTRL-D
   (Q vs Q_* distinct objects), CTRL-G/H/I teeth. Every hygiene assertion has an injected
   positive control that must FIRE.'''

new1 = r'''1. `python -I scripts/run_capped.py --timeout 300 -- python -u -I verify167_remainder.py`
   (repo root; 300 s hard cap per the author timeout policy 2026-12-04). Official log:
   `run167_capped4.log`; recorded result: `MOY167 PASS=43 FAIL=0 TEETH_FIRED=15  (117.8 s)`,
   `run_capped: rc=0 wall=118.9s`. The 15 fired controls: CTRL-symplectic/A/B/Z/J/K/C/T/T2/D/E/F/G/H/I/V;
   "ok" lines cover: chart element identity (16 pairs), drift decomposition (16 pairs),
   N-generated remainder identity (16 pairs), q-star algebra + Lagrange identity, telescoping,
   frame closed values (657/16 etc.), orthogonality splits, bound gap positivity, relative
   defects, sweep with numericity guard, (0,1)/(1,3) data. Every hygiene assertion keeps its
   injected positive control (generator CTRL-S1..S4, cert trailing-space control - see items 2-4).
   Run history (disclosure; the original background launch was stopped at the policy deadline per
   orchestrator directive, author timeout policy 2026-12-04: background work gets a fixed
   <=10-minute deadline and a capped disclosed run is a result):
   - `run167_final.log`: stopped background run, ends
     `POLICY-STOPPED: background run killed at orchestrator timeout deadline` (14 ok + 6 FIRE before stop).
   - `run167_capped.log`: `CAPPED rc=124 wall=300.4s`; block-buffered stdout lost on kill (why later
     runs use `python -u`).
   - `run167_capped2.log`: `CAPPED rc=124`; harvest 14 ok + 6 FIRE, 0 FAIL; stall localized to the
     dense random-symbol Moyal composition in section B. Speedups applied between runs
     (exactness-preserving; check contents unchanged): expand instead of internal simplify inside
     d2/ip/normsq; memoized d2; numeric-before-integrate sweep on exact rationals; the dense random
     quadratic pair of the CTRL-T composition replaced by same-hypothesis-class sparse quadratic pairs.
   - `run167_capped3.log`: `MOY167 PASS=42 FAIL=3 TEETH_FIRED=13 (118.7 s)` - one chk FAIL (F:
     N-sector relative bound) and DEAD CTRL-H/CTRL-I. Diagnosis (independently re-derived): the check
     expectation - inherited into the payload sentence from the earlier derivation note - carried a
     spurious factor 1/t^2; the correct ratio against ||W(a_0)||^2 is
     s^2(4t^2+s^2t^2/r_*^2+ell^2)/(2r_*^2) (the run's own printed closed form; dimensionally consistent
     with the recorded ell^4/t^2, the wrong one is not). CTRL-I regime points were built on the wrong
     scaling and CTRL-H's pts[0] witness was too small-ell to need the S||I|| sector (moved to a
     large-ell witness where it is genuinely needed). Verifier expectations corrected (erratum below).
   - `run167_capped4.log`: official, fully green.
   The earlier per-coefficient sp.simplify zero test in the monomial Moyal kernel remains superseded
   by the expand-based exact zero test (expand(p)=0 iff p=0 in Q(ell,I)[v]); all mathematical checks
   keep their own simplify/expand comparisons. The verifier was modified after certification
   (performance + the expectation erratum); the certified payload bytes are untouched (INS/POST
   hashes in items 2-3 unchanged). IMPORTANT: the certified r1 payload still carries the wrong
   N-ratio sentence - see the Erratum below; it must not be integrated as certified.

### Erratum (relative N-part ratio; must be applied before integration)

The certified r1 payload sentence (`payload_src_r1.tex` lines 61-63, INS
7279a02037b7c77dbd767e41ce3fef017d1a0510):

    relative ratio \(s^2(4t^2+Q_W^2+\ell^2)/(2r_*^2t^2)\): at \(t=s\) the recorded regime
    \(\ell\ll s\ll r_*\) with \(s^2\gg\ell r_*\) suppresses it below
    \(2s^2/r_*^2 + O(\ell^2/r_*^2 + s^4/r_*^4)\).

is wrong by a factor 1/t^2 in the ratio. Re-derivation: ratio = K ||N_0||^2 / ||W(a_0)||^2 with
K = 4t^2+Q_W^2+ell^2, ||N_0||^2 = s^4t^4/(32 ell^2 r_*^4) (green check), ||W(a_0)||^2 =
s^2t^4/(16 ell^2 r_*^2) (green check), hence ratio = s^2 K/(2 r_*^2) = the closed form printed in
`run167_capped3.log` and verified green in `run167_capped4.log` ("N-sector relative bound = ...
(exact, erratum-corrected) and positive"). Replacement text for an r2 payload (keep the preceding
clause "while the \(N\)-part of the bound gives the relative ratio"):

    relative ratio \(s^2(4t^2+Q_W^2+\ell^2)/(2r_*^2)\): at \(t=s\) this equals
    \(2s^4/r_*^2 + O(\ell^2s^2/r_*^2 + s^5/r_*^4)\), suppressed when \(s\ll r_*\).

All other certified sentences are unaffected (every other check is green in run 4; CTRL-I fires
with the corrected scaling). The r2 regeneration is mechanical (generator unchanged except this
text; PRE/pins/cert re-run unchanged).'''

rep(old1, new1)

rep(r'''- Regime suppression of the relative N-part: conditional result (hypotheses: recorded regime
  ell << s << r_*, s^2 >> ell r_*, t = s).''',
r'''- Regime suppression of the relative N-part: conditional result (hypotheses: t = s and
  s << r_*; erratum-corrected ratio - the certified r1 payload sentence carries the pre-erratum
  expression with a spurious 1/t^2, see Erratum under Verification scripts).''')

rep('''plus the continuum/consistency limits. The products remainder itself is now exactly
controlled on the recorded frame.''',
'''plus the continuum/consistency limits. The products remainder itself is now exactly
controlled on the recorded frame. Mechanically pending: the r2 payload regeneration carrying the
Erratum replacement sentence (text-only change; generator, pins and cert re-run unchanged).''')

rep('''- Replaced the per-coefficient sp.simplify zero test in the monomial Moyal kernel by an exact
  expand-based test (equivalent in the coefficient ring) to make sections B-F terminate in usable
  time; the checks themselves are unchanged.''',
'''- Replaced the per-coefficient sp.simplify zero test in the monomial Moyal kernel by an exact
  expand-based test (equivalent in the coefficient ring) to make sections B-F terminate in usable
  time; the checks themselves are unchanged.
- Complied with the 2026-12-04 timeout policy: stopped the background launch at the deadline, moved
  to capped foreground runs, and record the CAPPED rc=124 runs as disclosed results. Trim targets
  were chosen from the harvested logs (d2 memoization, numeric sweep, sparse CTRL-T pair) -
  exactness-preserving changes that keep every check, positive control and tooth.
- On the capped-3 FAIL, corrected the verifier expectation (and the CTRL-I/CTRL-H witnesses) to the
  independently re-derived ratio instead of shipping a known-wrong expectation, and kept the
  certified payload bytes untouched: the payload error is recorded as an Erratum with a replacement
  sentence for r2 rather than silently regenerating certified bytes.''')

rep('''- Re-run the three scripts; the certificate was produced from the spliced file only, and the
  working-tree appH file was not modified.''',
'''- Re-run the three scripts; the certificate was produced from the spliced file only, and the
  working-tree appH file was not modified.
- Do not integrate the certified N-ratio sentence as-is: it carries the pre-erratum expression
  (spurious 1/t^2); the replacement text is in the Erratum subsection under Verification scripts.
  The certificate certifies bytes and layout, not that one formula; treat the Erratum as part of
  the package.
- Official verifier record: `MOY167 PASS=43 FAIL=0 TEETH_FIRED=15` (`run167_capped4.log`, capped at
  300 s, rc=0); `run167_capped3.log` (PASS=42 FAIL=3) is the disclosed run that exposed the erratum.''')

open(p, 'w', encoding='utf-8', newline='').write(d)
print('ALL PROPOSAL EDITS OK')
