# -*- coding: utf-8 -*-
"""Generator for proposal 216 round 2 (insert-only paragraph in the Problem B section; review-r1 M1, M2, m1 applied).

Same anchor and splice as make216_r1.py: inserts payload_src_r2.tex directly after the item-215 paragraph, before the
unique two-line anchor "paragraph{Nearest published statements ...}" + "The nearest published analogues compute
entanglement".  Pins PRE, loads payload_src_r2.tex (LF), runs the kit guards with positive controls, backslash-survival
guards (TeX bytes only via bytes([92]); '@' stands for a TeX backslash in this file), replaced-wording guards with a
positive control, splices by the kit, recomputes POST by slicing, writes appH-spliced-r2.tex and splice-r2.txt.
Run: python proposals/216-b-connection-rdm-pbreaking/make216_r2.py   (first run writes pins_r2.txt, second verifies)
"""
import contextlib, hashlib, io, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

_buf = io.StringIO()
with contextlib.redirect_stdout(_buf):
    pk.selftest()
SELFTEST_LINE = _buf.getvalue().strip().splitlines()[-1]
print(SELFTEST_LINE)

BS = bytes([92]); CRLF = bytes([13, 10])
T = lambda s: s.encode('ascii').replace(b'@', BS)
REL = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1, PRE_LEN = '6568bdcf5f51afcecc49497d348196b3a91af7e6', 1309428
HEADING = T('@paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}')
ANCHOR = HEADING + CRLF + b'The nearest published analogues compute entanglement'
CLOSER = b'Problem~B remains open and PROGRAMME CONDITIONAL.'
PINS_FILE = os.path.join(HERE, 'pins_r2.txt')
if os.path.exists(PINS_FILE) and os.environ.get('REPIN') != '1':
    kv = dict(l.split('=', 1) for l in open(PINS_FILE).read().split())
    SRC_SHA1, SRC_LEN = kv['SRC_SHA1'], int(kv['SRC_LEN'])
    INS_SHA1, INS_LEN, INS_CRLF = kv['INS_SHA1'], int(kv['INS_LEN']), int(kv['INS_CRLF'])
else:
    INS_SHA1 = None

pre = pk.read(REL, sha1=PRE_SHA1, length=PRE_LEN)
print('PRE    sha1 %s  %d B' % (pk.sha1(pre), len(pre)))
assert pre.count(ANCHOR) == 1 and pre.count(HEADING) == 1
i = pre.index(ANCHOR)
assert pre[i - 4:i] == CRLF + CRLF
assert pre[:i].endswith(T('or derive Assumption~@ref{ass:EE}. ') + CLOSER + CRLF + CRLF), 'anchor not after item 215'
H215 = T('@paragraph{The first-order logarithmic @(@Sigma@)-functional along mixed-component directions')
assert pre[max(0, i - 12000):i].count(H215) == 1, 'item-215 paragraph not directly before'
print('GUARD  two-line anchor unique at PRE line %d, directly after the item-215 paragraph' % pk.line_of(pre, i))

raw = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()
assert b'\r' not in raw and all(x < 128 for x in raw) and not raw.startswith(bytes([0xEF, 0xBB, 0xBF]))
assert b'@' not in raw
payload = pk.to_crlf_payload(raw)
ind = raw.rstrip(b'\n').replace(b'\n', CRLF) + CRLF + CRLF
assert ind == payload, 'independent CRLF re-derivation disagrees with the kit'
if INS_SHA1 is None:
    with open(PINS_FILE, 'w') as fh:
        fh.write('SRC_SHA1=%s\nSRC_LEN=%d\nINS_SHA1=%s\nINS_LEN=%d\nINS_CRLF=%d\n' % (
            hashlib.sha1(raw).hexdigest(), len(raw), pk.sha1(payload), len(payload), payload.count(CRLF)))
    print('PINS written to pins_r2.txt; re-run to verify against them'); sys.exit(0)
