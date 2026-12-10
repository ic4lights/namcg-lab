# make185_r2.py -- generator for proposal 185 round 2 (revision round, per review-r1.md).
# Run from the repo root:
#     python proposals/185-a-rank4-hquad-specification/make185_r2.py
#
# Changes from round 1 (wording only; no mathematics changes):
#   M1 (review-r1.md, MAJOR): payload line 5 replaced by the gatekeeper's corrected
#      snippet VERBATIM -- polynomial scoping "for \(f\) a real polynomial of degree at
#      most \(2\) in the \(x_k\)" + order quantifier "at every reversal-symmetric order".
#   m1 (review-r1.md, MINOR, applied since the payload is touched anyway): payload line 19
#      conditional clause now reads "under the two readings of the preceding paragraph and
#      the normalization \(-\mathrm iK_0\)" (names the commutator-matrix reading too).
# P1 and P2 splice AS A UNIT (P2's forward reference requires P1's paragraph title);
# P2's bytes are unchanged from round 1. r1 artifacts stay byte-untouched; every r2
# artifact gets a new filename. Uses scripts/payload_kit.py (author-approved 2026-11-29).
# No repository file outside the proposal folder is written.

import os
import sys

sys.path.insert(0, os.path.join('scripts'))
import payload_kit as pk

PROP = 'proposals/185-a-rank4-hquad-specification'

# ---- PRE pin: re-verified before splicing this session (matches the uncommitted
# ---- item-183 r2 working tree; review-r1.md source-reading record agrees).
PRE_SHA1 = '38279a92bdf076cc44f5c150f7f734c312cd4bf6'
PRE_LEN = 1133859
PRE_LINES = 5792
pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
assert pre.count(b'\n') == PRE_LINES, 'PRE line count changed'
assert pre.count(b'\r\n') == PRE_LINES and pre.replace(b'\r\n', b'').count(b'\n') == 0
print('PRE   sha1 %s  %d B  %d lines  (pin OK)' % (PRE_SHA1, len(pre), PRE_LINES))

# ---- payload source -> CRLF payload
src = open(os.path.join(PROP, 'payload_src_r2.tex'), 'rb').read()
payload = pk.to_crlf_payload(src)

# ---- r2 content pins (review-r1.md findings M1 and m1): the corrected sentences must
# ---- be present exactly once; the unscoped r1 phrasings must be absent.
NEW5 = (b'By the preceding paragraph, with the one-particle reading of the trace, for \\(f\\) a real '
        b'polynomial of degree at most \\(2\\) in the \\(x_k\\), \\(H_{\\mathrm{quad}}=\\mathrm d\\Gamma'
        b'_{\\mathrm F}(\\mathsf h)\\) satisfies this identity at every reversal-symmetric order exactly '
        b'when the one-particle operator \\(\\mathsf h\\) on the image of the isometry is')
OLD5 = (b'By the preceding paragraph, with the one-particle reading of the trace, '
        b'\\(H_{\\mathrm{quad}}=\\mathrm d\\Gamma_{\\mathrm F}(\\mathsf h)\\) satisfies this identity '
        b'exactly when the one-particle operator \\(\\mathsf h\\) on the image of the isometry is')
NEW19 = (b'under the two readings of the preceding paragraph and the normalization '
         b'\\(-\\mathrm iK_0\\)')
OLD19 = (b'under the one-particle reading of the trace and the normalization '
         b'\\(-\\mathrm iK_0\\)')
assert payload.count(NEW5) == 1, 'M1 corrected headline sentence not present exactly once'
assert payload.count(OLD5) == 0, 'unscoped r1 headline sentence still present'
assert payload.count(NEW19) == 1, 'm1 corrected conditional clause not present exactly once'
assert payload.count(OLD19) == 0, 'r1 conditional clause still present'

# ---- positive controls for the content pins: they must FIRE on the r1 payload (the
# ---- unscoped phrasings are exactly what r1 carried) and on a reintroduced mutation.
src1 = open(os.path.join(PROP, 'payload_src_r1.tex'), 'rb').read()
pl1 = pk.to_crlf_payload(src1)
assert pl1.count(OLD5) == 1 and pl1.count(NEW5) == 0, 'r1 control: OLD5/NEW5 pins did not discriminate'
assert pl1.count(OLD19) == 1 and pl1.count(NEW19) == 0, 'r1 control: OLD19/NEW19 pins did not discriminate'
assert pl1.count(NEW5) == 0 and pl1.count(OLD5) == 1  # r1 payload carries the defect M1 records
mut = payload.replace(NEW5, OLD5)
assert mut.count(NEW5) == 0 and mut.count(OLD5) == 1, 'mutation control did not fire'
print('content pins: M1/m1 corrections present once each, r1 phrasings absent; '
      'positive controls FIRE on the r1 payload and on a reintroduced mutation')

# ---- guards with positive controls (same configuration as round 1)
bib = open('bib/namcg.bib', 'rb').read()
cfg = pk.GuardConfig(
    closer=b'and close nothing in Problem~A.\r\n\r\n',
    closer_token=b'close nothing in Problem~A',
    cite_keys=pk.bib_keys(bib),
)
pk.check_payload(payload, cfg)

# ---- escape-survival between source file and payload bytes (item-144 lesson)
diff = pk.escape_survival(src, payload)
assert not diff, f'escape survival difference: {diff}'
corrupt = payload.replace(b'\\gamma', b'gamma', 1)
diffc = pk.escape_survival(src, corrupt)
assert diffc, 'escape-survival positive control did not fire'
print('escape-survival: identical backslash-command multiset; control FIRED on corrupted payload')

