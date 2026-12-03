# make_payload_r1.py -- item 161 round 1. Three-block REPLACE splice of the
# ordinal-84 attribution (live appH, sha1 1e40050c.../1,020,109 B); payload_kit
# guards with positive controls; join/escape/closer guards with injected controls;
# idempotent. Run from repo root:
#   python -I proposals/161-a-collar-slot-attribution-correction/make_payload_r1.py
import re
import sys
from collections import Counter

sys.path.insert(0, 'scripts')
import payload_kit as pk

BS = chr(92).encode()
CR = pk.CRLF
FOL = 'proposals/161-a-collar-slot-attribution-correction/'
PRE_SHA = '1e40050ce02b027607a2091635fb554b9b07656c'
PRE_LEN = 1020109

# ---------------------------------------------------------------- old literals (from live bytes L495-525)
oldA = CR.join([
    b'Fibrewise, the defect equation',
    b'\\(G_{n,j,\\lambda}^{\\dagger_c}\\psi=\\mu\\psi\\) with \\(\\mu=\\pm\\mathrm i\\) reduces under',
    b'\\(W_c\\) to the recorded fibre ODE with the label shift',
    b'\\(-\\mathrm i\\sigma\\mapsto\\tfrac c2-\\mathrm i\\sigma\\):',
])
oldB = CR.join([
    b'By the isometry, the squared fibre norm is',
    b'the recorded \\(x=\\mathrm e^{-2t}\\) integral with \\(\\lambda\\mapsto\\lambda-\\tfrac c2\\)',
    b'and \\(\\nu\\mapsto\\operatorname{Re}\\nu_c\\),',
])
oldC = CR.join([
    b'and for \\(p_c=n\\), i.e. \\(\\lambda=n+1+c/2\\), it',
    b'equals \\(1/\\operatorname{Re}\\nu_c\\) for every \\(c\\);',
])
OLDS = [('A', oldA), ('B', oldB), ('C', oldC)]

# ---------------------------------------------------------------- payload from LF source
src_all = open(FOL + 'payload_src_r1.tex', 'rb').read()
assert b'\r' not in src_all, 'payload source must be LF-only'
parts = {}
cur = None
for ln in src_all.split(b'\n'):
    if ln.startswith(b'@@BLOCK-'):
        cur = ln.split(b'-')[1].decode().rstrip('@')
        parts[cur] = []
        continue
    if cur is not None and ln:
        parts[cur].append(ln)
news = [(k, CR.join(parts[k])) for k in ('A', 'B', 'C')]
assert all(parts[k] for k in 'ABC'), 'empty payload block'
assert len(parts) == 3, 'marker count %d' % len(parts)
for k, nb in news:
    assert not any(l.endswith(b' ') or l.endswith(b'\t') for l in parts[k]), 'trailing ws in ' + k

def join_blocks(blocks):
    out = b''
    for i, (k, b_) in enumerate(blocks):
        out += (CR if i else b'') + b'@@SEP@@' + CR + b_ if i else b_
    return out

payload = join_blocks(news)  # CRLF, no leading/trailing blank lines
cfg = pk.GuardConfig(start=None, closer=None, cite_keys=None, ascii_only=True,
                     allow_new_labels=False, max_inline=53,
                     token_counts={rb'\nu_c': 2, rb'\nu_{\mathrm h}': 3,
                                   rb'\mu_c': 1, rb'\tfrac c2': 6, rb'\mapsto': 6},
                     extra_forbidden=[
                         (b'closer-in-payload', rb'do not close'),
                         (b'old-attribution-restated', rb'with the label shift'),
                         (b'status-word', rb'(?i)\b(?:open|critical|programme conditional|derived|complete|closed)\b'),
                     ])
cfg_blk = pk.GuardConfig(start=None, closer=None, cite_keys=None, ascii_only=True,
                         allow_new_labels=False, max_inline=53, token_counts=None,
                         extra_forbidden=cfg.extra_forbidden)
pk.check_payload(payload, cfg)   # kit guards + every kit positive control
for k, nb in news:
    bad = pk.guards(nb, cfg_blk)
    assert not bad, 'block %s guards: %r' % (k, bad)
    assert pk.escape_survival(b'\n'.join(parts[k]), nb) == {}, 'escape survival block ' + k

# ---------------------------------------------------------------- positive controls for extra_forbidden
mctrl_fired = []
for name, ins in [(b'closer-in-payload', b' do not close Problem~A. '),
                      (b'old-attribution-restated', b' with the label shift '),
                      (b'status-word', b' PROGRAMME CONDITIONAL ')]:
    mut = payload[:20] + ins + payload[20:]
    assert name in pk.guards(mut, cfg), 'MCTRL dead: ' + name
    assert name not in pk.guards(payload, cfg), 'false positive: ' + name
    mctrl_fired.append(name)
    print('MCTRL-FIRED %s' % name)

