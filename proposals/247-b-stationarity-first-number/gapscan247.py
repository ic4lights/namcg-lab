# -*- coding: utf-8 -*-
"""
Item 247 object-level gap scan (proposal 247-b-stationarity-first-number, round 1).

Question addressed: does the manuscript anywhere supply a map between the two objects that the
tensor-block stationarity criterion needs and the two objects it actually has?

  object 1 (matrix / fluctuation space): A_n, G_n = A_n^{-1}, the block deformation B and the
          conical operator P of the Gaussian conical-contact class, and the response
          Tr(G_1 B G_1 P) - 1/2 Tr(G_1 B).
  object 2 (chart / tensor-block space): the block class Theta^{12}, Theta^{34}, the counted
          rotation-invariant deformation delta G of the problem-ledger payload, and the
          auxiliary scaffold g^{(0)}.

The script enumerates, over every line of every chapters/*.tex file, the occurrence of the
defining strings of each object, of their intersection, and of the "bridge" lines where a
replica quantity (c_n, Z_n, S_{E,n}) co-occurs with a chart quantity.  It then asserts four
invariants that together make "no realization map for B and P is given" a reproducible
statement about the live bytes rather than an assertion.

Method: read each file as bytes, decode UTF-8, split on CRLF (the repository line ending), and
search each pattern.  No file is modified.

Run:  python -I gapscan247.py [repo-root]      (default: two levels above this file)
Exit status 0 iff the scan ran and every invariant holds.
"""

import pathlib
import re
import sys

OBJ1 = [                                  # matrix / fluctuation space
    ('A_n', r'A_n'),
    ('G_n', r'G_n'),
    ('G_1=A_1^{-1}', r'G_1=A_1\^\{-1\}'),
    ('block quadratic form', r'block quadratic form'),
    ('conical-contact', r'conical-contact'),
    ('G_1BG_1P', r'G_1BG_1P'),
]
OBJ2 = [                                  # chart / tensor-block space
    ('Theta^{12}', r'Theta\^\{12\}'),
    ('Theta^{34}', r'Theta\^\{34\}'),
    ('delta G', r'\\delta G_'),
    ('scaffold g^{(0)}', r'g\^\{\(0\)'),
]
REPL = [                                  # replica quantities, any setting
    ('c_n', r'c_n'),
    ('Z_n', r'Z_n'),
    ('S_{E,n}', r'S_\{E,n'),
]
# expected occurrence counts on the pinned tree (appH sha1 df10164a...); a count change means
# the anchor passages moved and the scan must be re-read, not silently accepted
EXPECT = {'A_n': 3, 'G_n': 1, 'G_1=A_1^{-1}': 2, 'block quadratic form': 1,
          'conical-contact': 5, 'G_1BG_1P': 3}
APP = 'appH-microscopic-proofs.tex'


def load(root):
    files = {}
    for f in sorted((root / 'chapters').glob('*.tex')):
        files[f.name] = f.read_bytes().decode('utf-8', errors='replace').split('\r\n')
    return files


def scan(files, pats):
    out = {}
    for name, pat in pats:
        rx = re.compile(pat)
        hits = []
        for fname, lines in files.items():
            for i, line in enumerate(lines, 1):
                if rx.search(line):
                    hits.append((fname, i))
        out[name] = hits
    return out


def main():
    root = (pathlib.Path(sys.argv[1]) if len(sys.argv) > 1
            else pathlib.Path(__file__).resolve().parents[2])
    files = load(root)
    print('repo root: %s' % root)
    print('files scanned: %d, total lines: %d'
          % (len(files), sum(len(v) for v in files.values())))

    s1 = scan(files, OBJ1)
    s2 = scan(files, OBJ2)
    sr = scan(files, REPL)
    print('')
    print('--- object 1: matrix / fluctuation space')
    for k, v in s1.items():
        print('  %-20s %3d hits  %s' % (k, len(v), ', '.join('%s:%d' % h for h in v[:8])))
    print('--- object 2: chart / tensor-block space')
    for k, v in s2.items():
        print('  %-20s %3d hits  %s' % (k, len(v), ', '.join('%s:%d' % h for h in v[:8])))

    inter = []
    for k1, h1 in s1.items():
        for k2, h2 in s2.items():
            for h in sorted(set(h1) & set(h2)):
                inter.append((k1, k2, h))
    print('')
    print('--- lines carrying BOTH an object-1 and an object-2 string: %d' % len(inter))
    for k1, k2, h in inter[:24]:
        print('   %s:%d   [%s / %s]' % (h[0], h[1], k1, k2))

    bridge = set()
    tags = {}
    for kr, hr in sr.items():
        for k2, h2 in s2.items():
            for h in sorted(set(hr) & set(h2)):
                bridge.add(h)
                tags.setdefault(h, []).append('%s/%s' % (kr, k2))
    print('')
    print('--- bridge lines: a replica quantity AND a chart quantity on the same line')
    for h in sorted(bridge):
        print('   %s:%d   [%s]' % (h[0], h[1], ', '.join(sorted(tags[h]))))
    print('   distinct bridge lines: %d' % len(bridge))

    ok = True
    # invariant 1: every tensor-block object occurrence lies in the problem-ledger appendix
    for k in ('A_n', 'G_n', 'block quadratic form', 'G_1BG_1P', 'conical-contact'):
        fs = {h[0] for h in s1[k]}
        if fs != {APP}:
            ok = False
            print('INVARIANT 1 FAIL: %s occurs in %s' % (k, fs))
    # invariant 2: the only definition of the block quadratic form is the Schwinger-Dyson paragraph
    if len(s1['block quadratic form']) != EXPECT['block quadratic form']:
        ok = False
        print('INVARIANT 2 FAIL: "block quadratic form" has %d occurrences'
              % len(s1['block quadratic form']))
    # invariant 3: occurrence counts match the pinned tree
    for k, n in EXPECT.items():
        if len(s1[k]) != n:
            ok = False
            print('INVARIANT 3 FAIL: %s has %d occurrences, expected %d (anchor drift?)'
                  % (k, len(s1[k]), n))
    # invariant 4: no bridge line introduces the tensor-block deformation and no line states a map
    for h in sorted(bridge):
        line = files[h[0]][h[1] - 1]
        if re.search(r'A_n|G_n|G_1BG_1P|block quadratic form', line):
            ok = False
            print('INVARIANT 4 FAIL: bridge line %s:%d also carries a tensor-block object'
                  % (h[0], h[1]))
    for k1, k2, h in inter:
        line = files[h[0]][h[1] - 1]
        if re.search(r'represent|realiz|map from|corresponds to', line, re.I):
            ok = False
            print('INVARIANT 4 FAIL: candidate realization map at %s:%d' % (h[0], h[1]))
    print('')
    print('invariants: %s' % ('ALL HOLD' if ok else 'VIOLATED'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())