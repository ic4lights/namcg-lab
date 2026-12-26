#!/usr/bin/env python3
"""Package 283 r2 payload generator (batched corrections). Run from the repository root:
    python proposals/283-batch-corrections-post281/make_payload_r2.py
Pins every PRE, parses items_src_r2.tex (LF; OLD/NEW per item), converts LF->CRLF, asserts each OLD occurs
exactly once in PRE and in the running buffer, applies replace_once in source order, runs the kit guards (with
positive controls) on the concatenated NEW text, a backslash-survival guard, a status-vocabulary guard and a
no-new-label guard (each with its own positive control), and writes <file>-spliced-r2.tex into this folder only.
"""
import os
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

HERE = 'proposals/283-batch-corrections-post281'
PRE = {
    'chapters/appH-microscopic-proofs.tex': ('3597d10035291fa224c7d302a8c02e3ead17b95a', 1587347),
    'chapters/ch06-entanglement-equilibrium.tex': ('57ec752020f5bde1850c6d49cc81eeec11dd7458', 25292),
    'chapters/appG-sector-entropy.tex': ('07a9bae1eb30d1f83eb8db3922d1c7d090e55d6c', 3353),
    'chapters/ch16-falsifiers.tex': ('b33a575f0930ab471d011042f56c497c670e3d9a', 16834),
    'chapters/appE-rar-bridge.tex': ('ac5f76962a5ae3dd9f2743cc8d0c3afd92f1b8e5', 14044),
    'chapters/ch05-lorentz-decomposition.tex': ('eec2510729985aae7fc48614a434c466c6b485a9', 16243),
    'chapters/ch01-geometrogenesis.tex': ('63b868f62589f9e3aa18c438d51494df3dc0074c', 17296),
    'chapters/ch09-ultraviolet.tex': ('52edd2741aa7deaf610976b215966197660c94c0', 16556),
    'chapters/ch02-preliminaries.tex': ('955f856bd76c6f7074f9864737bdaf482a02a7e3', 23722),
    'chapters/ch12-hbev.tex': ('bcca5fda01b6a0d505aaf92413422e2247b89119', 16679),
}

src = open(os.path.join(HERE, 'items_src_r2.tex'), 'rb').read()
assert b'\r' not in src, 'item source must be LF'
items = []
for m in re.finditer(rb'@@@ (\S+) (\S+)\n<<<\n(.*?)\n===\n(.*?)\n>>>\n', src, re.S):
    items.append((m.group(1).decode(), m.group(2).decode(), m.group(3), m.group(4)))
assert src.count(b'@@@ ') == len(items) == 52, len(items)
print('items parsed: %d' % len(items))

crlf = lambda b: b.replace(b'\n', b'\r\n')
bufs = {p: pk.read(p, sha1=s, length=n) for p, (s, n) in PRE.items()}
pre = dict(bufs)
for iid, path, old, new in items:
    o, n = crlf(old), crlf(new)
    assert o != n, iid
    assert pre[path].count(o) == 1, '%s OLD occurs %d times in PRE' % (iid, pre[path].count(o))
    i = bufs[path].index(o)
    print('%s %s PRE-line %d  OLD %d B -> NEW %d B' % (iid, path.split('/')[1], pk.line_of(pre[path], pre[path].index(o)), len(o), len(n)))
    bufs[path] = pk.replace_once(bufs[path], o, n)

# kit guards on the concatenated NEW text (CRLF), with every positive control
allnew = b'\r\n'.join(crlf(n) for _, _, _, n in items) + b'\r\n'
cfg = pk.GuardConfig(start=None, closer=None, closer_token=None, cite_keys=set())
pk.check_payload(allnew, cfg)

# backslash survival (source NEW vs CRLF NEW), with positive control
srcnew = b'\n'.join(n for _, _, _, n in items) + b'\n'
diff = pk.escape_survival(srcnew, allnew)
print('backslash-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
fired = bool(pk.escape_survival(srcnew, allnew.replace(b'\\rho', b'\rho', 1)))
print('CTRL-%s backslash-survival' % ('FIRED' if fired else 'DEAD'))
assert fired

# status vocabulary: per item, every ledger label token occurs equally often in OLD and NEW (no label word added,
# removed or changed), and no lowercase closure word is introduced; positive controls for both halves
LABELS = [rb'\bOPEN\b', rb'\bCLOSED\b', rb'\bCLOSED CONDITIONALLY\b', rb'\bDERIVED\b', rb'\bCRITICAL PATH\b',
          rb'\bPROGRAMME[ -]CONDITIONAL\b', rb'\bOPTIONAL\b', rb'\bStatus:', rb'\bPriority:', rb'\bCompletion:']
CLOSERS = rb'\b(closed|closes|solved|settled once|is complete|completes|resolved in full|now derived)\b'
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
fired = bool(vocab_bad(pairs[:1] + [('X', b'a', b'Problem~A remains OPEN')]))
print('CTRL-%s status-vocabulary(label-added)' % ('FIRED' if fired else 'DEAD'))
assert fired
fired = bool(vocab_bad([('X', b'Problem~B remains OPEN.', b'Problem~B remains.')]))
print('CTRL-%s status-vocabulary(label-removed)' % ('FIRED' if fired else 'DEAD'))
assert fired
fired = bool(vocab_bad([('X', b'the step', b'the step is closed')]))
print('CTRL-%s status-vocabulary(closure-word)' % ('FIRED' if fired else 'DEAD'))
assert fired

# every \ref target defined exactly once in the PRE chapters (multiply-defined control)
labs = {}
for f in os.listdir('chapters'):
    if f.endswith('.tex'):
        for l in re.findall(rb'\\label\{([^}]*)\}', open(os.path.join('chapters', f), 'rb').read()):
            labs[l] = labs.get(l, 0) + 1
refs = sorted(set(re.findall(rb'\\(?:ref|eqref)\{([^}]*)\}', allnew)))
badref = [r for r in refs if labs.get(r, 0) != 1]
print('ref targets defined once: %s %s' % ([r.decode() for r in refs], 'CLEAN' if not badref else badref))
assert not badref
fired = bool([r for r in [b'no-such-283'] if labs.get(r, 0) != 1])
print('CTRL-%s ref-defined-once' % ('FIRED' if fired else 'DEAD'))
assert fired

for path in PRE:
    post = bufs[path]
    assert not re.search(rb'(?<!\r)\n', post) and not post.startswith(b'\xef\xbb\xbf'), path
    out = os.path.join(HERE, os.path.basename(path).replace('.tex', '-spliced-r2.tex'))
    open(out, 'wb').write(post)
    print('%s PRE %s %d  POST %s %d  (delta %+d)' % (path, pk.sha1(pre[path]), len(pre[path]),
                                                   pk.sha1(post), len(post), len(post) - len(pre[path])))
from collections import Counter
print('items per file: ' + ', '.join('%s %d' % (p.split('/')[1], c) for p, c in Counter(p for _, p, _, _ in items).items()))
print('wrote spliced copies into', HERE)
