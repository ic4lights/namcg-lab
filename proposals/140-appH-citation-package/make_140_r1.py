# Item 140 r1 generator: writes the five OLD/NEW pins and the bib insert, applies them to the live
# appH and bib (read-only), and writes the spliced POST files inside this proposal folder only.
# Run: python proposals/140-appH-citation-package/make_140_r1.py
import hashlib, os, re, glob, random, sys
D = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(D, '..', '..'))
APPH = os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex')
BIB = os.path.join(ROOT, 'bib', 'namcg.bib')
PRE_SHA = '90412cc2ab5863e3d59267b835f9e3d24930c237'
BIB_PRE_SHA = '144d0d9b36aa1737a0dd84af5510c4c3ce602294'
sha = lambda b: hashlib.sha1(b).hexdigest()

PAIRS = [
 # s1  Kuriki-Numata attribution: citation and the degree of freedom at which the real case applies
 (r"the real-graph presentation calculus of Kuriki and Numata specialised to this rank-one law;",
  r"the real-graph presentation calculus of Kuriki and Numata~\cite{KurikiNumata2010} specialised to this rank-one law, in which each slot term is \(s^{2}g_i/2\) times a noncentral chi-square variable with two degrees of freedom and noncentrality \(2c_i\);"),
 # s2  HCIZ citation
 (r"equals the Harish--Chandra/Itzykson--Zuber integral $2\det",
  r"equals the Harish--Chandra/Itzykson--Zuber integral~\cite{HarishChandra1957,ItzyksonZuber1980} $2\det"),
 # s3  process language replaced by the exact Laplace-transform argument and the DH citation
 (r": this is the type-A$_{2}$ case of the Duistermaat--Heckman--Kostant density formula, whose proof in the literature we have not independently verified.",
  r", and exactly: on the cone \(t_{1}>t_{2}>0\) the \(w\)-term of \(\widehat{\rho}\) has Laplace transform \(\varepsilon(w)\,e^{t_{1}\lambda_{w(1)}+t_{2}\lambda_{w(2)}}/\allowbreak\bigl(Z\,\Delta(t)\bigr)\), so the transform of \(\widehat{\rho}\) is \(\det\bigl(e^{t_{i}\lambda_{j}}\bigr)/\bigl(Z\,\Delta(t)\bigr)\), and uniqueness of the Laplace transform yields the density formula from the integral, with \(Z=\tfrac{1}{2}\Delta(\lambda)\) at every ordered spectrum. This is the type-A\(_{2}\) case of the Duistermaat--Heckman density formula~\cite{DuistermaatHeckman1982,Heckman1982}."),
 # s4  bare-text math in the paragraph title
 (r"\emph{Exact conditional diagonal law at D=3.}",
  r"\emph{Exact conditional diagonal law at \(D=3\).}"),
 # s5  bare-text math in the closer of the same paragraph (closer wording otherwise untouched)
 (r"these exact D=3 numbers",
  r"these exact \(D=3\) numbers"),
]
BIBENTRIES = [
 ('KurikiNumata2010', [
  '@article{KurikiNumata2010,',
  '  author  = {Kuriki, Satoshi and Numata, Yasuhide},',
  '  title   = {Graph Presentations for Moments of Noncentral {W}ishart Distributions and Their Applications},',
  '  journal = {Ann. Inst. Statist. Math.},',
  '  volume  = {62},',
  '  number  = {4},',
  '  pages   = {645--672},',
  '  year    = {2010},',
  '  doi     = {10.1007/s10463-010-0279-4},',
  '  eprint  = {0912.0577},',
  '  archivePrefix = {arXiv}',
  '}']),
 ('HarishChandra1957', [
  '@article{HarishChandra1957,',
  '  author  = {{Harish-Chandra}},',
  '  title   = {Differential Operators on a Semisimple {L}ie Algebra},',
  '  journal = {Amer. J. Math.},',
  '  volume  = {79},',
  '  number  = {1},',
  '  pages   = {87--120},',
  '  year    = {1957},',
  '  doi     = {10.2307/2372387}',
  '}']),
 ('ItzyksonZuber1980', [
  '@article{ItzyksonZuber1980,',
  '  author  = {Itzykson, C. and Zuber, J.-B.},',
  '  title   = {The Planar Approximation. {II}},',
  '  journal = {J. Math. Phys.},',
  '  volume  = {21},',
  '  number  = {3},',
  '  pages   = {411--421},',
  '  year    = {1980},',
  '  doi     = {10.1063/1.524438}',
  '}']),
 ('DuistermaatHeckman1982', [
  '@article{DuistermaatHeckman1982,',
  '  author  = {Duistermaat, J. J. and Heckman, G. J.},',
  '  title   = {On the Variation in the Cohomology of the Symplectic Form of the Reduced Phase Space},',
  '  journal = {Invent. Math.},',
  '  volume  = {69},',
  '  number  = {2},',
  '  pages   = {259--268},',
  '  year    = {1982},',
  '  doi     = {10.1007/BF01399506}',
  '}']),
 ('Heckman1982', [
  '@article{Heckman1982,',
  '  author  = {Heckman, G. J.},',
  '  title   = {Projections of Orbits and Asymptotic Behavior of Multiplicities for Compact Connected {L}ie Groups},',
  '  journal = {Invent. Math.},',
  '  volume  = {67},',
  '  number  = {2},',
  '  pages   = {333--356},',
  '  year    = {1982},',
  '  doi     = {10.1007/BF01393821}',
  '}']),
]
BIBINSERT = b'\r\n'.join(('\r\n'.join(L) + '\r\n').encode('ascii') for _, L in BIBENTRIES)

