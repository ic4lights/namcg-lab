# make_payload_r1.py -- item 163 round 1. Single-paragraph INSERT splice into
# Problem B of the live appH (sha1 f41cc84b2bb41ebe5c2c2197f125f63cc0f31fb4 /
# 1,025,680 B), placed after the paragraph on locality of the coupling and the
# Gauss-law edge sector and before the "Nearest published statements"
# paragraph. payload_kit guards with positive controls; join/escape/closer
# guards with injected controls; idempotent. Run from repo root:
#   python -I proposals/163-b-edge-log-order-coefficient/make_payload_r1.py
import re
import sys
from collections import Counter

sys.path.insert(0, 'scripts')
import payload_kit as pk

BS = chr(92).encode()
CR = pk.CRLF
FOL = 'proposals/163-b-edge-log-order-coefficient/'
PRE_SHA = 'f41cc84b2bb41ebe5c2c2197f125f63cc0f31fb4'
PRE_LEN = 1025680
ANCHOR = b'\\paragraph{Nearest published statements'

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
assert cur is not None and len(lines) > 5, 'payload block missing/short'
block = CR.join(lines)
payload = block + CR + CR          # paragraph + blank line before ANCHOR
assert ANCHOR not in payload, 'payload contains splice bytes'

cfg = pk.GuardConfig(start=None, closer=None, cite_keys=None, ascii_only=True,
                     allow_new_labels=False, max_inline=53,
                     token_counts={rb'\LUV': 1, rb'Gauss-law edge sector': 1},
                     extra_forbidden=[
                         (b'status-word', rb'(?i)\b(?:open|critical|programme conditional|derived|complete|closed)\b'),
                         (b'closure-claim', rb'(?i)closes Problem'),
                         (b'solved-claim', rb'(?i)\bresolves Problem'),
                     ])
pk.check_payload(payload, cfg)                      # kit guards + kit controls
bad = pk.guards(block, cfg)
assert not bad, 'block guards: %r' % bad
assert pk.escape_survival(b'\n'.join(lines), block) == {}, 'escape survival failed'

# ---------------------------------------------------------------- positive controls for extra_forbidden
for name, ins in [(b'status-word', b' PROGRAMME CONDITIONAL '),
                  (b'closure-claim', b' closes Problem X '),
                  (b'solved-claim', b' resolves Problem X '),
                  ('token-count:Gauss-law edge sector', b' Gauss-law edge sector ')]:
    mut = payload[:20] + ins + payload[20:]
    assert name in pk.guards(mut, cfg), 'MCTRL dead: %s' % (name,)
    assert name not in pk.guards(payload, cfg), 'false positive: ' + name
    print('MCTRL-FIRED %s' % name)

# ---------------------------------------------------------------- PRE, anchor, splice
pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA, length=PRE_LEN)
assert pre.count(ANCHOR) == 1, 'anchor count %d' % pre.count(ANCHOR)
i = pre.index(ANCHOR)
assert pre[i - 4:i] == CR + CR, 'anchor not preceded by blank line'
off = i
post = pre[:i] + payload + pre[i:]

# ---------------------------------------------------------------- join / escape / closer guards
def cmds(b):
    return Counter(re.findall(rb'\\[A-Za-z]+', b))

assert post.replace(payload, b'') == pre, 'J1 outside-region byte identity failed'
bad_post = post.replace(payload, payload.replace(b'rigid', b'rigidX'))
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
mutc = cmds(post + b' \\rho') - cmds(pre)
assert mutc != cmds(payload), 'escape-delta control DEAD'
print('ECTRL-FIRED escape-delta-rho')

closer = b'close nothing in Problem~B.'
c0 = pre.count(closer)
assert c0 == 0, 'pre closer count %d' % c0
assert post.count(closer) == 1, 'closer count changed %d->%d' % (c0, post.count(closer))
assert (post + closer).count(closer) == 2, 'closer control DEAD'
print('KCTRL-FIRED closer-count (%d->1)' % c0)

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
print('GEN PASS (kit controls fired; MCTRL 4, JCTRL 1, ECTRL 2, KCTRL 1, BCTRL 1)')
