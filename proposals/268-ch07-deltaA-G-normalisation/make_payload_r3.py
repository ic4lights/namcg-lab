"""Item 268 r3 generator (run from the repo root).

python proposals/268-ch07-deltaA-G-normalisation/make_payload_r3.py
r3 = r2 + E9. Applies the 8 replace-once edits E1-E8 of edits_r3.txt to chapters/ch07-massless-tensor.tex
and E9 to chapters/ch06-entanglement-equilibrium.tex (both PREs pinned, live re-hash). Checks: E1-E8 bytes
equal to edits_r2.txt; E4/E5/E7 equal to the review-r1 snippets; E9 OLD/NEW equal to the review-r2
"Corrected snippet" fences (extracted from review-r2.md). Kit guards + positive controls on every NEW
fragment, html-entity and backslash-survival guards with their own controls, independent POST per file.
Writes ch07-massless-tensor-spliced-r3.tex and ch06-entanglement-equilibrium-spliced-r3.tex.
"""
import os
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk  # noqa: E402

HERE = 'proposals/268-ch07-deltaA-G-normalisation'
F = 'chapters/ch07-massless-tensor.tex'
F6 = 'chapters/ch06-entanglement-equilibrium.tex'
PRE_PIN = ('95524cc09f1e3ccd825f20e5e24a48c77030f3f2', 20739)
PRE6_PIN = ('54ae3e868f0e306d37d03c777919cbb486857435', 22842)
POST_EXPECT = {F: ('e7f71f3156641e3b8f7573992653303fc8915962', 23116),
               F6: ('d56f4bf75de4cf42c4ac94b77ee205cf2f5f679d', 23022)}
NEW_LABELS = {b'eq:Top-norm'}
HTML_ENTITY = rb'&(?:amp|lt|gt|quot|apos|nbsp|#\d+|#x[0-9A-Fa-f]+);'
N_EDITS = 9


def parse(src):
    return [(m.group(1), m.group(2), m.group(3)) for m in
            re.finditer(r'@@@ FILE (\S+)\n@@@ OLD\n(.*?)\n@@@ NEW\n(.*?)\n@@@ END', src, re.S)]


def crlf(s):
    b = s.encode('utf-8')
    assert b'\r' not in b
    return b.replace(b'\n', b'\r\n')


src_text = open(os.path.join(HERE, 'edits_r3.txt'), 'rb').read().decode('utf-8')
assert '\r' not in src_text
allblocks = parse(src_text)
assert len(allblocks) == N_EDITS and src_text.count('@@@ FILE') == N_EDITS, len(allblocks)
blocks, e9 = allblocks[:8], allblocks[8]
assert all(b[0] == F for b in blocks) and e9[0] == F6
r2blocks = parse(open(os.path.join(HERE, 'edits_r2.txt'), 'rb').read().decode('utf-8'))
assert r2blocks == blocks
print('E1-E8 identical to edits_r2.txt: OK')

# review-r2 snippet extraction: E9 OLD and NEW must equal the review's two ```latex fences byte for byte
rv2 = re.findall(r'```latex\n(.*?)\n```', open(os.path.join(HERE, 'review-r2.md'), 'rb').read().decode('utf-8'), re.S)
assert len(rv2) == 2, len(rv2)
for nm, a, b in (('OLD', e9[1], rv2[0]), ('NEW', e9[2], rv2[1])):
    print('review-r2 snippet E9 %s verbatim: %s' % (nm, 'OK' if a == b else 'MISMATCH'))
    assert a == b
mut = rv2[1].replace('together with an', 'together with a')
fired = mut != e9[2]
print('CTRL-%s review-r2-snippet-drift' % ('FIRED' if fired else 'DEAD'))
assert fired

# review-r1 snippet presence check: E4, E5, E7 NEW must equal the review's corrected snippets verbatim
rv = re.findall(r'```latex\n(.*?)\n```', open(os.path.join(HERE, 'review-r1.md'), 'rb').read().decode('utf-8'), re.S)
assert len(rv) == 3, len(rv)
for k, i in (('E4', 3), ('E5', 4), ('E7', 6)):
    ok = blocks[i][2] == rv[(3, 4, 6).index(i)]
    print('review snippet %s verbatim: %s' % (k, 'OK' if ok else 'MISMATCH'))
    assert ok
E7_OLD = ('\\(m_T^2 T_{\\mu\\nu}\\). The geometric side does not. Compatibility for\n'
          'arbitrary compactly supported \\(T_{\\mu\\nu}\\) forces \\(m_T^2=0\\).')
assert blocks[6][1] == E7_OLD
mut = rv[0].replace('in place of', 'instead of')  # control: a one-word drift in E4 must be detected
fired = ('in place of' in rv[0]) and (mut != blocks[3][2])
print('CTRL-%s review-snippet-drift' % ('FIRED' if fired else 'DEAD'))
assert fired