assert hashlib.sha1(raw).hexdigest() == SRC_SHA1 and len(raw) == SRC_LEN, 'source pin mismatch'
assert pk.sha1(payload) == INS_SHA1 and len(payload) == INS_LEN and payload.count(CRLF) == INS_CRLF, 'INS pin mismatch'
print('PAYLOAD source %d B (sha1 %s) -> CRLF INS %d B (sha1 %s), CRLF=%d' % (len(raw), SRC_SHA1, len(payload), INS_SHA1, INS_CRLF))
print('GUARD  independent CRLF re-derivation matches the kit payload')

diff = pk.escape_survival(raw, payload)
assert not diff, diff
bad = payload.replace(BS + b'rho', bytes([13]) + b'ho', 1)
assert pk.escape_survival(raw, bad), 'escape-survival guard vacuous'
bad2 = payload.replace(BS + b'bar', bytes([8]) + b'ar', 1)
assert pk.escape_survival(raw, bad2), 'escape-survival guard vacuous (bar)'
bad3 = payload.replace(BS + b'epsilon', bytes([27]) + b'psilon', 1)
assert pk.escape_survival(raw, bad3), 'escape-survival guard vacuous (epsilon)'
bad4 = payload.replace(BS + b'to0', bytes([9]) + b'o0', 1)
assert pk.escape_survival(raw, bad4), 'escape-survival guard vacuous (to)'
print('GUARD  escape survival identical; CTRL fires on rho -> CR, bar -> 0x08, epsilon -> 0x1b, to -> TAB')
COUNTS = {b'rho': 14, b'bar': 2, b'epsilon': 14, b'ell': 14, b'Theta': 5, b'mathsf': 4, b'partial': 6, b'delta': 9,
          b'Sigma': 8, b'pi': 13, b'Phi': 5, b'LUV': 2, b'ref': 3, b'frac': 1, b'tfrac': 2, b'circ': 1, b'ln': 3,
          b'to': 1}
for cmd in (b'rho', b'bar', b'varpi', b'epsilon', b'ell', b'Theta', b'operatorname', b'mathsf', b'mathrm', b'frac',
            b'tfrac', b'ref', b'neq', b'partial', b'delta', b'omega', b'Sigma', b'sigma', b'emph', b'int', b'Delta',
            b'perp', b'pi', b'ln', b'ge', b'qquad', b'paragraph', b'alpha', b'gamma', b'lambda', b'mu', b'nu', b'Phi',
            b'bigl', b'bigr', b'text', b'circ', b'LUV', b'to'):
    n = len(re.findall(re.escape(BS + cmd) + rb'(?![A-Za-z])', raw))
    assert n > 0 and len(re.findall(re.escape(BS + cmd) + rb'(?![A-Za-z])', payload)) == n, (cmd, n)
    if cmd in COUNTS:
        assert n == COUNTS[cmd], (cmd, n, COUNTS[cmd])
assert raw.count(BS) == 440 and raw.count(BS + b"'") == 1
for ch in (9, 7, 8, 11, 12, 13, 27):
    assert bytes([ch]) not in raw.replace(b'\n', b''), 'control byte %d in source' % ch
print('GUARD  backslash counts preserved for 39 commands (total 440, accent 1); pinned counts %s; no control bytes'
      % ', '.join('%s=%d' % (k.decode(), v) for k, v in COUNTS.items()))

