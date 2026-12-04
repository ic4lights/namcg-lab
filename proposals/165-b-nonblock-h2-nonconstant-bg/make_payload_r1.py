# make_payload_r1.py -- item 165 round 1. Single-paragraph INSERT splice into
# Problem B of the live appH (sha1 c43583c5243602236c80800b0b2267ba0fcdbd4f /
# 1,033,328 B): the nonconstant-background first-order Sigma-data paragraph is
# inserted immediately before the "Nearest published statements" paragraph.
# payload_kit guards with positive controls; join/escape/closer/invariant
# guards with injected controls; idempotent. Run from repo root:
#   python -I proposals/165-b-nonblock-h2-nonconstant-bg/make_payload_r1.py
import re
import sys
from collections import Counter

sys.path.insert(0, 'scripts')
import payload_kit as pk

BS = chr(92).encode()  # single backslash byte, built to avoid escape drift
CR = pk.CRLF
FOL = 'proposals/165-b-nonblock-h2-nonconstant-bg/'
PRE_SHA = 'c43583c5243602236c80800b0b2267ba0fcdbd4f'
PRE_LEN = 1033328
ANCHOR = b'\\paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}\r\n'
CLOSER = b'Problem~B remains open and PROGRAMME CONDITIONAL.'
CLOSER_PRE_COUNT = 9  # appH-wide count before this paragraph; 10 after
TITLE = b'\\paragraph{First-order \\(\\Sigma\\)-data of the connection-sector insertion about radial nonconstant backgrounds (conditional; not closure).}'
IV_TOKENS = (b'Status: OPEN', b'CRITICAL PATH', b'close nothing in Problem~B.')

# ---------------------------------------------------------------- payload from LF source
src_all = open(FOL + 'payload_src_r1.tex', 'rb').read()
assert b'\r' not in src_all, 'payload source must be LF-only'
lines = []
cur = None
for ln in src_all.split(b'\n'):
    if ln.startswith(b'@@BLOCK-'):
        assert cur is None, 'two blocks in single-block payload'
        cur = ln
        continue
    if cur is not None and ln:
        assert not ln.startswith(b'@@'), 'stray marker'
        assert not ln.endswith(b' ') and not ln.endswith(b'\t'), 'trailing ws'
        lines.append(ln)
assert cur is not None and len(lines) > 2, 'payload block missing/short'
block = CR.join(lines)
payload = block + CR + CR          # paragraph + blank line before ANCHOR
assert ANCHOR not in payload, 'payload contains splice bytes'
assert payload.count(CLOSER) == 1, 'payload closer count'
assert payload.count(TITLE) == 1, 'payload title count'

# kit hygiene over the FULL payload (status words are excluded from cfg because
# the scoped status sentence legitimately contains them; a separate guard on
# payload-minus-closer covers them, with its own injected controls below).
cfg = pk.GuardConfig(start=None, closer=None, cite_keys=None, ascii_only=True,
                     allow_new_labels=False, max_inline=53, labels=pk.chapter_labels(),
                     token_counts={CLOSER: 1, TITLE: 1, BS + b'paragraph': 1},
                     extra_forbidden=[
                         (b'closure-claim', rb'(?i)closes Problem'),
                         (b'solved-claim', rb'(?i)\bresolves Problem'),
                         (b'invariant-do-not-close', rb'do not close Problem'),
                         (b'close-nothing-forB', rb'close nothing for Problem~B'),
                     ])
pk.check_payload(payload, cfg)                      # kit guards + kit controls
bad = pk.guards(block, cfg)
assert not bad, 'block guards: %r' % bad
assert pk.escape_survival(b'\n'.join(lines), block) == {}, 'escape survival failed'

cfg_status = pk.GuardConfig(start=None, closer=None, cite_keys=None, ascii_only=True,
                            allow_new_labels=False, max_inline=53, labels=pk.chapter_labels(),
                            token_counts={}, extra_forbidden=[
                                (b'status-word', rb'(?i)\b(?:open|critical|programme conditional|derived|complete|closed|solved)\b'),
                            ])
assert not pk.guards(block.replace(CLOSER, b''), cfg_status), 'status words outside the closer'

# ---------------------------------------------------------------- positive controls
for name, ins in [(b'closure-claim', b' closes Problem X '),
                  (b'solved-claim', b' resolves Problem X '),
                  (b'invariant-do-not-close', b' do not close Problem X '),
                  (b'close-nothing-forB', b' close nothing for Problem~B. '),
                  (b'token-count:' + CLOSER, b' ' + CLOSER + b' '),
                  (b'token-count:' + TITLE, b' ' + TITLE + b' ')]:
    hit = lambda g, n=name: n in g or n.decode('latin-1') in g
    k = payload.index(CR) + 1  # splice at line-2 start: cuts no pinned token
    mut = payload[:k] + ins + payload[k:]
    assert hit(pk.guards(mut, cfg)), 'MCTRL dead: %s' % (name,)
    assert not hit(pk.guards(payload, cfg)), 'false positive: ' + name.decode('latin-1')
    print('MCTRL-FIRED %s' % name.decode('latin-1'))
