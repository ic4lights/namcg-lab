#!/usr/bin/env python3
"""Package 290 r2 payload generator (batched corrections from the ordinal-202 scan). Run from the repository root:
    python proposals/290-batched-corrections-scan202/make_payload_r2.py
r2: H03/H04 and J01 dropped; H07 NEW replaced and K02-K04 added verbatim from review-r1.md (sha1-pinned; each snippet
asserted equal to its items_src_r2 OLD/NEW modulo whitespace, with a positive control); ch18 pinned.
Pins every PRE (seven chapter files and bib/namcg.bib), parses items_src_r2.tex (LF; OLD/NEW per item), converts
LF->CRLF, asserts each OLD occurs exactly once in PRE and in the running buffer, applies replace_once in source
order, runs the kit guards (with every positive control) on the concatenated NEW text, a backslash-survival guard,
a status-vocabulary guard and a ref-defined-once guard (each with its own positive control), appends the two
bib entries of bib-insert-r1.bib with the kit bib guards, and writes <file>-spliced-r2.tex / namcg-spliced-r2.bib
into this folder only.
"""
import os
import re
import sys
from collections import Counter

sys.path.insert(0, 'scripts')
import payload_kit as pk

HERE = 'proposals/290-batched-corrections-scan202'
PRE = {
    'chapters/appH-microscopic-proofs.tex': ('d3ac8458dd9bfa8831491e608778c5d07e89b030', 1631873),
    'chapters/ch12-hbev.tex': ('96572a2dcde0bdb5ffa70509feef5231c0c609b0', 16688),
    'chapters/ch02-preliminaries.tex': ('5656eaea0e323dbba378b1122c1d11d0772a66ad', 23781),
    'chapters/ch09-ultraviolet.tex': ('8a7de91b75c789be23fa38c35dbb29185ccf6216', 16637),
    'chapters/appE-rar-bridge.tex': ('27fc388e6a124af2c46dcb9dff20585b19e73397', 14068),
    'chapters/appJ-summary.tex': ('505a34f09c658e52121a2ec4636f471db4cef34f', 5814),
    'chapters/ch18-epilogue.tex': ('6f32f4a39a3b130e6522d702e934e6427beedb15', 4399),
}
REVIEW = ('review-r1.md', '4f1432e53c70faf8cdeec27a54c912820a41844d')
BIB = ('bib/namcg.bib', '9990907df1522911e2f183348a5952bd762ed188', 45613)
N_ITEMS = 14

src = open(os.path.join(HERE, 'items_src_r2.tex'), 'rb').read()
assert b'\r' not in src, 'item source must be LF'
items = []
for m in re.finditer(rb'@@@ (\S+) (\S+)\n<<<\n(.*?)\n===\n(.*?)\n>>>\n', src, re.S):
    items.append((m.group(1).decode(), m.group(2).decode(), m.group(3), m.group(4)))
assert src.count(b'@@@ ') == len(items) == N_ITEMS, len(items)
print('items parsed: %d' % len(items))
ids = [i for i, _, _, _ in items]
assert not {'H03', 'H04', 'J01'} & set(ids), ids
print('items: ' + ' '.join(ids))

# review pin and verbatim-snippet check (modulo whitespace), with positive control
rev = open(os.path.join(HERE, REVIEW[0]), 'rb').read()
assert pk.sha1(rev) == REVIEW[1], 'review-r1.md sha1 mismatch'
print('review pin: %s %s OK' % (REVIEW[0], REVIEW[1]))
sec = rev.split(b'## Corrected snippet')[1].split(b'## For the author')[0].replace(b'\r\n', b'\n')
fences = re.findall(rb'```\n(.*?)\n```', sec, re.S)
assert len(fences) == 8, len(fences)
ws = lambda b: re.sub(rb'\s+', b' ', b).strip()
byid = {i: (o, n) for i, _, o, n in items}
SNIP = ['H07', 'K02', 'K03', 'K04']
def snip_bad(byid):
    return [i for k, i in enumerate(SNIP) if (ws(byid[i][0]), ws(byid[i][1])) != (ws(fences[2 * k]), ws(fences[2 * k + 1]))]