bib = open('bib/namcg.bib', 'rb').read()
keys = pk.bib_keys(bib)
assert b'Jacobson2016' in keys
labels = pk.chapter_labels() | NEW_LABELS
assert not (NEW_LABELS & pk.chapter_labels()), 'new label already defined'

pre = pk.read(F, sha1=PRE_PIN[0], length=PRE_PIN[1])       # live re-hash
print('PRE  %s sha1 %s %d B' % (F, PRE_PIN[0], PRE_PIN[1]))

post = pre
delta = 0
for k, (f, old, new) in enumerate(blocks, 1):
    ob, nb = crlf(old), crlf(new)
    frag = nb + b'\r\n'
    cfg = pk.GuardConfig(start=None, closer=None, closer_token=None, labels=labels, cite_keys=keys,
                         allow_new_labels=(b'\\label{' in nb), max_inline=90,
                         extra_forbidden=[('html-entity', HTML_ENTITY)])
    print('-- edit %d' % k)
    pk.check_payload(frag, cfg)
    mut = pk._inject(frag, b' &amp; ')
    fired = 'html-entity' in pk.guards(mut, cfg)
    print('CTRL-%s html-entity' % ('FIRED' if fired else 'DEAD'))
    assert fired
    diff = pk.escape_survival(new.encode('utf-8'), nb)
    print('escape-survival: ' + ('OK' if not diff else repr(diff)))
    assert not diff
    corrupt = re.sub(rb'\\(?=[A-Za-z])', b'', new.encode('utf-8'), count=1)
    fired = bool(pk.escape_survival(new.encode('utf-8'), crlf(corrupt.decode('utf-8'))))
    print('CTRL-%s escape-survival' % ('FIRED' if fired else 'DEAD'))
    assert fired
    assert pre.count(ob) == 1, 'edit %d: OLD occurs %d times in PRE' % (k, pre.count(ob))
    assert post.count(ob) == 1, 'edit %d: OLD occurs %d times in running text' % (k, post.count(ob))
    assert post.count(nb) == 0
    post = pk.replace_once(post, ob, nb)
    delta += len(nb) - len(ob)
    print('edit %d: OLD count 1; old %d B -> new %d B (delta %+d)' % (k, len(ob), len(nb), len(nb) - len(ob)))

# independent POST recomputation: str.replace on decoded text
t = pre.decode('utf-8')
for (_, old, new) in blocks:
    o, n = old.replace('\n', '\r\n'), new.replace('\n', '\r\n')
    assert t.count(o) == 1
    t = t.replace(o, n)
assert t.encode('utf-8') == post, 'independent POST mismatch'
assert len(post) == len(pre) + delta
assert re.search(rb'(?<!\r)\n', post) is None and re.search(rb'\r(?!\n)', post) is None
assert not post.startswith(b'\xef\xbb\xbf')

# content teeth: the printed wrong coefficient is gone; the corrected one is present exactly once
WRONG = crlf('  =\n  -\\int_{\\Sigma\\cap D}\n   \\mathrm{d}\\Sigma^\\mu\\,\\xi^\\nu\n   \\,\\mathcal{E}_{\\mu\\nu}[T]')
RIGHT = crlf('  =\n  \\frac{c}{16\\pi\\Geff}\n  \\int_{\\Sigma\\cap D}')
print('wrong eq:deltaA-G coefficient: PRE %d, POST %d' % (pre.count(WRONG), post.count(WRONG)))
print('CTRL-%s wrong-coefficient-teeth' % ('FIRED' if pre.count(WRONG) == 1 else 'DEAD'))
assert pre.count(WRONG) == 1 and post.count(WRONG) == 0 and post.count(RIGHT) == 1
for w in (b'imported from the geometry of small', b'borrows a geometric identity', b'Fix the sign\r\n'):
    assert pre.count(w) == 1 and post.count(w) == 0, w
print('stale phrases removed: 3/3 (present once in PRE, absent in POST)')

R1_ONLY = [b'displays \\(\\lambda=1\\)', b'are fixed by the geometry.\r\n',
           b'diamonds, and the normalisation~\\eqref{eq:Top-norm} of the\r\n          stress response.',
           b'terms add. The opposite sign', b'Compatibility for\r\narbitrary compactly',
           b'tensor block cannot sit in an entanglement-stationary condensate']
r1 = open(os.path.join(HERE, 'ch07-massless-tensor-spliced-r1.tex'), 'rb').read()
for w in R1_ONLY:
    in_r1 = r1.count(w) + (pre.count(w) if b'Compatibility' in w or b'cannot sit' in w else 0)
    print('r1-only/stale wording %r: control count %d (r1 or PRE), POST %d' % (w[:40], in_r1, post.count(w)))
    print('CTRL-%s r1-wording' % ('FIRED' if in_r1 >= 1 else 'DEAD'))
    assert in_r1 >= 1 and post.count(w) == 0