for ins in (b' PROGRAMME CONDITIONAL ', b' CRITICAL PATH ', b' derived datum '):
    mblk = block.replace(CLOSER, b'', 1)
    ks = mblk.index(CR) + 1
    mut = mblk[:ks] + ins + mblk[ks:]
    g = pk.guards(mut, cfg_status)
    assert any(str(x).startswith('status-word') or 'status-word' in str(x) for x in g), \
        'SCTRL dead: %r' % ins
    assert not pk.guards(mblk, cfg_status), 'status-word false positive'
    print('SCTRL-FIRED status-word on payload-minus-closer for %r' % ins)

# ---------------------------------------------------------------- PRE, anchor, splice
pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA, length=PRE_LEN)
assert pre.count(ANCHOR) == 1, 'anchor count %d' % pre.count(ANCHOR)
i = pre.index(ANCHOR)
assert pre[i - 4:i] == CR + CR, 'anchor not preceded by blank line'
assert pre.count(TITLE) == 0, 'paragraph title already present'
off = i
post = pre[:i] + payload + pre[i:]

# ---------------------------------------------------------------- join / escape / closer guards
def cmds(b):
    return Counter(re.findall(rb'\\[A-Za-z]+', b))


assert post.replace(payload, b'') == pre, 'J1 outside-region byte identity failed'
bad_post = post.replace(payload, payload.replace(b'radial', b'radialX'))
assert bad_post.replace(payload, b'') != pre, 'J1 control DEAD (payload-byte mutation not caught)'
print('JCTRL-FIRED j1-payload-byte')

assert post.count(payload) == 1 and pre.count(payload) == 0, 'payload count'
assert post.count(ANCHOR) == 1, 'anchor count changed'
join_sig = CR + CR + payload[:40]
assert pre.count(join_sig) == 0 and post.count(join_sig) == 1, 'join signature'
assert (post.replace(payload, b'')).count(join_sig) == 0, 'BCTRL control DEAD'
print('BCTRL-FIRED blank-line-join')

d_pre_post = cmds(post) - cmds(pre)
assert d_pre_post == cmds(payload), 'backslash-command delta mismatch: %r vs %r' % (
    dict(d_pre_post), dict(cmds(payload)))
mutc = cmds(post + b' ' + BS + b'rho') - cmds(pre)
assert mutc != cmds(payload), 'escape-delta control DEAD'
print('ECTRL-FIRED escape-delta-rho')

c0 = pre.count(CLOSER)
assert c0 == CLOSER_PRE_COUNT, 'pre closer count %d != %d' % (c0, CLOSER_PRE_COUNT)
assert post.count(CLOSER) == CLOSER_PRE_COUNT + 1, 'closer count changed %d->%d' % (
    c0, post.count(CLOSER))
assert (post + CLOSER).count(CLOSER) == CLOSER_PRE_COUNT + 2, 'closer control DEAD'
print('KCTRL-FIRED closer-count (%d->%d)' % (c0, post.count(CLOSER)))
assert pre.count(b'close nothing for Problem~B.') == 0
assert post.count(b'close nothing for Problem~B.') == 0, 'forbidden closer phrase appeared'
print('KCTRL-FIRED forB-closer-stays-0')

for tok in IV_TOKENS:
    n0 = pre.count(tok)
    n1 = post.count(tok)
    assert n0 == n1, 'invariant string %r changed %d->%d' % (tok, n0, n1)
    print('IVCTRL invariant %r count %d unchanged' % (tok, n1))
mut = post[:500] + b'CRITICAL PATH' + post[500:]
assert mut.count(b'CRITICAL PATH') != pre.count(b'CRITICAL PATH'), 'IVCTRL control DEAD'
print('IVCTRL-FIRED invariant-detector-alive')

assert not re.search(rb'(?<!\r)\n', post), 'bare LF in spliced file'
mutlf = post[:500] + b'\n' + post[500:]
assert re.search(rb'(?<!\r)\n', mutlf), 'EOL control DEAD'
print('ECTRL-FIRED bare-lf')

# ---------------------------------------------------------------- idempotency + artifacts
src_all2 = open(FOL + 'payload_src_r1.tex', 'rb').read()
assert src_all2 == src_all, 'source changed'
lines2 = [ln for ln in src_all2.split(b'\n') if ln and not ln.startswith(b'@@')]
payload2 = CR.join(lines2) + CR + CR
assert payload == payload2, 'payload not reproducible'
post2 = pre[:off] + payload2 + pre[off:]
assert post == post2, 'splice not idempotent'

ins_art = b'@@BLOCK-A@@' + CR + block + CR
open(FOL + 'insert-r1.tex', 'wb').write(ins_art)
open(FOL + 'appH-spliced-r1.tex', 'wb').write(post)

# ---------------------------------------------------------------- report
print('PRE   sha1 %s  %d B' % (pk.sha1(pre), len(pre)))
print('BLOCK A  insert off %d line %d  payload %d B sha %s  post off %d'
      % (off, pk.line_of(pre, off), len(payload), pk.sha1(payload)[:8], post.index(payload)))
print('INS   net %+d B  (block %d B sha %s)'
      % (len(post) - len(pre), len(block), pk.sha1(block)[:8]))
print('POST  sha1 %s  %d B' % (pk.sha1(post), len(post)))
assert len(post) == len(pre) + len(payload)
print('IDEMPOTENT PASS')
print('GEN PASS (kit controls fired; MCTRL 6, SCTRL 3, JCTRL 1, ECTRL 2, KCTRL 2, BCTRL 1, IVCTRL 4)')
