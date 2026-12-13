# -*- coding: utf-8 -*-
"""Page-shift diagnostic: PRE vs POST page index of anchor text and of the final pages."""
import contextlib, io, os, re, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk
REL = 'chapters/appH-microscopic-proofs.tex'
pre = pk.read(REL, sha1='1ef012cd604c93d2ace131e1ed60128f3cc11e93', length=1210202)
post = open(os.path.join(HERE, 'appH-spliced-r2.tex'), 'rb').read()
assert pk.sha1(post) == '6a4d48aff7348091e7a65ffe78fa9bcea3193837'
KEYS = ['Lie-theoretic structure', 'An error-controlled identification of the algebraic',
        'Bibliography', 'References']
PAGES = {}
for tag, data in (('pre', pre), ('post', post)):
    s = tempfile.mkdtemp(prefix='diag202' + tag + '_')
    with contextlib.redirect_stdout(io.StringIO()):
        ok, lines = pk.compile_cert(s, {REL: data}, fail_pt=2.0, tag='d' + tag, keep=True)
    txt = subprocess.run(['pdftotext', '-enc', 'UTF-8', os.path.join(s, 'd' + tag + '-src', 'namcg-book7.pdf'), '-'],
                         capture_output=True).stdout.decode('utf-8', 'replace')
    pages = [re.sub(r'\s+', ' ', p) for p in txt.split('\f')]
    blank = [i + 1 for i, p in enumerate(pages) if not p.strip()]
    out = {k: [i + 1 for i, p in enumerate(pages) if k in p][-3:] for k in KEYS}
    print(tag, 'ok', ok, 'pages', len(pages) - 1, 'blank pages', len(blank), 'last blanks', blank[-4:])
    for k, v in out.items():
        print('  %-50s %s' % (k[:50], v))
    PAGES[tag] = pages
    shutil.rmtree(s, ignore_errors=True)
# offset map: for each PRE page, the POST page whose text starts identically (first 80 chars)
P, Q = PAGES['pre'], PAGES['post']
idx = {}
for j, q in enumerate(Q):
    idx.setdefault(q.strip()[:80], j)
last = None
for i, p in enumerate(P):
    k = p.strip()[:80]
    off = (idx[k] - i) if k in idx else None
    if off != last:
        print('PRE page %d -> offset %s  [%s]' % (i + 1, off, k[:40].encode('ascii', 'replace').decode()))
        last = off
for tag in ('pre', 'post'):
    print(tag, [(i + 1, len(PAGES[tag][i])) for i in range(517, 526)])