PINS = [
    (T('@paragraph{The reduced density matrix along directions that break the reflection of the slice'), 'heading'),
    (T('with the reflection @(P@) of the chart and the matrix index and the fibre identified across the slice'), 'pairing'),
    (T('@ell_n[@text{doubled data}]=@ell_n[c_{++}]+@ell_n[@epsilon@,c_{--}],@qquad @ell_n[c]=@ell_n[c_{++}]'), 'identity'),
    (b'the mean of those of the two states', 'mean'),
    (b'at every order in the cutoff, including the logarithmic and finite terms', 'all-orders'),
    (b'these include directions that break the reflection', 'P-breaking'),
    (T('r^2A=-@frac1{2b}@int_0^{r^2}'), 'witness'),
    (T('@(@Delta_@perp@delta@omega_{34}=2@partial_3v@)'), 'Y-density'),
    (b'the first of the two hypotheses of the preceding paragraph is therefore derived for the bosonic sectors', 'H1-derived-bosonic'),
    (b'with the second, which is unchanged', 'H2-kept'),
    (T('the preceding paragraph at @(n_D=0@), and of their bosonic part for @(n_D>0@),'), 'M2-nD'),
    (T('the replicas built on the doubled data of @(@rho_D@).'), 'm3-replicas'),
    (T('data from the constant block @(@bar@Theta@) to radial block backgrounds.'), 'm1-DtN'),
    (T('@(I=-1@) of the chart and the matrix index'), 'inversion'),
    (T('Assume that the part of @(@ell_n[@epsilon@,c_{--}]-n@,@ell_1[@epsilon@,c_{--}]@) that does not stay bounded'), 'L-normalised'),
    (T('a sum of terms @(s^{(d-2)/2}@) for @(d<2@) and a term in @(@ln s@) for @(d=2@), each times'), 'L-log'),
    (b'this is a locality assumption analogous to the second hypothesis of the preceding paragraph, here for coefficients that jump across the slice', 'locality-m2'),
    (T('only odd @(d@) survive'), 'parity'),
    (T('The combination @(@ell_n[@epsilon@,c_{--}]-n@,@ell_1[@epsilon@,c_{--}]@) therefore has no term of order @(@LUV^2@) and no logarithmic term'), 'no-log'),
    (T("the first-order R@'enyi data of @(@rho_D@) at these two orders"), 'Renyi'),
    (T('among them one of order @(@LUV@), are allowed by this argument and not computed, and the finite term is not constrained'), 'odd-terms'),
    (b'the Dirac part of the functionals keeps the first hypothesis', 'Dirac'),
    (b'the first identity fails when the background breaks', 'lattice-controls'),
    (b'They do not treat the reflection of the chart alone', 'scope'),
    (b'They do not establish fixed-volume stationarity of the tensor block', 'no-stationarity'),
    (CLOSER, 'closer'),
]
for needle, label in PINS:
    assert payload.count(needle) == 1, (label, payload.count(needle))
    assert (payload + b' ' + needle).count(needle) == 2
print('GUARD  content pins present exactly once (%d): %s' % (len(PINS), ', '.join(l for _, l in PINS)))

# replaced r1 wording (review-r1 M1, m2, M2, m3, m1 and downstream D1, D2) must be absent
REPLACED = [
    (T('Assume that the expansion of @(@ell_n[@epsilon@,c_{--}]@)'), 'M1 unnormalised L'),
    (T('is a sum of terms @(s^{(d-2)/2}@) times integrals'), 'M1 no-log form'),
    (b'of the same kind as the second hypothesis', 'm2'),
    (b'response of the replica partition function of', 'm3'),
    (T('@(@rho_D@) itself along a rotation-invariant direction'), 'm3 itself'),
    (b'is therefore derived, at every order in the cutoff', 'M2 unrestricted headline'),
    (T('there at order @(@LUV^2@) about constant'), 'm1 order'),
    (b'to radial block backgrounds and to every order in the cutoff', 'm1 every order'),
    (b'The difference therefore has no term', 'D1'),
    (T('the first-order data of @(@rho_D@) at these two orders'), 'D2'),
]
for needle, label in REPLACED:
    assert payload.count(needle) == 0, label
r1 = pk.to_crlf_payload(open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read())
fired = [label for needle, label in REPLACED if r1.count(needle) == 1]
assert len(fired) == len(REPLACED), ('replaced-wording CTRL incomplete', fired)
print('GUARD  replaced r1 wording absent (%d); CTRL: each guard fires on the r1 payload' % len(REPLACED))

OVERCLAIM = [b'is derived from the matrix', b'stationarity is derived', b'Problem~B is closed', b'closes Problem',
             b'supplies the required', b'derives Assumption', b'is the area term', b'is stationary', b'proves that',
             b'emergent metric is', b'selects the replica', b'is the reduced density matrix of the connection sector',
             b'for every content', b'H1', b'H2', b'derived at (N_s', b'Dirac sectors is derived']
for tok in OVERCLAIM:
    assert payload.count(tok) == 0, tok