bad = snip_bad(byid)
print('review snippets verbatim (mod whitespace) %s: %s' % (SNIP, 'CLEAN' if not bad else bad))
assert not bad
tamper = dict(byid); tamper['K03'] = (byid['K03'][0], byid['K03'][1].replace(b'conditional', b'consistent', 1))
fired = snip_bad(tamper) == ['K03']
print('CTRL-%s review-verbatim' % ('FIRED' if fired else 'DEAD'))
assert fired

crlf = lambda b: b.replace(b'\n', b'\r\n')
bufs = {p: pk.read(p, sha1=s, length=n) for p, (s, n) in PRE.items()}
pre = dict(bufs)
for iid, path, old, new in items:
    o, n = crlf(old), crlf(new)
    assert o != n, iid
    assert pre[path].count(o) == 1, '%s OLD occurs %d times in PRE' % (iid, pre[path].count(o))
    assert bufs[path].count(o) == 1, '%s OLD not unique in running buffer' % iid
    print('%s %s PRE-line %d  OLD %d B -> NEW %d B' % (iid, path.split('/')[1], pk.line_of(pre[path], pre[path].index(o)),
                                                     len(o), len(n)))
    bufs[path] = pk.replace_once(bufs[path], o, n)

# bibliography: two new entries appended (kit bib guards with positive controls)
bib_pre = pk.read(BIB[0], sha1=BIB[1], length=BIB[2])
keys_pre = pk.bib_keys(bib_pre)
ents = re.findall(rb'(@\w+\{.*?\n\}\n)', open(os.path.join(HERE, 'bib-insert-r1.bib'), 'rb').read().replace(b'\r\n', b'\n'), re.S)
assert len(ents) == 2, len(ents)
bib_post = bib_pre
for e in ents:
    e = crlf(e)
    pk.check_bib_entry(e, pk.bib_keys(bib_post))
    bib_post = pk.append_bib(bib_post, e)
new_keys = pk.bib_keys(bib_post) - keys_pre
print('new bib keys: %s' % sorted(k.decode() for k in new_keys))
assert new_keys == {b'Kontsevich2003formality', b'MorinelliNeebOlafsson2025Orthogonal'}

# kit guards on the concatenated NEW text (CRLF), with every positive control; cite keys = PRE keys + new keys
allnew = b'\r\n'.join(crlf(n) for _, _, _, n in items) + b'\r\n'
cfg = pk.GuardConfig(start=None, closer=None, closer_token=None, cite_keys=pk.bib_keys(bib_post))
pk.check_payload(allnew, cfg)

