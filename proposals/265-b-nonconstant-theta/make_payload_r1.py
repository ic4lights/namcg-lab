"""Generator for proposal 265 round 1 (run from the repository root).

Pins PRE, builds the CRLF payload from payload_src_r1.tex, runs the kit guards (every positive control must fire),
adds proposal-specific guards with their own positive controls (HTML entity, backslash survival, quoted numbers),
splices before the unique anchor, appends the BibTeX entry, writes the spliced copies INSIDE the proposal folder
(appH-spliced-r1.tex, namcg-spliced-r1.bib) and payload_r1_crlf.tex / bib_payload_r1_crlf.bib, and prints the
PRE / INS / POST lines.  POST is recomputed independently by slicing.
"""
import re
import sys
sys.path.insert(0, 'scripts')
import payload_kit as pk

FOLDER = 'proposals/265-b-nonconstant-theta'
PRE_SHA1 = '54c307bed6c549dda45b5718a149a777c1bd5cb4'
PRE_LEN = 1511349
BIB_SHA1 = '750790b3ac8285856d8625a875338139dc0f3a64'
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
CLOSER = b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n'

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
bib = pk.read('bib/namcg.bib', sha1=BIB_SHA1)
src = open(FOLDER + '/payload_src_r1.tex', 'rb').read()
payload = pk.to_crlf_payload(src)

keys = pk.bib_keys(bib) | {b'Steinacker2020torsion'}
HTML = rb'&(?:amp|lt|gt|quot|apos|nbsp|#[0-9]+|#x[0-9a-fA-F]+);'
cfg = pk.GuardConfig(closer=CLOSER, closer_token=b'Problem~B remains open', cite_keys=keys,
                     extra_forbidden=[('html-entity', HTML)])
pk.check_payload(payload, cfg)

# proposal-specific positive control for the HTML-entity guard (the kit does not inject extra_forbidden)
assert 'html-entity' not in pk.guards(payload, cfg)
assert 'html-entity' in pk.guards(pk._inject(payload, b' a &amp; b '), cfg)
print('CTRL-FIRED html-entity')

# backslash survival: source vs payload, plus a control that corrupts one \rho into CR+'ho'
surv = pk.escape_survival(src, payload)
assert surv == {}, surv
bad = payload.replace(b'\\rho', b'\rho', 1)
assert pk.escape_survival(src, bad) != {}
print('backslash survival: CLEAN; CTRL-FIRED backslash-survival')

# quoted numbers: every digit run in the payload must be in the provenance table (machine-checked elsewhere)
PROV = {
    b'1': 'index/exponent', b'2': 'index/exponent/2pi/2-jets', b'3': 'tfrac13 / three-metric', b'4': 'exponents/O(4)/tfrac14/4pi',
    b'5': 'eq (5.69)-(5.73)', b'6': 'O(l^6)', b'15': '2pi/15, 4pi/15 (Gray expansion, check_ball_constants.py)',
    b'40': 'deg-2 varpi directions (prove_identity_field.py)', b'80': 'deg-3 varpi directions (prove_identity_field.py)',
    b'780': 'pair sums 40*39/2 (prove_identity_field.py: 820 = 40 + 780 evaluations)', b'69': 'Steinacker eq. 5.69 (body read)',
    b'73': 'Steinacker eq. 5.73 (body read)', b'0': 'J=0, delta rho=0',
}
body = re.sub(rb'\\(?:cite|ref|eqref)\{[^}]*\}', b'', payload)
nums = set(re.findall(rb'(?<![A-Za-z0-9])[0-9]+(?![0-9])', body))
missing = nums - set(PROV)
assert not missing, missing
assert set(re.findall(rb'[0-9]+', pk._inject(body, b' 137 '))) - set(PROV), 'quote-check control dead'
print('quoted numbers: %s all sourced; CTRL-FIRED unsourced-number' % sorted(n.decode() for n in nums))
assert 40 * 39 // 2 == 780 and 40 + 780 == 820 and 4 * 20 == 80

post = pk.splice_before(pre, ANCHOR, payload)
i = pre.index(ANCHOR)
assert post == pre[:i] + payload + pre[i:]
pk.splice_report(pre, payload, post, ANCHOR)

entry = open(FOLDER + '/bib_payload_r1.bib', 'rb').read().replace(b'\r\n', b'\n').replace(b'\n', b'\r\n')
pk.check_bib_entry(entry, pk.bib_keys(bib))
bib_post = pk.append_bib(bib, entry)
print('BIB PRE  sha1 %s  %d B' % (pk.sha1(bib), len(bib)))
print('BIB INS  sha1 %s  %d B' % (pk.sha1(entry), len(entry)))
print('BIB POST sha1 %s  %d B' % (pk.sha1(bib_post), len(bib_post)))
assert bib_post == bib + b'\r\n' + entry

open(FOLDER + '/payload_r1_crlf.tex', 'wb').write(payload)
open(FOLDER + '/bib_payload_r1_crlf.bib', 'wb').write(entry)
open(FOLDER + '/appH-spliced-r1.tex', 'wb').write(post)
open(FOLDER + '/namcg-spliced-r1.bib', 'wb').write(bib_post)
print('written: payload_r1_crlf.tex, bib_payload_r1_crlf.bib, appH-spliced-r1.tex, namcg-spliced-r1.bib')
