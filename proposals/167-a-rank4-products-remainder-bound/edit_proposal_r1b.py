# Second edit pass: stale-passage note at the fenced payload quote; FOLDER-DIGEST update.
import os
here = os.path.dirname(os.path.abspath(__file__))

p = os.path.join(here, 'proposal-r1.md')
d = open(p, 'r', encoding='utf-8', newline='').read()
old = "```\n\n## Verification scripts"
assert d.count(old) == 1, d.count(old)
new = ("```\n\n"
       "Stale passage (quoted verbatim above, as certified): the sentence \"relative ratio\n"
       "\\(s^2(4t^2+Q_W^2+\\ell^2)/(2r_*^2t^2)\\): at \\(t=s\\) the recorded regime ... suppresses it\n"
       "below \\(2s^2/r_*^2 + O(\\ell^2/r_*^2 + s^4/r_*^4)\\)\" carries the pre-erratum expression; the\n"
       "replacement for r2 is in the Erratum subsection under Verification scripts. All other\n"
       "sentences and every other file passage quoted above are current.\n\n"
       "## Verification scripts")
d = d.replace(old, new)
open(p, 'w', encoding='utf-8', newline='').write(d)
print('FENCE NOTE OK')

p2 = os.path.join(here, 'FOLDER-DIGEST.md')
d2 = open(p2, 'r', encoding='utf-8', newline='').read()
def rep2(old, new, cnt=1):
    global d2
    assert d2.count(old) == cnt, (old[:70], d2.count(old))
    d2 = d2.replace(old, new)
rep2("- verify167_remainder.py    sympy verification A-F (PASS/FAIL/TEETH_FIRED counters, teeth CTRL-*)\n"
     "- run167_final.log          official verifier log (final MOY167 PASS=... FAIL=0 TEETH_FIRED=... line; see proposal-r1.md)\n"
     "- cert167_r1.log            CERT PASS record\n"
     "- run167.log                STALE log from earlier killed (pre-patch) launches; kept for the disclosure trail only",
     "- verify167_remainder.py    sympy verification A-F (PASS/FAIL/TEETH_FIRED counters, teeth CTRL-*);\n"
     "                            modified AFTER certification (performance trims + F-expectation erratum); verified\n"
     "                            the payload math, does not affect the certified bytes\n"
     "- run167_capped4.log        OFFICIAL verifier log: MOY167 PASS=43 FAIL=0 TEETH_FIRED=15 (117.8 s), rc=0\n"
     "- run167_capped3.log        disclosed run MOY167 PASS=42 FAIL=3: exposed the N-ratio erratum (spurious 1/t^2)\n"
     "- run167_capped2.log        CAPPED rc=124 (stall: dense random-symbol pair in B); 14 ok + 6 FIRE harvested\n"
     "- run167_capped.log         CAPPED rc=124 (buffered stdout lost; fixed with python -u)\n"
     "- run167_final.log          background run STOPPED at the policy deadline per orchestrator directive\n"
     "                            (author timeout policy 2026-12-04); ends POLICY-STOPPED line\n"
     "- cert167_r1.log            CERT PASS record (bytes and layout; see erratum note below)\n"
     "- run167.log                STALE log from earlier killed (pre-patch) launches; kept for the disclosure trail only\n"
     "- edit_proposal_r1.py / edit_proposal_r1b.py   recorded proposal-edit patch scripts (byte surgery, asserted anchors)")
rep2("No files outside proposals/167-a-rank4-products-remainder-bound/ were changed; no git writes;",
     "ERRATUM (must be applied before integration): the certified r1 payload's relative N-part ratio\n"
     "sentence carries a spurious 1/t^2; correct ratio s^2(4t^2+Q_W^2+ell^2)/(2 r_*^2) (independent\n"
     "re-derivation + capped3/capped4 runs). Replacement sentence and analysis: proposal-r1.md,\n"
     "\"Erratum\" subsection. Do not integrate that sentence as certified; r2 regeneration is mechanical.\n\n"
     "No files outside proposals/167-a-rank4-products-remainder-bound/ were changed; no git writes;")
open(p2, 'w', encoding='utf-8', newline='').write(d2)
print('DIGEST OK')
