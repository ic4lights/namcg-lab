"""Item 268 r2 generator (run from the repo root).

python proposals/268-ch07-deltaA-G-normalisation/make_payload_r2.py
Applies the 8 replace-once edits of edits_r2.txt to chapters/ch07-massless-tensor.tex (PRE pinned, live
re-hash), runs the kit guards + positive controls on every NEW fragment, an html-entity guard and a
backslash-survival guard (each with its own positive control), recomputes POST independently, and writes
ch07-massless-tensor-spliced-r1.tex into the proposal folder.
"""
import os
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk  # noqa: E402

HERE = 'proposals/268-ch07-deltaA-G-normalisation'
F = 'chapters/ch07-massless-tensor.tex'
PRE_PIN = ('95524cc09f1e3ccd825f20e5e24a48c77030f3f2', 20739)
NEW_LABELS = {b'eq:Top-norm'}
HTML_ENTITY = rb'&(?:amp|lt|gt|quot|apos|nbsp|#\d+|#x[0-9A-Fa-f]+);'
N_EDITS = 8


def parse(src):
    return [(m.group(1), m.group(2), m.group(3)) for m in
            re.finditer(r'@@@ FILE (\S+)\n@@@ OLD\n(.*?)\n@@@ NEW\n(.*?)\n@@@ END', src, re.S)]


def crlf(s):
    b = s.encode('utf-8')
    assert b'\r' not in b
    return b.replace(b'\n', b'\r\n')


src_text = open(os.path.join(HERE, 'edits_r2.txt'), 'rb').read().decode('utf-8')
assert '\r' not in src_text
blocks = parse(src_text)
assert len(blocks) == N_EDITS and src_text.count('@@@ FILE') == N_EDITS, len(blocks)
assert all(b[0] == F for b in blocks)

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
out = os.path.join(HERE, 'ch07-massless-tensor-spliced-r2.tex')
open(out, 'wb').write(post)
print('INS  delta %+d B' % delta)
print('POST %s sha1 %s %d B' % (F, pk.sha1(post), len(post)))

alltex = b''
for dp, _, fs in os.walk('chapters'):
    for fn in fs:
        if fn.endswith('.tex'):
            p = os.path.join(dp, fn).replace('\\', '/')
            alltex += post if p == F else open(p, 'rb').read()
for lab in NEW_LABELS | {b'eq:deltaA-G', b'eq:mass-identity', b'thm:mT'}:
    n = alltex.count(b'\\label{' + lab + b'}')
    print('label %s defined %d time(s)' % (lab.decode(), n))
    assert n == 1
for lab in re.findall(rb'\\(?:ref|eqref)\{([^}]*)\}', post):
    assert alltex.count(b'\\label{' + lab + b'}') == 1, lab
print('all refs in POST resolve to a unique label')
print('GENERATOR OK')