_c = payload.replace(b'Directions with', b'Directions with H1 removed; this proves that', 1)
assert any(_c.count(t) for t in OVERCLAIM), 'overclaim guard vacuous'
print('GUARD  overclaim/process tokens absent (%d); CTRL fires on an injected "proves that"' % len(OVERCLAIM))
assert payload.count(BS + b'label{') == 0 and payload.count(BS + b'cite') == 0 and b'Status:' not in payload
for tok in (b'Priority:', b'Completion:', b'CRITICAL PATH', b'DERIVED', b'CLOSED'):
    assert payload.count(tok) == 0, tok
assert payload.count(b'PROGRAMME CONDITIONAL') == 1
print('GUARD  no label, cite, Status:, Priority:, Completion:, CRITICAL PATH, DERIVED, CLOSED; PROGRAMME CONDITIONAL only in the closer')

cfg = pk.GuardConfig(closer=CLOSER + CRLF + CRLF, closer_token=b'Problem~B remains open', labels=pk.chapter_labels(),
                     token_counts={BS + b'rho': 14, BS + b'epsilon': 14})
bg = pk.guards(payload, cfg)
assert not bg, bg
print('GUARD  kit payload guards: all pass (%d labels checked)' % len(cfg.labels))
bad_pay = payload.replace(b'They do not establish', BS + b'ref{ass:no-such-label} They do not establish', 1)
assert 'label:ass:no-such-label' in pk.guards(bad_pay, cfg), 'label guard vacuous'
print('CTRL   label guard fires on an undefined reference')
for lab in (b'ass:dictionary', b'ass:emergent-op', b'ass:EE'):
    assert payload.count(BS + b'ref{' + lab + b'}') == 1 and lab in cfg.labels
print('GUARD  refs ass:dictionary, ass:emergent-op, ass:EE each once and defined')
pk.check_payload(payload, cfg)

for badpre, msg in ((pre + ANCHOR, 'anchor-uniqueness'), (pre[:i - 2] + pre[i:], 'blank-line-join')):
    try:
        pk.splice_before(badpre, ANCHOR, payload); raise RuntimeError(msg + ' control did not fire')
    except AssertionError:
        print('CTRL   %s control fires' % msg)
assert pre.count(payload) == 0
post = pk.splice_before(pre, ANCHOR, payload)
assert len(post) - len(pre) == len(payload) and post.count(ANCHOR) == 1
j = post.index(payload)
assert post[:j] + post[j + len(payload):] == pre, 'not insert-only'
assert post == pre[:i] + payload + pre[i:], 'POST differs from the slicing recomputation'
assert pre.count(CLOSER) == 13 and post.count(CLOSER) == 14
print('POST   sha1 %s  %d B  (PRE + %d B); insert-only by slicing; B closer 13 -> 14' % (pk.sha1(post), len(post), len(payload)))
try:
    pk.splice_before(post, ANCHOR, payload); raise RuntimeError('idempotence control did not fire')
except AssertionError:
    print('CTRL   idempotence control fires on a second splice')
out = os.path.join(HERE, 'appH-spliced-r2.tex')
open(out, 'wb').write(post)
assert pk.sha1(open(out, 'rb').read()) == pk.sha1(post)
lines = pk.splice_report(pre, payload, post, ANCHOR)
lines += ['payload_src_r2.tex LF source: sha1 %s, %d B, CRLF 0' % (SRC_SHA1, SRC_LEN),
          'INS (CRLF + trailing blank CRLF): sha1 %s, %d B, CRLF %d' % (INS_SHA1, INS_LEN, INS_CRLF),
          'byte delta POST-PRE = %d = len(INS)' % (len(post) - len(pre)),
          'anchor: TWO-LINE "paragraph{Nearest published statements ...}" + "The nearest published analogues compute entanglement"; directly after the item-215 paragraph',
          'payload POST lines %d-%d' % (pk.line_of(post, j), pk.line_of(post, j + len(payload)) - 1),
          'kit selftest: %s' % SELFTEST_LINE,
          'kit guards CLEAN; generator CTRLs: escape-survival (rho, bar, epsilon, to), replaced-wording (10, on r1), overclaim, label, anchor-uniqueness, blank-line-join, idempotence']
open(os.path.join(HERE, 'splice-r2.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')
print('report -> splice-r2.txt; spliced -> appH-spliced-r2.tex')
