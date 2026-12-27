#!/usr/bin/env python3
"""Package 290 r1 payload generator (batched corrections from the ordinal-202 scan). Run from the repository root:
    python proposals/290-batched-corrections-scan202/make_payload_r1.py
Pins every PRE (six chapter files and bib/namcg.bib), parses items_src_r1.tex (LF; OLD/NEW per item), converts
LF->CRLF, asserts each OLD occurs exactly once in PRE and in the running buffer, applies replace_once in source
order, runs the kit guards (with every positive control) on the concatenated NEW text, a backslash-survival guard,
a status-vocabulary guard and a ref-defined-once guard (each with its own positive control), appends the two
bib entries of bib-insert-r1.bib with the kit bib guards, and writes <file>-spliced-r1.tex / namcg-spliced-r1.bib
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
}
BIB = ('bib/namcg.bib', '9990907df1522911e2f183348a5952bd762ed188', 45613)
N_ITEMS = 14

src = open(os.path.join(HERE, 'items_src_r1.tex'), 'rb').read()
assert b'\r' not in src, 'item source must be LF'
items = []
for m in re.finditer(rb'@@@ (\S+) (\S+)\n<<<\n(.*?)\n===\n(.*?)\n>>>\n', src, re.S):
    items.append((m.group(1).decode(), m.group(2).decode(), m.group(3), m.group(4)))
assert src.count(b'@@@ ') == len(items) == N_ITEMS, len(items)
print('items parsed: %d' % len(items))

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
assert not badref
fired = bool([r for r in [b'no-such-290'] if labs.get(r, 0) != 1])
print('CTRL-%s ref-defined-once' % ('FIRED' if fired else 'DEAD'))
assert fired

for path in PRE:
    post = bufs[path]
    assert not re.search(rb'(?<!\r)\n', post) and not post.startswith(b'\xef\xbb\xbf'), path
    out = os.path.join(HERE, os.path.basename(path).replace('.tex', '-spliced-r1.tex'))
    open(out, 'wb').write(post)
    print('%s PRE %s %d  POST %s %d  (delta %+d)' % (path, pk.sha1(pre[path]), len(pre[path]),
                                                   pk.sha1(post), len(post), len(post) - len(pre[path])))
assert not re.search(rb'(?<!\r)\n', bib_post)
open(os.path.join(HERE, 'namcg-spliced-r1.bib'), 'wb').write(bib_post)
print('%s PRE %s %d  POST %s %d  (delta %+d)' % (BIB[0], pk.sha1(bib_pre), len(bib_pre), pk.sha1(bib_post), len(bib_post),
                                               len(bib_post) - len(bib_pre)))
print('items per file: ' + ', '.join('%s %d' % (p.split('/')[1], c) for p, c in Counter(p for _, p, _, _ in items).items()))
print('wrote spliced copies into', HERE)