for w in (b'in place of the rule~\\eqref{eq:T-def}', b'Hypothesis~6 therefore replaces that rule',
          b'once\r\n\\(c\\) is given.', b'is the case \\(\\lambda=1\\)', b'posited in Theorem~\\ref{thm:mT}',
          b'normalised\r\n  by~\\eqref{eq:Top-norm} cannot sit'):
    assert post.count(w) == 1, w
print('r2 wording present once: 6/6')
assert (pk.sha1(post), len(post)) == POST_EXPECT[F]
assert post == open(os.path.join(HERE, 'ch07-massless-tensor-spliced-r2.tex'), 'rb').read()
out = os.path.join(HERE, 'ch07-massless-tensor-spliced-r3.tex')
open(out, 'wb').write(post)
print('INS  %s delta %+d B' % (F, delta))
print('POST %s sha1 %s %d B (byte-equal to spliced-r2)' % (F, pk.sha1(post), len(post)))

# ---- ch06 E9
pre6 = pk.read(F6, sha1=PRE6_PIN[0], length=PRE6_PIN[1])
print('PRE  %s sha1 %s %d B' % (F6, PRE6_PIN[0], PRE6_PIN[1]))
_, old, new = e9
ob, nb = crlf(old), crlf(new)
frag = nb + b'\r\n'
cfg = pk.GuardConfig(start=None, closer=None, closer_token=None, labels=labels, cite_keys=keys,
                     allow_new_labels=False, max_inline=90, extra_forbidden=[('html-entity', HTML_ENTITY)])
print('-- edit 9 (ch06)')
pk.check_payload(frag, cfg)
fired = 'html-entity' in pk.guards(pk._inject(frag, b' &amp; '), cfg)
print('CTRL-%s html-entity' % ('FIRED' if fired else 'DEAD'))
assert fired
diff = pk.escape_survival(new.encode('utf-8'), nb)
print('escape-survival: ' + ('OK' if not diff else repr(diff)))
assert not diff
corrupt = re.sub(rb'\\(?=[A-Za-z])', b'', new.encode('utf-8'), count=1)
fired = bool(pk.escape_survival(new.encode('utf-8'), crlf(corrupt.decode('utf-8'))))
print('CTRL-%s escape-survival' % ('FIRED' if fired else 'DEAD'))
assert fired
assert pre6.count(ob) == 1 and pre6.count(nb) == 0
post6 = pk.replace_once(pre6, ob, nb)
d6 = len(nb) - len(ob)
print('edit 9: OLD count 1; old %d B -> new %d B (delta %+d)' % (len(ob), len(nb), d6))
t6 = pre6.decode('utf-8')
i = t6.find(old.replace('\n', '\r\n'))
ind6 = (t6[:i] + new.replace('\n', '\r\n') + t6[i + len(old.replace('\n', '\r\n')):]).encode('utf-8')
assert ind6 == post6 and len(post6) == len(pre6) + d6, 'independent ch06 POST mismatch'
assert re.search(rb'(?<!\r)\n', post6) is None and re.search(rb'\r(?!\n)', post6) is None
assert not post6.startswith(b'\xef\xbb\xbf')
STALE6 = b'\\(m_T^2 T_{\\mu\\nu}\\). Compatibility of the'
print('stale ch06 bridge sentence: PRE %d, POST %d' % (pre6.count(STALE6), post6.count(STALE6)))
print('CTRL-%s ch06-stale-teeth' % ('FIRED' if pre6.count(STALE6) == 1 else 'DEAD'))
assert pre6.count(STALE6) == 1 and post6.count(STALE6) == 0
assert post6.count(b'posited\r\nin Theorem~\\ref{thm:mT}') == 1
assert max(len(l) for l in nb.split(b'\r\n')) <= 80
assert (pk.sha1(post6), len(post6)) == POST_EXPECT[F6]
open(os.path.join(HERE, 'ch06-entanglement-equilibrium-spliced-r3.tex'), 'wb').write(post6)
print('INS  %s delta %+d B' % (F6, d6))
print('POST %s sha1 %s %d B' % (F6, pk.sha1(post6), len(post6)))

alltex = b''
for dp, _, fs in os.walk('chapters'):
    for fn in fs:
        if fn.endswith('.tex'):
            p = os.path.join(dp, fn).replace('\\', '/')
            alltex += post if p == F else (post6 if p == F6 else open(p, 'rb').read())
for lab in NEW_LABELS | {b'eq:deltaA-G', b'eq:mass-identity', b'thm:mT'}:
    n = alltex.count(b'\\label{' + lab + b'}')
    print('label %s defined %d time(s)' % (lab.decode(), n))
    assert n == 1
for lab in re.findall(rb'\\(?:ref|eqref)\{([^}]*)\}', post + post6):
    assert alltex.count(b'\\label{' + lab + b'}') == 1, lab
print('all refs in both POSTs resolve to a unique label')
print('GENERATOR OK')
