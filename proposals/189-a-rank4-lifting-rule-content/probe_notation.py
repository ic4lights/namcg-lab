# -*- coding: utf-8 -*-
"""probe_notation.py -- collision probe for proposal 189 payload notation.

Counts, across chapters/*.tex, occurrences of the notations the 189 payload
wants to use or rely on, so the payload introduces no symbol already carrying
another meaning and no undefined macro.  Read-only; prints a table.

Run:  python proposals/189-a-rank4-lifting-rule-content/probe_notation.py
"""
import glob
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

PATS = [
    (rb'\\mathsf T(?![A-Za-z])', 'mathsf-T'),
    (rb'\\mathsf t(?![A-Za-z])', 'mathsf-t'),
    (rb'\\mathrm\{Op\}', 'mathrm-Op'),
    (rb'\\mathsf h(?![A-Za-z])', 'mathsf-h'),
    (rb'\\mathbb 1', 'mathbb-1'),
    (rb'\\mathfrak K_>', 'frakK_->'),
    (rb'\\mathsf T', 'mathsf-T-any'),
]


def main():
    for f in sorted(glob.glob(os.path.join(ROOT, 'chapters', '*.tex'))):
        b = open(f, 'rb').read()
        hits = []
        for p, name in PATS:
            n = len(re.findall(p, b))
            if n:
                hits.append('%s=%d' % (name, n))
        if hits:
            print(os.path.basename(f), ' '.join(hits))
    # label existence for the two refs the closer may use
    labs = set()
    for f in glob.glob(os.path.join(ROOT, 'chapters', '*.tex')):
        labs.update(re.findall(rb'\\label\{([^}]*)\}', open(f, 'rb').read()))
    for want in (b'def:rhoD', b'def:Uent'):
        print(want.decode(), 'exists' if want in labs else 'MISSING')


if __name__ == '__main__':
    main()