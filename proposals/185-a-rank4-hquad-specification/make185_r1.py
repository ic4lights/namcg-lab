# make185_r1.py -- generator for proposal 185 round 1. Run from the repo root:
#     python proposals/185-a-rank4-hquad-specification/make185_r1.py
# Pins PRE, loads the payload source, runs the shared kit guards with positive
# controls, splices P1 (new paragraph before "Missing step.") and P2 (one-sentence
# staleness correction at appH L1315), writes the spliced file and the report.
# Uses scripts/payload_kit.py (author-approved 2026-11-29). No repository file
# outside the proposal folder is written.

import os
import sys

sys.path.insert(0, os.path.join('scripts'))
import payload_kit as pk

PROP = 'proposals/185-a-rank4-hquad-specification'

# ---- PRE pin (verified twice this session against the working tree)
PRE_SHA1 = '38279a92bdf076cc44f5c150f7f734c312cd4bf6'
PRE_LEN = 1133859
pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)

# ---- payload source -> CRLF payload
src = open(os.path.join(PROP, 'payload_src_r1.tex'), 'rb').read()
payload = pk.to_crlf_payload(src)

# ---- guards with positive controls
bib = open('bib/namcg.bib', 'rb').read()
cfg = pk.GuardConfig(
    closer=b'and close nothing in Problem~A.\r\n\r\n',
    closer_token=b'close nothing in Problem~A',
    cite_keys=pk.bib_keys(bib),
)
pk.check_payload(payload, cfg)

# ---- escape-survival between source file and payload (item-144 lesson)
diff = pk.escape_survival(src, payload)
assert not diff, f'escape survival difference: {diff}'
print('escape-survival: identical backslash-command multiset')

# ---- P1: canonical splice before the unique two-line Missing-step anchor
ANCHOR = (b'\\paragraph{Missing step.}\r\n'
          b'An error-controlled identification of the algebraic inclusion generated\r\n')
assert pre.count(ANCHOR) == 1, 'P1 anchor not unique'
post1 = pk.splice_before(pre, ANCHOR, payload)
print('P1 (splice_before):')
pk.splice_report(pre, payload, post1, ANCHOR)

# ---- P2: one-sentence staleness correction at the Euler-elements paragraph
OLD2 = ('\\(H_{\\mathrm{quad}}\\) is not specified for this background, and the formula for \\(K_0\\) '
        'is written for constant \\(\\Theta\\), whereas here the bivector '
        '\\(\\ell c_{kl}{}^mX_m\\) is an operator.').encode('ascii')
NEW2 = ('The formula for \\(K_0\\) at the operator bivector \\(\\ell c_{kl}{}^mX_m\\) is derived in '
        'the paragraph on the charge \\(K_0\\) at the operator bivector of the rank-\\(4\\) point, '
        'and a conditional specification of \\(H_{\\mathrm{quad}}\\) for this background is given '
        'in the paragraph on the specification of \\(H_{\\mathrm{quad}}\\) at the rank-\\(4\\) point.'
        ).encode('ascii')
assert post1.count(OLD2) == 1, 'P2 old sentence not unique after P1'
post2 = pk.replace_once(post1, OLD2, NEW2)
print('P2 (replace_once): old %d B -> new %d B' % (len(OLD2), len(NEW2)))
print('byte chain: PRE %d B + payload %d B - old %d B + new %d B = POST %d B'
      % (len(pre), len(payload), len(OLD2), len(NEW2), len(post2)))
assert len(post2) == len(pre) + len(payload) - len(OLD2) + len(NEW2)

# ---- write the spliced file and the report inside the proposal folder
out = os.path.join(PROP, 'appH-spliced-r1.tex')
open(out, 'wb').write(post2)
lines = [
    'proposal 185 r1 splice report',
    'PRE   sha1 %s  %d B' % (pk.sha1(pre), len(pre)),
    'P1 anchor: two-line Missing-step form (single-line form has 9 hits, NOT unique)',
    'INS   sha1 %s  %d B  CRLF=%d' % (pk.sha1(payload), len(payload), payload.count(b'\r\n')),
    'POST1 sha1 %s  %d B' % (pk.sha1(post1), len(post1)),
    'P2 old %d B -> new %d B (replace_once, uniqueness asserted)' % (len(OLD2), len(NEW2)),
    'POST  sha1 %s  %d B' % (pk.sha1(post2), len(post2)),
    'spliced file: %s' % out,
]
open(os.path.join(PROP, 'report-r1.txt'), 'w', encoding='ascii', newline='\n').write('\n'.join(lines) + '\n')
print('\n'.join(lines))
print('generator OK; repository file untouched')