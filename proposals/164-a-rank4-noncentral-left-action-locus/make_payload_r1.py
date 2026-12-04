# make_payload_r1.py -- item 164 round 1. Single-paragraph INSERT splice into
# Problem A of the live appH (sha1 610b8f2531e33742ccd661f98bb4c741e0fc44a5 /
# 1,028,906 B): the incompatibility-locus paragraph is inserted immediately
# before the "Missing step." paragraph of sec:status-A. payload_kit guards with
# positive controls; join/escape/closer/reference guards with injected
# controls; idempotent. Run from repo root:
#   python -I proposals/164-a-rank4-noncentral-left-action-locus/make_payload_r1.py
import re
import sys
from collections import Counter

sys.path.insert(0, 'scripts')
import payload_kit as pk

BS = chr(92).encode()  # single backslash byte, built to avoid escape drift
CR = pk.CRLF
FOL = 'proposals/164-a-rank4-noncentral-left-action-locus/'
PRE_SHA = '610b8f2531e33742ccd661f98bb4c741e0fc44a5'
PRE_LEN = 1028906
ANCHOR = b'\\paragraph{Missing step.}\r\nAn error-controlled identification of the algebraic inclusion generated'
CLOSER = b'close nothing in Problem~A.'
TOK_CLOSER = rb'close nothing in Problem~A'
TOK_A = BS + b'mathcal A'  # pattern bytes for the \mathcal A definition token
USED_LABELS = [b'eq:dict-again', b'eq:Dmu-Phi', b'eq:dictionary', b'eq:Smicro',
               b'eq:gauge-eom', b'ass:dictionary', b'def:matrix-coords', b'sec:status-D']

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

cfg = pk.GuardConfig(start=None, closer=None, cite_keys=None, ascii_only=True,
                     allow_new_labels=False, max_inline=53, labels=pk.chapter_labels(),
                     token_counts={TOK_CLOSER: 1, TOK_A: 2},
                     extra_forbidden=[
                         (b'status-word', rb'(?i)\b(?:open|critical|programme conditional|derived|complete|closed)\b'),
                         (b'closure-claim', rb'(?i)closes Problem'),
                         (b'solved-claim', rb'(?i)\bresolves Problem'),
                         (b'invariant-do-not-close', rb'do not close Problem'),
                     ])
pk.check_payload(payload, cfg)                      # kit guards + kit controls
bad = pk.guards(block, cfg)
assert not bad, 'block guards: %r' % bad
assert pk.escape_survival(b'\n'.join(lines), block) == {}, 'escape survival failed'

# ---------------------------------------------------------------- reference targets exist in PRE
for lab in USED_LABELS:
    assert lab in cfg.labels or b'\\label{' + lab + b'}' in open('chapters/appH-microscopic-proofs.tex', 'rb').read() \
        or any(b'\\label{' + lab + b'}' in open('chapters/' + f, 'rb').read() for f in ('ch03-matrix-action.tex', 'ch17-agenda.tex')), \
        'label missing: %s' % lab
for lab in re.findall(rb'\\(?:ref|eqref)\{([^}]*)\}', payload):
    assert lab in cfg.labels, 'unresolved reference target: %s' % lab
print('RCTRL %d reference targets all defined in the manuscript' % len(set(USED_LABELS)))

# ---------------------------------------------------------------- positive controls
# kit appends token-count and label flag names as str, extra_forbidden names
# verbatim; check both types so the control cannot pass vacuously.
for name, ins in [(b'status-word', b' PROGRAMME CONDITIONAL '),
                  (b'closure-claim', b' closes Problem X '),
                  (b'solved-claim', b' resolves Problem X '),
                  (b'invariant-do-not-close', b' do not close Problem X '),
                  (b'token-count:close nothing in Problem~A', b' close nothing in Problem~A. '),
                  (b'token-count:' + TOK_A, b' ' + TOK_A + b' ')]:
    hit = lambda g, n=name: n in g or n.decode('latin-1') in g
    mut = payload[:20] + ins + payload[20:]
    assert hit(pk.guards(mut, cfg)), 'MCTRL dead: %s' % (name,)
    assert not hit(pk.guards(payload, cfg)), 'false positive: ' + name.decode('latin-1')
    print('MCTRL-FIRED %s' % name.decode('latin-1'))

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
bad_post = post.replace(payload, payload.replace(b'locus', b'locusX'))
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
assert c0 == 0, 'pre closer count %d' % c0
assert post.count(CLOSER) == 1, 'closer count changed %d->%d' % (c0, post.count(CLOSER))
assert (post + CLOSER).count(CLOSER) == 2, 'closer control DEAD'
print('KCTRL-FIRED closer-count (%d->1)' % c0)

for tok in (b'do not close Problem~A.', b'Status: OPEN', b'CRITICAL PATH', b'PROGRAMME CONDITIONAL'):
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
print('GEN PASS (kit controls fired; MCTRL 6, JCTRL 1, ECTRL 2, KCTRL 1, BCTRL 1, IVCTRL 5)')