# ---------------------------------------------------------------- PRE, offsets, splice
pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA, length=PRE_LEN)
offs = {}
for k, ob in OLDS:
    n = pre.count(ob)
    assert n == 1, 'old %s count %d' % (k, n)
    offs[k] = (pre.index(ob), len(ob))
assert offs['A'][0] + len(oldA) < offs['B'][0] and offs['B'][0] + len(oldB) < offs['C'][0], 'block order'

post = pre
for (k, ob), (k2, nb) in zip(OLDS, news):
    assert k == k2
    post = pk.replace_once(post, ob, nb)

# ---------------------------------------------------------------- join / escape / closer guards
def cmds(b):
    return Counter(re.findall(rb'\\[A-Za-z]+', b))

def j1(pre_, post_):
    t1, t2 = pre_, post_
    for _, ob in OLDS:
        t1 = t1.replace(ob, b'<@>')
    for _, nb in news:
        t2 = t2.replace(nb, b'<@>')
    return t1 == t2

assert j1(pre, post), 'J1 outside-region byte identity failed'
inv_sent = b'The number \\(\\nu_c\\) is in general non-real'
i_inv = post.index(inv_sent)
bad_post = post[:i_inv] + b'X' + post[i_inv + 11:]
assert not j1(pre, bad_post), 'J1 control DEAD (invariant-byte mutation not caught)'
print('JCTRL-FIRED j1-invariant-byte')

for _, ob in OLDS:
    assert post.count(ob) == 0, 'old text survives'
for _, nb in news:
    assert post.count(nb) == 1 and pre.count(nb) == 0, 'new text count'
assert post.count(b'with the label shift') == 0, 'old attribution survives'
mut = post[:2000] + b' with the label shift ' + post[2000:]
assert mut.count(b'with the label shift') == 1, 'J2 control DEAD'
print('JCTRL-FIRED j2-attribution-return')

d_pre_post = cmds(post) - cmds(pre)
d_exp = Counter()
for (k, ob), (k2, nb) in zip(OLDS, news):
    d_exp += (cmds(nb) - cmds(ob))
assert d_pre_post == d_exp, 'backslash-command delta mismatch: %r vs %r' % (dict(d_pre_post), dict(d_exp))
mutc = cmds(post + b' \\rho') - cmds(pre)
assert mutc != d_exp, 'escape-delta control DEAD'
print('ECTRL-FIRED escape-delta-rho')

closer = b'do not close Problem~A.'
c0 = pre.count(closer)
assert c0 >= 1, 'closer missing in PRE'
assert post.count(closer) == c0, 'closer count changed %d->%d' % (c0, post.count(closer))
assert (post + closer).count(closer) == c0 + 1, 'closer control DEAD'
print('KCTRL-FIRED closer-count (%d unchanged)' % c0)

assert not re.search(rb'(?<!\r)\n', post), 'bare LF in spliced file'
mutlf = post[:500] + b'\n' + post[500:]
assert re.search(rb'(?<!\r)\n', mutlf), 'EOL control DEAD'
print('ECTRL-FIRED bare-lf')

# ---------------------------------------------------------------- idempotency + artifacts
src_all2 = open(FOL + 'payload_src_r1.tex', 'rb').read()
assert src_all2 == src_all, 'source changed'
payload2 = join_blocks([(k, CR.join(parts[k])) for k in 'ABC'])
assert payload == payload2
post2 = pre
for (k, ob), (k2, nb) in zip(OLDS, news):
    post2 = pk.replace_once(post2, ob, nb)
assert post == post2, 'splice not idempotent'

ins_art = b''
for k, nb in news:
    ins_art += b'@@BLOCK-' + k.encode() + b'@@' + CR + nb + CR
open(FOL + 'insert-r1.tex', 'wb').write(ins_art)
open(FOL + 'appH-spliced-r1.tex', 'wb').write(post)

# ---------------------------------------------------------------- report
print('PRE   sha1 %s  %d B' % (pk.sha1(pre), len(pre)))
for (k, ob), (k2, nb) in zip(OLDS, news):
    a, L = offs[k]
    print('BLOCK %s  pre off %d (count 1) line %d  old %d B sha %s  new %d B sha %s  post off %d'
          % (k, a, pk.line_of(pre, a), L, pk.sha1(ob)[:8], len(nb), pk.sha1(nb)[:8], post.index(nb)))
print('INS   net %+d B  (payload %d B sha %s)' % (len(post) - len(pre), len(payload), pk.sha1(payload)[:8]))
print('POST  sha1 %s  %d B' % (pk.sha1(post), len(post)))
assert len(post) == len(pre) + sum(len(nb) - len(ob) for (_, nb), (_, ob) in zip(news, OLDS))
print('IDEMPOTENT PASS')
print('GEN PASS (kit controls fired; MCTRL %d, JCTRL 2, ECTRL 1, KCTRL 1, ECTRL-LF 1)' % len(mctrl_fired))