# ---- hygiene guards with injected positive controls ----
WS = re.compile(rb'[ \t]\r?\n'); WS_EOF = re.compile(rb'[ \t]$')
def ws_bad(b): return bool(WS.search(b)) or bool(WS_EOF.search(b))
def nonascii(b): return any(x > 127 for x in b)
def ctrl(b): return any((x < 32 and x not in (10, 13)) or x == 127 for x in b)
def bare_lf(b): return bool(re.search(rb'(?<!\r)\n', b))
def bom(b): return b.startswith(b'\xef\xbb\xbf')
controls = [('ws CRLF', ws_bad(b'x \r\n')), ('ws LF tab', ws_bad(b'x\t\n')), ('ws EOF', ws_bad(b'x ')),
            ('ws clean', not ws_bad(b'x\r\ny')), ('ascii fires', nonascii('\u2014'.encode())), ('ascii clean', not nonascii(b'abc')),
            ('ctrl fires', ctrl(b'a\x07')), ('ctrl clean', not ctrl(b'a\r\n')), ('bare LF fires', bare_lf(b'a\nb')),
            ('bare LF clean', not bare_lf(b'a\r\nb')), ('BOM fires', bom(b'\xef\xbb\xbfx')), ('BOM clean', not bom(b'x'))]
for name, r in controls: print('guard self-test', name, 'OK' if r else 'FAILED'); assert r

def bib_guards(e, keys_pre):
    bad = []
    if nonascii(e): bad.append('bib-non-ascii')
    if bare_lf(e): bad.append('bib-bare-lf')
    if WS.search(e): bad.append('bib-trailing-ws')
    if not e.endswith(b'}\r\n'): bad.append('bib-end')
    if bom(e): bad.append('bib-bom')
    ks = re.findall(rb'@\w+\{([^,\s]+),', e)
    if len(ks) != len(set(ks)) or any(k in keys_pre for k in ks) or len(ks) != len(BIBENTRIES): bad.append('bib-key')
    if e.count(b'{') != e.count(b'}'): bad.append('bib-brace')
    return bad