# backslash survival (source NEW vs CRLF NEW), with positive control
srcnew = b'\n'.join(n for _, _, _, n in items) + b'\n'
diff = pk.escape_survival(srcnew, allnew)
print('backslash-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
fired = bool(pk.escape_survival(srcnew, allnew.replace(b'\\mathrm', b'\rmathrm', 1)))
print('CTRL-%s backslash-survival' % ('FIRED' if fired else 'DEAD'))
assert fired

# per-file backslash survival on the spliced output: every command count changes only by the item deltas
for path in PRE:
    exp = Counter(re.findall(rb'\\[A-Za-z]+', pre[path]))
    for iid, p, o, n in items:
        if p == path:
            exp.subtract(Counter(re.findall(rb'\\[A-Za-z]+', o)))
            exp.update(Counter(re.findall(rb'\\[A-Za-z]+', n)))
    got = Counter(re.findall(rb'\\[A-Za-z]+', bufs[path]))
    assert +exp == +got, (path, (+exp) - (+got), (+got) - (+exp))
print('per-file command accounting: CLEAN')

# status vocabulary: per item, label tokens unchanged and no closure word introduced; positive controls
LABELS = [rb'\bOPEN\b', rb'\bCLOSED\b', rb'\bCLOSED CONDITIONALLY\b', rb'\bDERIVED\b', rb'\bCRITICAL PATH\b',
          rb'\bPROGRAMME[ -]CONDITIONAL\b', rb'\bOPTIONAL\b', rb'\bStatus:', rb'\bPriority:', rb'\bCompletion:']
CLOSERS = rb'\b(closed|closes|solved|settled|is complete|completes|resolved|now derived|discharges?)\b'
def vocab_bad(pairs):
    bad = []
    for iid, o, n in pairs:
        if any(len(re.findall(L, n)) != len(re.findall(L, o)) for L in LABELS):
            bad.append(iid)
        elif len(re.findall(CLOSERS, n, re.I)) > len(re.findall(CLOSERS, o, re.I)):
            bad.append(iid)
    return bad
pairs = [(iid, o, n) for iid, _, o, n in items]
bad = vocab_bad(pairs)
print('status-vocabulary: ' + ('CLEAN' if not bad else repr(bad)))
assert not bad
for name, o, n in [('label-added', b'a', b'Problem~A remains OPEN'), ('label-removed', b'Problem~B remains OPEN.', b'Problem~B remains.'),
                   ('closure-word', b'the step', b'the step is closed')]:
    fired = bool(vocab_bad([('X', o, n)]))
    print('CTRL-%s status-vocabulary(%s)' % ('FIRED' if fired else 'DEAD', name))
    assert fired

# every \ref/\eqref target in NEW defined exactly once in the PRE chapters
labs = Counter()
for f in os.listdir('chapters'):
    if f.endswith('.tex'):
        labs.update(re.findall(rb'\\label\{([^}]*)\}', open(os.path.join('chapters', f), 'rb').read()))
refs = sorted(set(re.findall(rb'\\(?:ref|eqref)\{([^}]*)\}', allnew)))
badref = [r for r in refs if labs.get(r, 0) != 1]
print('ref targets defined once: %s %s' % ([r.decode() for r in refs], 'CLEAN' if not badref else badref))
assert not badref and set(refs) == {b'eq:Leff', b'ch:hbev', b'thm:Leff'}, refs
fired = bool([r for r in [b'no-such-290'] if labs.get(r, 0) != 1])
print('CTRL-%s ref-defined-once' % ('FIRED' if fired else 'DEAD'))
assert fired

# H03/H04 dropped: the defined notation ad^x_mu (appH L2191-2257) is left untouched at all its sites
assert bufs['chapters/appH-microscopic-proofs.tex'].count(rb'\mathrm{ad}^x') == pre['chapters/appH-microscopic-proofs.tex'].count(rb'\mathrm{ad}^x')
assert rb'\mathrm{ad}_{x^' not in bufs['chapters/appH-microscopic-proofs.tex'].replace(rb'\mathrm{ad}_{x^\mu}\mathrm{ad}_{f^\nu}', b'')
print('appH ad^x sites unchanged: %d' % pre['chapters/appH-microscopic-proofs.tex'].count(rb'\mathrm{ad}^x'))

for path in PRE:
    post = bufs[path]
    assert not re.search(rb'(?<!\r)\n', post) and not post.startswith(b'\xef\xbb\xbf'), path
    out = os.path.join(HERE, os.path.basename(path).replace('.tex', '-spliced-r2.tex'))
    open(out, 'wb').write(post)
    print('%s PRE %s %d  POST %s %d  (delta %+d)' % (path, pk.sha1(pre[path]), len(pre[path]),
                                                   pk.sha1(post), len(post), len(post) - len(pre[path])))
assert not re.search(rb'(?<!\r)\n', bib_post)
open(os.path.join(HERE, 'namcg-spliced-r2.bib'), 'wb').write(bib_post)
print('%s PRE %s %d  POST %s %d  (delta %+d)' % (BIB[0], pk.sha1(bib_pre), len(bib_pre), pk.sha1(bib_post), len(bib_post),
                                               len(bib_post) - len(bib_pre)))
print('items per file: ' + ', '.join('%s %d' % (p.split('/')[1], c) for p, c in Counter(p for _, p, _, _ in items).items()))
print('wrote spliced copies into', HERE)
