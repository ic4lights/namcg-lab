"""Generator for proposal 265 round 2 (run from the repository root).

As make_payload_r1.py, plus:
  * review-snippet presence: every fenced latex snippet of review-r1.md and every inline replacement string the
    review quotes must occur (whitespace-normalized) in the r2 payload; the inline strings are themselves checked
    to occur in review-r1.md; positive control: deleting one snippet from the payload must make the check fire;
  * NEED placement checks (F1 insertion directly after the constant-block sentence, F5 sentence in Entropy);
  * forbidden-phrase guard for the withdrawn r1 wording, with a positive control per phrase;
  * r1 -> r2 bookkeeping: the bib entry is byte-identical to r1 (INS 7624cb67...).
Writes payload_r2_crlf.tex, bib_payload_r2_crlf.bib, appH-spliced-r2.tex, namcg-spliced-r2.bib in the proposal folder.
"""
import re
import sys
sys.path.insert(0, 'scripts')
import payload_kit as pk

FOLDER = 'proposals/265-b-nonconstant-theta'
PRE_SHA1 = '54c307bed6c549dda45b5718a149a777c1bd5cb4'
PRE_LEN = 1511349
BIB_SHA1 = '750790b3ac8285856d8625a875338139dc0f3a64'
BIB_INS_SHA1 = '7624cb67612750c009a202488bdcd1dcb3239f39'
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
CLOSER = b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n'


def norm(b):
    return re.sub(rb'\s+', b' ', b).strip()


pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
bib = pk.read('bib/namcg.bib', sha1=BIB_SHA1)
src = open(FOLDER + '/payload_src_r2.tex', 'rb').read()
payload = pk.to_crlf_payload(src)
assert pre.count(ANCHOR) == 1
print('anchor count: 1')

keys = pk.bib_keys(bib) | {b'Steinacker2020torsion'}
HTML = rb'&(?:amp|lt|gt|quot|apos|nbsp|#[0-9]+|#x[0-9a-fA-F]+);'
cfg = pk.GuardConfig(closer=CLOSER, closer_token=b'Problem~B remains open', cite_keys=keys,
                     extra_forbidden=[('html-entity', HTML)])
pk.check_payload(payload, cfg)

assert 'html-entity' not in pk.guards(payload, cfg)
assert 'html-entity' in pk.guards(pk._inject(payload, b' a &amp; b '), cfg)
print('CTRL-FIRED html-entity')

surv = pk.escape_survival(src, payload)
assert surv == {}, surv
bad = payload.replace(b'\\rho', b'\rho', 1)
assert pk.escape_survival(src, bad) != {}
print('backslash survival: CLEAN; CTRL-FIRED backslash-survival')

# ---- review snippets (verbatim) -------------------------------------------------------------------------
review = open(FOLDER + '/review-r1.md', 'rb').read()
fenced = re.findall(rb'```latex\r?\n(.*?)```', review, flags=re.S)
assert len(fenced) == 5, len(fenced)   # F2, F3, F1(b) insertion, F4, F5
INLINE = [   # inline replacement strings quoted in review-r1.md (F3, F1(b) x3, F4); trailing list commas kept
    rb'on the 780 sums of two distinct first-derivative directions',
    rb'which the conditions imposed at \(p\) by the linearised tree-level equation do not imply',
    rb'whenever their two-jets at \(p\) are of the kind tested',
    rb'the extension of two-jets at \(p\) to solutions near \(p\),',
    rb'the local expansion, its extension to \(\Pi\) and the proper-time limits stated',
]
nrev = norm(review)
for s in INLINE:
    assert norm(s) in nrev, s
snips = [norm(f) for f in fenced] + [norm(s) for s in INLINE]
npay = norm(payload)


def snippet_misses(np_):
    return [s for s in snips if s not in np_]


assert snippet_misses(npay) == [], snippet_misses(npay)
assert snippet_misses(npay.replace(snips[0], b'', 1)), 'snippet control dead'
print('review snippets: %d fenced + %d inline present verbatim (whitespace-normalized); CTRL-FIRED snippet-missing'
      % (len(fenced), len(INLINE)))

# ---- NEED placement --------------------------------------------------------------------------------------
NEED = [
    rb'while it vanishes for the constant block. That every such two-jet of \(\bar\omega\) and of the direction',
    rb'linearised equation, whenever their two-jets at \(p\) are of the kind tested. The factor',
    rb'They do not prove the extension of two-jets at \(p\) to solutions near \(p\), or the local expansion about'
    rb' nonconstant backgrounds',
    rb'shown equivalent to it. The tree-level equation gives Ricci flatness',
]
for s in NEED:
    assert norm(s) in npay, s
assert any(norm(s) not in npay.replace(norm(NEED[0]), b'') for s in NEED), 'NEED control dead'
print('NEED placement: %d CLEAN; CTRL-FIRED need-missing' % len(NEED))

# ---- withdrawn r1 wording --------------------------------------------------------------------------------
FORBID = [
    rb'is therefore the Einstein equation of \(G\) with the source',
    rb'affine in the second derivatives',
    rb'sums of two of them',
    rb'which the linearised tree-level equation does not imply',
    rb'the form of a first-order energy density',
    rb'for this background and constant proper-time limits',
    rb'the local expansion and the proper-time limits stated',
    rb'About a nonconstant solution of the tree-level equation the \(\LUV^2\) term is therefore not stationary on the'
    rb' directions with \(\delta\rho=0\) that solve the linearised equation.',
    rb'It gives Ricci flatness',
]
r1 = norm(open(FOLDER + '/payload_src_r1.tex', 'rb').read())
for f in FORBID:
    nf = norm(f)
    assert nf in r1, ('phrase not in r1', f)
    assert nf not in npay, ('withdrawn phrase present', f)
print('forbidden r1 wording: %d phrases, each present in r1 and absent in r2; CTRL-FIRED forbidden (r1 payload trips all %d)'
      % (len(FORBID), len(FORBID)))

# ---- quoted numbers ---------------------------------------------------------------------------------------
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

# ---- splice ----------------------------------------------------------------------------------------------
post = pk.splice_before(pre, ANCHOR, payload)
i = pre.index(ANCHOR)
assert post == pre[:i] + payload + pre[i:]
pk.splice_report(pre, payload, post, ANCHOR)
assert payload.endswith(b'L.\r\n\r\n') and b'\n' not in payload.replace(b'\r\n', b'')

entry = open(FOLDER + '/bib_payload_r1.bib', 'rb').read().replace(b'\r\n', b'\n').replace(b'\n', b'\r\n')
assert pk.sha1(entry) == BIB_INS_SHA1
pk.check_bib_entry(entry, pk.bib_keys(bib))
bib_post = pk.append_bib(bib, entry)
print('BIB PRE  sha1 %s  %d B' % (pk.sha1(bib), len(bib)))
print('BIB INS  sha1 %s  %d B' % (pk.sha1(entry), len(entry)))
print('BIB POST sha1 %s  %d B' % (pk.sha1(bib_post), len(bib_post)))
assert bib_post == bib + b'\r\n' + entry

open(FOLDER + '/payload_r2_crlf.tex', 'wb').write(payload)
open(FOLDER + '/bib_payload_r2_crlf.bib', 'wb').write(entry)
open(FOLDER + '/appH-spliced-r2.tex', 'wb').write(post)
open(FOLDER + '/namcg-spliced-r2.bib', 'wb').write(bib_post)
print('written: payload_r2_crlf.tex, bib_payload_r2_crlf.bib, appH-spliced-r2.tex, namcg-spliced-r2.bib')