if __name__ == '__main__':
    for k, (o, n) in enumerate(PAIRS, 1):
        for tag, s in (('old', o), ('new', n)):
            with open(os.path.join(D, f's{k}-{tag}.txt'), 'wb') as f: f.write(s.encode('ascii'))
    open(os.path.join(D, 'bib-insert-r1.bib'), 'wb').write(BIBINSERT)
    pre = open(APPH, 'rb').read(); bib = open(BIB, 'rb').read()
    print('PRE appH', sha(pre), len(pre)); assert sha(pre) == PRE_SHA
    print('PRE bib ', sha(bib), len(bib)); assert sha(bib) == BIB_PRE_SHA
    assert not bom(pre) and not bom(bib) and bib.endswith(b'}\r\n') and not bare_lf(bib)
    pins = []
    for k in range(1, len(PAIRS) + 1):
        o = open(os.path.join(D, f's{k}-old.txt'), 'rb').read(); n = open(os.path.join(D, f's{k}-new.txt'), 'rb').read()
        pins.append((o, n)); print(f's{k} old {sha(o)} {len(o)} B | new {sha(n)} {len(n)} B | delta {len(n)-len(o)}')
        for x in (o, n): assert not ws_bad(x) and not nonascii(x) and not ctrl(x) and b'\n' not in x and b'\r' not in x and not bom(x), k
    chap = {p: open(p, 'rb').read() for p in glob.glob(os.path.join(ROOT, 'chapters', '**', '*.tex'), recursive=True)}
    spans = []
    for k, (o, n) in enumerate(pins, 1):
        cA, cC, cN = pre.count(o), sum(v.count(o) for v in chap.values()), pre.count(n)
        i = pre.index(o); ln = pre[:i].count(b'\n') + 1
        print(f's{k} OLD count appH {cA} chapters {cC} | NEW count in PRE {cN} | PRE line {ln}')
        assert cA == 1 and cC == 1 and cN == 0
        spans.append((i, i + len(o), k))
    spans.sort()
    for (x0, x1, k), (y0, y1, j) in zip(spans, spans[1:]): assert x1 < y0, ('overlap', k, j)
    for j, (oj, nj) in enumerate(pins, 1):
        for k, (ok, nk) in enumerate(pins, 1): assert nj.count(ok) == 0, (j, k)
    cur = pre
    for k, (o, n) in enumerate(pins, 1):
        assert cur.count(o) == 1; cur = cur.replace(o, n, 1); print(f'after s{k}: {sha(cur)} {len(cur)} B')
    post = cur
    out, last = [], 0
    for x0, x1, k in spans: out += [pre[last:x0], pins[k-1][1]]; last = x1
    out.append(pre[last:]); assert b''.join(out) == post
    for p in [list(range(len(pins)))[::-1]] + [random.Random(s).sample(range(len(pins)), len(pins)) for s in range(200)]:
        cur = pre
        for k in p:
            o, n = pins[k]; assert cur.count(o) == 1; cur = cur.replace(o, n, 1)
        assert cur == post
    print('commutation: reverse + 200 random orders + direct splice identical')
    assert len(post) - len(pre) == sum(len(n) - len(o) for o, n in pins)
    for k, (o, n) in enumerate(pins, 1):
        # s1 OLD is not a substring of s1 NEW (NEW inserts the cite inside it)
        assert post.count(o) == 0 and post.count(n) == 1, k
    assert post.count(b'\n') == pre.count(b'\n') and post.count(b'\r\n') == pre.count(b'\r\n') and not bare_lf(post)
    assert not WS.search(post) and not bom(post)
    pl, ql = pre.split(b'\r\n'), post.split(b'\r\n')
    changed = [i + 1 for i, (x, y) in enumerate(zip(pl, ql)) if x != y]
    print('changed lines', changed); assert len(changed) == 2
    for i in changed: assert not nonascii(ql[i-1]) and not ctrl(ql[i-1])
    print('nonascii bytes PRE', sum(x > 127 for x in pre), 'POST', sum(x > 127 for x in post))
    for kw in [b'Status:', b'CRITICAL PATH', b'PROGRAMME CONDITIONAL', b'remains OPEN', b'remain open', b'close nothing', b'closes nothing', b'\\label{', b'\\ref{', b'\\cite{', b'not independently verified']:
        x, y = pre.count(kw), post.count(kw); print(f'count {kw.decode()!r}: PRE {x} POST {y}')
        if kw == b'\\cite{': assert y == x + 3
        elif kw == b'not independently verified': assert y == x - 1
        else: assert x == y
    assert post.count(b'we have not independently verified') == 0
    # bib
    keys_pre = set(re.findall(rb'@\w+\{([^,\s]+),', bib))
    bb = bib_guards(BIBINSERT, keys_pre); print('bib guards:', 'CLEAN' if not bb else bb); assert not bb
    muts = {'bib-non-ascii': BIBINSERT.replace(b'Numata,', b'N\xc3\xbamata,', 1),
            'bib-bare-lf': BIBINSERT.replace(b'\r\n', b'\n', 1),
            'bib-trailing-ws': BIBINSERT.replace(b'{2010},\r\n', b'{2010}, \r\n', 1),
            'bib-end': BIBINSERT[:-2], 'bib-bom': b'\xef\xbb\xbf' + BIBINSERT,
            'bib-key': BIBINSERT.replace(b'{Heckman1982,', b'{InonuWigner1953,', 1),
            'bib-brace': BIBINSERT.replace(b'{62}', b'62}', 1)}
    for name, m in muts.items():
        r = name in bib_guards(m, keys_pre); print('bib positive control', name, 'FIRES' if r else 'SILENT'); assert r
    cites = set(re.findall(rb'\\cite\{([^}]*)\}', b''.join(n for _, n in pins)))
    used = set(k for c in cites for k in c.split(b','))
    newkeys = set(re.findall(rb'@\w+\{([^,\s]+),', BIBINSERT))
    print('cited keys', sorted(used)); assert used == newkeys
    bibpost = bib + b'\r\n' + BIBINSERT
    assert len(bibpost) == len(bib) + 2 + len(BIBINSERT) and not bare_lf(bibpost) and not WS.search(bibpost)
    open(os.path.join(D, 'appH-spliced-140-r1.tex'), 'wb').write(post)
    open(os.path.join(D, 'namcg-spliced-140-r1.bib'), 'wb').write(bibpost)
    # composition with item 139 (its pinned bib payload on disk), either order
    p139 = os.path.join(ROOT, 'proposals', '139-b-trrho-replica', 'bib-insert-r1.bib')
    if os.path.exists(p139):
        e139 = open(p139, 'rb').read()
        c1 = bib + b'\r\n' + e139 + b'\r\n' + BIBINSERT; c2 = bib + b'\r\n' + BIBINSERT + b'\r\n' + e139
        k139 = set(re.findall(rb'@\w+\{([^,\s]+),', e139)); assert not (k139 & newkeys)
        open(os.path.join(D, 'namcg-composed-139then140-r1.bib'), 'wb').write(c1)
        print('item 139 bib insert', sha(e139), len(e139), 'keys', sorted(k139))
        print('composed 139-then-140 bib', sha(c1), len(c1)); print('composed 140-then-139 bib', sha(c2), len(c2))
    print('bib insert', sha(BIBINSERT), len(BIBINSERT))
    print('BIB POST', sha(bibpost), len(bibpost))
    print('POST appH', sha(post), len(post), 'lines', post.count(b'\n'))
    print('ALL GENERATOR CHECKS PASS')
