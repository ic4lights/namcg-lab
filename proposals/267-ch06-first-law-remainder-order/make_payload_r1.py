"""Item 267 r1 generator: exact replace-once edits for ch06, ch07, appB (run from the repo root).

python proposals/267-ch06-first-law-remainder-order/make_payload_r1.py
Writes <file>-spliced.tex into the proposal folder and prints PRE / INS / POST / guard / control lines.
"""
import hashlib
import os
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk  # noqa: E402

HERE = 'proposals/267-ch06-first-law-remainder-order'
PRE_PINS = {
    'chapters/ch06-entanglement-equilibrium.tex': ('b16db838b69c2a9f1a163b7308db940ad5c42a3d', 20384),
    'chapters/ch07-massless-tensor.tex': ('70e4b582fa14882cfe4321b7791684ac94a2b48d', 20136),
    'chapters/appB-modular.tex': ('fcf75e5aa65e7f9661f4ab9b480fd8485a2eaf57', 8789),
}
NEW_LABELS = {b'eq:ball-moment'}
HTML_ENTITY = rb'&(?:amp|lt|gt|quot|apos|nbsp|#\d+|#x[0-9A-Fa-f]+);'


def parse(src):
    blocks = []
    for m in re.finditer(r'@@@ FILE (\S+)\n@@@ OLD\n(.*?)\n@@@ NEW\n(.*?)\n@@@ END', src, re.S):
        blocks.append((m.group(1), m.group(2), m.group(3)))
    return blocks


def crlf(s):
    b = s.encode('utf-8')
    assert b'\r' not in b
    return b.replace(b'\n', b'\r\n')


src_text = open(os.path.join(HERE, 'edits_r1.txt'), 'rb').read().decode('utf-8')
assert '\r' not in src_text
blocks = parse(src_text)
assert len(blocks) == 11, len(blocks)
assert src_text.count('@@@ FILE') == 11

bib = open('bib/namcg.bib', 'rb').read()
keys = pk.bib_keys(bib)
labels = pk.chapter_labels() | NEW_LABELS
assert not (NEW_LABELS & pk.chapter_labels()), 'new label already defined'

pre = {}
for f, (h, n) in PRE_PINS.items():
    pre[f] = pk.read(f, sha1=h, length=n)          # live re-hash
    print('PRE  %s sha1 %s %d B' % (f, h, n))

post = dict(pre)
ins_total = {f: 0 for f in pre}
for k, (f, old, new) in enumerate(blocks, 1):
    ob, nb = crlf(old), crlf(new)
    # guards on the new fragment (as a CRLF paragraph); the kit's controls must all fire
    frag = nb + b'\r\n'
    cfg = pk.GuardConfig(start=None, closer=None, closer_token=None, labels=labels, cite_keys=keys,
                         allow_new_labels=(b'\\label{' in nb), max_inline=90,
                         extra_forbidden=[('html-entity', HTML_ENTITY)])
    print('-- edit %d (%s)' % (k, f))
    pk.check_payload(frag, cfg)
    # own positive control for the extra guard
    mut = pk._inject(frag, b' &amp; ')
    fired = 'html-entity' in pk.guards(mut, cfg)
    print('CTRL-%s html-entity' % ('FIRED' if fired else 'DEAD'))
    assert fired
    # backslash survival source -> payload, with its own positive control
    diff = pk.escape_survival(new.encode('utf-8'), nb)
    print('escape-survival: ' + ('OK' if not diff else repr(diff)))
    assert not diff
    corrupt = re.sub(rb'\\(?=[A-Za-z])', b'', new.encode('utf-8'), count=1)  # eat one command backslash
    fired = bool(pk.escape_survival(new.encode('utf-8'), crlf(corrupt.decode('utf-8'))))
    print('CTRL-%s escape-survival' % ('FIRED' if fired else 'DEAD'))
    assert fired
    # replace once with count assertion
    assert post[f].count(ob) == 1, 'edit %d: old occurs %d times' % (k, post[f].count(ob))
    assert pre[f].count(ob) == 1
    post[f] = pk.replace_once(post[f], ob, nb)
    ins_total[f] += len(nb) - len(ob)
    print('edit %d: old %d B -> new %d B (delta %+d)' % (k, len(ob), len(nb), len(nb) - len(ob)))

# independent POST recomputation: plain str.replace on the decoded text, in file order
for f in pre:
    t = pre[f].decode('utf-8')
    for (g, old, new) in blocks:
        if g == f:
            o, n = old.replace('\n', '\r\n'), new.replace('\n', '\r\n')
            assert t.count(o) == 1
            t = t.replace(o, n)
    alt = t.encode('utf-8')
    assert alt == post[f], 'independent POST mismatch for ' + f
    assert len(post[f]) == len(pre[f]) + ins_total[f]
    assert re.search(rb'(?<!\r)\n', post[f]) is None and re.search(rb'\r(?!\n)', post[f]) is None
    assert not post[f].startswith(b'\xef\xbb\xbf')
    assert b'O(\\ell^3)' not in post[f], 'stale O(ell^3) left in ' + f
    out = os.path.join(HERE, os.path.basename(f).replace('.tex', '-spliced.tex'))
    open(out, 'wb').write(post[f])
    print('POST %s sha1 %s %d B (delta %+d)' % (f, pk.sha1(post[f]), len(post[f]), ins_total[f]))

# whole-tree label uniqueness after splice
alltex = b''
for dp, _, fs in os.walk('chapters'):
    for fn in fs:
        if fn.endswith('.tex'):
            p = os.path.join(dp, fn).replace('\\', '/')
            alltex += post.get(p, open(p, 'rb').read())
for lab in NEW_LABELS:
    n = alltex.count(b'\\label{' + lab + b'}')
    print('label %s defined %d time(s)' % (lab.decode(), n))
    assert n == 1
# no remaining additive O(ell^3) remainder anywhere in the three files
print('stale "O(\\ell^3)" in spliced files: %d' % sum(post[f].count(b'O(\\ell^3)') for f in post))
print('GENERATOR OK')
