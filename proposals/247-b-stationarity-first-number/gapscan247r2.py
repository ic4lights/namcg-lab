# -*- coding: utf-8 -*-
"""
Item 247 object-level gap scan, round 2 (proposal 247-b-stationarity-first-number).

gapscan247.py is left byte-intact for the audit trail; this is a new file.

Round-2 changes
---------------
F7  gapscan247.load() reports sum(len(text.split('\\r\\n'))).  For 30 chapter files that total is
    17,092, while the number of CRLF terminators is 17,062; the difference is exactly the file
    count.  This script prints all four quantities with their definitions and asserts the
    identities, so the reported figure is reproducible rather than asserted:

      CRLF terminators            17,062   text.count('\\r\\n') summed
      round-1 split() total       17,092   = terminators + one element per file
      text lines                  17,091   = terminators + one per file lacking a final terminator
      files ending in CRLF             1   (appH-microscopic-proofs.tex only)

    Note on the mechanism.  The review states that split() "yields a trailing empty element" per
    file.  That is literally true for the ONE file that ends in CRLF; the other 29 chapter files
    have no final line terminator at all, so their extra split element is a real unterminated
    last line, not an empty one.  The arithmetic the review requires (17,092 - 17,062 = 30 = file
    count, and 17,062 as the reported figure) is unaffected and is adopted here; only the stated
    mechanism is narrowed.  Matching is unaffected either way, as the review says.

F6  The round-1 "bridge" count used a narrow object-1 list and returned 3.  The review broadened
    the lists and found 6.  This script runs the broadened scan, prints the two string lists
    verbatim (the scan is only as meaningful as the lists it runs on), reports the line set for
    every variant, and checks the sharper invariant that no broad line carries an identifier of
    the conical-contact operator P.  The claim under test stays narrow: no line of any
    chapters/*.tex supplies a realization map between the matrix/fluctuation object and the
    chart/tensor-block object.

Reads bytes only; modifies nothing.

Run:  python -I proposals/247-b-stationarity-first-number/gapscan247r2.py [repo-root]
Exit status 0 iff every invariant holds.
"""

import pathlib
import re
import sys

APP = 'appH-microscopic-proofs.tex'

# ---- round-1 narrow lists, kept so the round-1 invariants stay reproducible
OBJ1 = [('A_n', r'A_n'), ('G_n', r'G_n'), ('G_1=A_1^{-1}', r'G_1=A_1\^\{-1\}'),
        ('block quadratic form', r'block quadratic form'),
        ('conical-contact', r'conical-contact'), ('G_1BG_1P', r'G_1BG_1P')]
OBJ2 = [('Theta^{12}', r'Theta\^\{12\}'), ('Theta^{34}', r'Theta\^\{34\}'),
        ('delta G', r'\\delta G_'), ('scaffold g^{(0)}', r'g\^\{\(0\)')]
REPL = [('c_n', r'c_n'), ('Z_n', r'Z_n'), ('S_{E,n}', r'S_\{E,n')]
EXPECT = {'A_n': 3, 'G_n': 1, 'G_1=A_1^{-1}': 2, 'block quadratic form': 1,
          'conical-contact': 5, 'G_1BG_1P': 3}

# ---- round-2 broadened lists (F6), printed verbatim in the output
OBJ1_BROAD = [('A_n', r'A_n'), ('G_n', r'G_n'), ('A_1', r'A_1'), ('G_1', r'G_1'),
              ('Z_n', r'Z_n'), ('S_{E,n}', r'S_\{E,n'), ('c_n', r'c_n'),
              ('G_1BG_1P', r'G_1BG_1P'), ('block quadratic form', r'block quadratic form'),
              ('conical-contact', r'conical-contact')]
OBJ2_BROAD = [('Theta', r'Theta'), ('delta G', r'\\delta G'), ('varpi', r'\\varpi'),
              ('delta rho', r'\\delta\\rho'), ('delta omega', r'\\delta\\omega'),
              ('g^{(0)}', r'g\^\{\(0\)')]