# ---- P1: canonical splice before the unique two-line Missing-step anchor
ANCHOR = (b'\\paragraph{Missing step.}' + b'\r\n'
          b'An error-controlled identification of the algebraic inclusion generated\r\n')
assert pre.count(ANCHOR) == 1, 'P1 anchor not unique'
assert (pre + ANCHOR).count(ANCHOR) != 1, 'anchor-uniqueness positive control did not fire'
post1 = pk.splice_before(pre, ANCHOR, payload)
print('P1 (splice_before):')
pk.splice_report(pre, payload, post1, ANCHOR)

# ---- P2: one-sentence staleness correction (bytes unchanged from round 1)
OLD2 = ('\\(H_{\\mathrm{quad}}\\) is not specified for this background, and the formula for \\(K_0\\) '
        'is written for constant \\(\\Theta\\), whereas here the bivector '
        '\\(\\ell c_{kl}{}^mX_m\\) is an operator.').encode('ascii')
NEW2 = ('The formula for \\(K_0\\) at the operator bivector \\(\\ell c_{kl}{}^mX_m\\) is derived in '
        'the paragraph on the charge \\(K_0\\) at the operator bivector of the rank-\\(4\\) point, '
        'and a conditional specification of \\(H_{\\mathrm{quad}}\\) for this background is given '
        'in the paragraph on the specification of \\(H_{\\mathrm{quad}}\\) at the rank-\\(4\\) point.'
        ).encode('ascii')
assert len(OLD2) == 188 and len(NEW2) == 345, 'P2 byte lengths changed from round 1'
assert post1.count(OLD2) == 1, 'P2 old sentence not unique after P1'
assert (post1 + OLD2).count(OLD2) != 1, 'P2-uniqueness positive control did not fire'
post2 = pk.replace_once(post1, OLD2, NEW2)
print('P2 (replace_once): old %d B -> new %d B' % (len(OLD2), len(NEW2)))

# ---- byte chain and hard pins (INS/POST computed once, then pinned; any drift fails loudly)
chain = len(pre) + len(payload) - len(OLD2) + len(NEW2)
assert len(post2) == chain, 'byte chain mismatch'
assert len(post2 + b'x') != chain, 'byte-chain positive control did not fire'
print('byte chain: PRE %d B + payload %d B - old %d B + new %d B = POST %d B'
      % (len(pre), len(payload), len(OLD2), len(NEW2), len(post2)))
INS_SHA1, INS_LEN = '63c4de24738ea5d45674fbd5a6ed05087b4ab0bb', 4979
POST1_SHA1, POST1_LEN = '6971bcfb640cdc4da3480ab721089d2103585f0e', 1138838
POST_SHA1, POST_LEN = '1dbd2a67bee8e43e82f7d1898491659d78e2a50b', 1138995
assert pk.sha1(payload) == INS_SHA1 and len(payload) == INS_LEN, 'INS pin mismatch'
assert pk.sha1(post1) == POST1_SHA1 and len(post1) == POST1_LEN, 'POST1 pin mismatch'
assert pk.sha1(post2) == POST_SHA1 and len(post2) == POST_LEN, 'POST pin mismatch'
print('INS pin OK: %s  %d B  CRLF=%d' % (INS_SHA1, INS_LEN, payload.count(b'\r\n')))
print('POST1 pin OK: %s  %d B' % (POST1_SHA1, POST1_LEN))
print('POST pin OK: %s  %d B' % (POST_SHA1, POST_LEN))

# ---- unit-splice consistency: P2's forward reference matches P1's paragraph title
TITLE = (b'\\paragraph{Specification of \\(H_{\\mathrm{quad}}\\) at the rank-\\(4\\) point.}')
FWD = (b'the paragraph on the specification of \\(H_{\\mathrm{quad}}\\) at the rank-\\(4\\) point')
assert post2.count(TITLE) == 1, 'P1 paragraph title not unique in POST'
assert post2.count(FWD) == 1, 'P2 forward reference not unique in POST'
print('unit splice: P1 title and P2 forward reference each occur once in POST')

# ---- write the spliced file and the report inside the proposal folder (new r2 names)
out = os.path.join(PROP, 'appH-spliced-r2.tex')
open(out, 'wb').write(post2)
lines = [
    'proposal 185 r2 splice report (round 2: M1 + m1 wording corrections; no math changes)',
    'PRE   sha1 %s  %d B  %d lines' % (PRE_SHA1, PRE_LEN, PRE_LINES),
    'P1 anchor: two-line Missing-step form (single-line form has 9 hits, NOT unique)',
    'INS   sha1 %s  %d B  CRLF=%d' % (INS_SHA1, INS_LEN, payload.count(b'\r\n')),
    'POST1 sha1 %s  %d B' % (POST1_SHA1, POST1_LEN),
    'P2 old %d B -> new %d B (replace_once, uniqueness asserted; bytes unchanged from r1)' % (len(OLD2), len(NEW2)),
    'POST  sha1 %s  %d B' % (POST_SHA1, POST_LEN),
    'anchor PRE line %d -> POST line %d; payload POST lines %d-%d'
    % (pk.line_of(pre, pre.index(ANCHOR)), pk.line_of(post2, post2.index(ANCHOR)),
       pk.line_of(pre, pre.index(ANCHOR)), pk.line_of(pre, pre.index(ANCHOR)) + payload.count(b'\n') - 1),
    'spliced file: %s' % out,
]
open(os.path.join(PROP, 'report-r2.txt'), 'w', encoding='ascii', newline='\n').write('\n'.join(lines) + '\n')
print('\n'.join(lines))
print('generator OK; repository file untouched')