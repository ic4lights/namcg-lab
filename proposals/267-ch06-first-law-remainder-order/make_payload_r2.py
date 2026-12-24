"""Item 267 r2 generator (run from the repo root).

python proposals/267-ch06-first-law-remainder-order/make_payload_r2.py [--write-edits]
Derives edits_r2.txt from edits_r1.txt by applying exactly the three corrected snippets of review-r1.md
(E4/F2, E4/F1, E10/F1), checks edits_r2.txt on disk equals that derivation, then splices ch06/ch07/appB.
Writes <file>-spliced-r2.tex into the proposal folder and prints PRE / INS / POST / guard / control lines.
"""

import hashlib
import os
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk  # noqa: E402

HERE = 'proposals/267-ch06-first-law-remainder-order'
R1_POST = {
    'chapters/ch06-entanglement-equilibrium.tex': ('063d762f8f9bab724e96ee8ad867506a3e8fc7ba', 22561),
    'chapters/ch07-massless-tensor.tex': ('55eb989d6d0ad59006190f87c7e8c711aa785bef', 20684),
    'chapters/appB-modular.tex': ('0ad481d1d81b5f1c42b09a370c33728f50986423', 8887),
}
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




# ---- r2: derive edits_r2.txt from edits_r1.txt + the review's corrected snippets ----
review = open(os.path.join(HERE, 'review-r1.md'), 'rb').read().decode('utf-8')
assert '\r' not in review
cs = review.split('## Corrected snippet', 1)[1]
snips = re.findall(r'```latex\n(.*?)\n```', cs, re.S)
assert len(snips) == 3, len(snips)
S_F2, S_F1a, S_F1b = snips
# r1 wording each snippet replaces (quoted as boundaries in review-r1.md / edits_r1.txt)
OLD_F2 = ('Orders in \\(\\ell\\) in~\\eqref{eq:HD-boost}, \\eqref{eq:first-law}\n'
          'and~\\eqref{eq:first-law-zero} are absolute at fixed variation, as\n'
          'in~\\eqref{eq:vol-exp}.')
OLD_F1a = ('form, and~\\eqref{eq:first-law} is the conjecture recorded in\n'
           'Section~\\ref{sec:ch6-role}.')
OLD_F1b = ('  for non-conformal matter in Section~\\ref{sec:ch6-first-law}, the\n'
           '  difference')
# the review quotes the F1 boundaries verbatim
assert '`form, and~\\eqref{eq:first-law} is the conjecture recorded in` / `Section~\\ref{sec:ch6-role}.`' in review
assert '`for non-conformal matter in Section~\\ref{sec:ch6-first-law}, the` / `difference`' in review
assert S_F1a.startswith(OLD_F1a.split('\n')[0] + '\n' + OLD_F1a.split('\n')[1])
e1 = open(os.path.join(HERE, 'edits_r1.txt'), 'rb').read().decode('utf-8')
assert '\r' not in e1
e2 = e1
for old, new in ((OLD_F2, S_F2), (OLD_F1a, S_F1a), (OLD_F1b, S_F1b)):
    assert e2.count(old) == 1, ('r1 wording count', e2.count(old), old[:40])
    assert e2.count(new) == 0
    e2 = e2.replace(old, new)
    assert e2.count(new) == 1
    print('snippet applied: %r... (old %d B -> new %d B)' % (new[:32], len(old), len(new)))
if '--write-edits' in sys.argv:
    open(os.path.join(HERE, 'edits_r2.txt'), 'wb').write(e2.encode('utf-8'))
disk = open(os.path.join(HERE, 'edits_r2.txt'), 'rb').read().decode('utf-8')
assert disk == e2, 'edits_r2.txt differs from the derivation'
for s in snips:
    assert disk.count(s) == 1, 'snippet not present exactly once in edits_r2.txt'
print('snippet presence: 3/3 review snippets found exactly once in edits_r2.txt')
# only edits 4 and 10 differ from r1
b1, b2 = parse(e1), parse(disk)
changed = [k for k, (x, y) in enumerate(zip(b1, b2), 1) if x != y]
print('edits changed r1->r2: %s' % changed)
assert changed == [4, 10]
assert all(x[0] == y[0] and x[1] == y[1] for x, y in zip(b1, b2)), 'OLD/FILE must be unchanged'

src_text = open(os.path.join(HERE, 'edits_r2.txt'), 'rb').read().decode('utf-8')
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
    out = os.path.join(HERE, os.path.basename(f).replace('.tex', '-spliced-r2.tex'))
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

# ---- r2 controls: r1-only wording absent from POST, present in the r1 spliced files (teeth) ----
R1_ONLY = [
    ('chapters/ch06-entanglement-equilibrium.tex', OLD_F2),
    ('chapters/ch06-entanglement-equilibrium.tex',
     OLD_F1a + '\n\nAssumption~\\ref{ass:EE} now reads'),
    ('chapters/ch07-massless-tensor.tex', OLD_F1b),
]
for f, w in R1_ONLY:
    wb = crlf(w)
    r1b = open(os.path.join(HERE, os.path.basename(f).replace('.tex', '-spliced.tex')), 'rb').read()
    assert pk.sha1(r1b) == R1_POST[f][0]
    present_r1 = r1b.count(wb)
    absent_r2 = post[f].count(wb)
    print('r1-only wording %r: r1 POST %d, r2 POST %d' % (w[:36], present_r1, absent_r2))
    print('CTRL-%s r1-wording-teeth' % ('FIRED' if present_r1 == 1 else 'DEAD'))
    assert present_r1 == 1 and absent_r2 == 0
for s in snips:
    f = 'chapters/ch07-massless-tensor.tex' if s is S_F1b else 'chapters/ch06-entanglement-equilibrium.tex'
    assert post[f].count(crlf(s)) == 1
print('review snippets present once in r2 POST: 3/3')
# appB untouched by r2: identical to r1 POST
assert (pk.sha1(post['chapters/appB-modular.tex']), len(post['chapters/appB-modular.tex'])) == R1_POST['chapters/appB-modular.tex']
print('appB r2 POST == r1 POST: yes')
print('GENERATOR R2 OK')