# identifiers of the conical-contact operator P and of the tensor-block deformation
P_ID = re.compile(r'conical-contact|G_1BG_1P|G_1=A_1\^\{-1\}')
TENSOR_OBJ = re.compile(r'A_n|G_n|G_1BG_1P|block quadratic form')
MAP_VERB = re.compile(r'represent|realiz|map from|corresponds to|identified with|is the same as',
                      re.I)

# the review's 6-line set, for direct comparison
GK6 = {(APP, 2763), (APP, 3097), (APP, 3177), (APP, 3424), (APP, 3469), (APP, 6388)}

# what each broad line actually is, established by reading it (proposal-r2.md, finding F6)
TAGS = {
    (APP, 2763): 'Z_n is the replica partition function on the n-sheeted cover; Theta is a '
                 'background field pulled back to that cover. No tensor-block deformation, no '
                 'conical operator.',
    (APP, 3053): 'c_n is carried over notation and Theta^{12}, Theta^{34} name the radial block '
                 'background class. A setting sentence, not a map.',
    (APP, 3097): 'the Z_n match is the NAME COLLISION \\mathbb Z_n (the cyclic group acting on '
                 'the matrix index), not the replica partition function; Theta^{12} is the block '
                 'background. Carries no replica quantity at all.',
    (APP, 3177): 'first-order area response. Z_n is genuine; delta G is the background metric '
                 'perturbation below the slice; the P here is the CHART REFLECTION "the reflection '
                 'P of the preceding paragraph", not the conical-contact operator.',
    (APP, 3424): 'Z_n genuine (ln Z_n); Theta^{12}, Theta^{34} the radial block background; the P '
                 'here is "the reflection P of the chart", not the conical operator.',
    (APP, 3469): 'the A_1 match is a NAME COLLISION: (A_1,A_2) are components of the gauge '
                 'one-form A = A_nu dx^nu. The P discussed at length is the chart pairing/pullback '
                 'P and P_*, not the conical operator.',
    (APP, 6388): 'the A_1 match is a NAME COLLISION: (A_1 J)^a are fuzzy-sphere matrix '
                 'coordinates; Theta_f are interval projectors, not the block-class Theta.',
}


def load(root):
    """Returns (files, terminators, split_total, text_lines, n_ending_crlf)."""
    files = {}
    term = split = textl = ncrlf = 0
    for f in sorted((root / 'chapters').glob('*.tex')):
        raw = f.read_bytes()
        text = raw.decode('utf-8', errors='replace')
        parts = text.split('\r\n')
        ends = text.endswith('\r\n')
        files[f.name] = parts[:-1] if (parts and parts[-1] == '') else parts
        term += text.count('\r\n')
        split += len(parts)
        textl += text.count('\r\n') + (0 if ends else 1)
        ncrlf += 1 if ends else 0
    return files, term, split, textl, ncrlf


def scan(files, pats):
    out = {}
    for name, pat in pats:
        rx = re.compile(pat)
        out[name] = [(fn, i) for fn, lines in files.items()
                     for i, line in enumerate(lines, 1) if rx.search(line)]
    return out


def inter(s1, s2):
    hits = set()
    for h1 in s1.values():
        for h2 in s2.values():
            hits |= set(h1) & set(h2)
    return hits


def main():
    root = (pathlib.Path(sys.argv[1]) if len(sys.argv) > 1
            else pathlib.Path(__file__).resolve().parents[2])
    files, term, split, textl, ncrlf = load(root)
    nf = len(files)
    print('repo root: %s' % root)
    print('--- F7: the four line-count quantities --------------------------------')
    print('  files scanned                              %d' % nf)
    print('  CRLF terminators   sum(text.count(CRLF))   %d' % term)
    print('  round-1 split() total                      %d  (= terminators + %d)'
          % (split, nf))
    print('  text lines  (terminators + unterminated)   %d  (= terminators + %d)'
          % (textl, nf - ncrlf))
    print('  files ending in CRLF                       %d  (%s)'
          % (ncrlf, APP if ncrlf == 1 else 'more than one'))
    f7_ok = (term == 17062 and split == 17092 and split - term == nf
             and textl == 17091 and textl - term == nf - ncrlf and ncrlf == 1)
    print('  identities hold                            %s' % ('YES' if f7_ok else 'NO'))
    print('  REPORTED FIGURE (round-2): %d CRLF-terminated lines across %d files'
          % (term, nf))
    print('')

    s1, s2, sr = scan(files, OBJ1), scan(files, OBJ2), scan(files, REPL)
    print('--- object 1 (narrow): matrix / fluctuation space')
    for k, v in s1.items():
        print('  %-20s %3d hits  %s' % (k, len(v), ', '.join('%s:%d' % h for h in v[:8])))
    print('--- object 2 (narrow): chart / tensor-block space')
    for k, v in s2.items():
        print('  %-20s %3d hits  %s' % (k, len(v), ', '.join('%s:%d' % h for h in v[:8])))

    bridge = set()
    for hr in sr.values():
        for h2 in s2.values():
            bridge |= set(hr) & set(h2)
    print('')
    print('--- round-1 bridge count (narrow lists, replica x chart): %d' % len(bridge))
    for h in sorted(bridge):
        print('   %s:%d' % h)

    print('')
    print('--- F6: broadened hypothesis class ------------------------------------')
    print('  OBJ1_BROAD = %s' % [k for k, _ in OBJ1_BROAD])
    print('  OBJ2_BROAD = %s' % [k for k, _ in OBJ2_BROAD])
    b1, b2 = scan(files, OBJ1_BROAD), scan(files, OBJ2_BROAD)
    broad = inter(b1, b2)
    print('  broad intersection lines: %d' % len(broad))
    for h in sorted(broad):
        print('   %s:%d' % h)
    no_cn = inter({k: v for k, v in b1.items() if k != 'c_n'}, b2)
    print('  same scan with c_n removed from OBJ1_BROAD: %d lines' % len(no_cn))
    for h in sorted(no_cn):
        print('   %s:%d' % h)
    print('  review reported 6 lines: %s' % sorted(GK6))
    print('  review set == (broad minus c_n): %s' % (no_cn == GK6))
    print('  broad is a superset of the review set: %s' % (GK6 <= broad))
    print('  the only line the two counts differ on: %s'
          % sorted(broad - no_cn))

    print('')
    print('--- per-line classification of every broad intersection line')
    for h in sorted(broad):
        line = files[h[0]][h[1] - 1]
        m1 = [k for k, p in OBJ1_BROAD if re.search(p, line)]
        m2 = [k for k, p in OBJ2_BROAD if re.search(p, line)]
        print('  %s:%d   [%s / %s]' % (h[0], h[1], '+'.join(m1), '+'.join(m2)))
        print('     %s' % TAGS.get(h, 'UNCLASSIFIED'))
        print('     text: %s%s' % (line[:120], '...' if len(line) > 120 else ''))

    ok = f7_ok
    for k, n in EXPECT.items():
        if len(s1[k]) != n:
            ok = False
            print('INVARIANT 3 FAIL: %s has %d occurrences, expected %d' % (k, len(s1[k]), n))
    for k in ('A_n', 'G_n', 'block quadratic form', 'G_1BG_1P', 'conical-contact'):
        if {h[0] for h in s1[k]} != {APP}:
            ok = False
            print('INVARIANT 1 FAIL: %s occurs outside %s' % (k, APP))
    for h in sorted(broad | no_cn):
        line = files[h[0]][h[1] - 1]
        if MAP_VERB.search(line):
            ok = False
            print('F6 FAIL: realization-map language at %s:%d' % h)
        if TENSOR_OBJ.search(line):
            ok = False
            print('F6 FAIL: tensor-block object on broad line %s:%d' % h)
        if P_ID.search(line):
            ok = False
            print('F6 FAIL: conical-operator identifier on broad line %s:%d' % h)
    print('')
    print('invariants: %s' % ('ALL HOLD' if ok else 'VIOLATED'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())