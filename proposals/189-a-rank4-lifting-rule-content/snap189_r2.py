# -*- coding: utf-8 -*-
"""Snapshot sha1 + byte counts of the item-189 r1 files and the live pins.

Usage: python snap189_r2.py <outfile>
Writes one line per file: '<name> <sha1> <bytes>'. Used to prove the r1 files
stay byte-untouched across the r2 correction round (pinned-file supersession
convention). ASCII only; no manuscript file is written.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))

R1_FILES = [
    'payload_src_r1.tex',
    'make189_r1.py',
    'appH-spliced-r1.tex',
    'splice-r1.txt',
    'proposal-r1.md',
    'review-r1.md',
    's189_core.py',
    's189_transfer.py',
    'probe_notation.py',
    'patch_verbose.py',
    'cert189_r1-out.txt',
    'cert189_r1-pre-out.txt',
    's189_core-out.txt',
    's189_transfer-out.txt',
]

LIVE_FILES = [
    'chapters/appH-microscopic-proofs.tex',
    'bib/namcg.bib',
]


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else None
    lines = []
    for f in R1_FILES:
        b = open(os.path.join(HERE, f), 'rb').read()
        lines.append('%s %s %d' % (f, hashlib.sha1(b).hexdigest(), len(b)))
    for rel in LIVE_FILES:
        b = open(os.path.join(ROOT, rel), 'rb').read()
        lines.append('%s %s %d' % (rel, hashlib.sha1(b).hexdigest(), len(b)))
    text = '\n'.join(lines) + '\n'
    if out:
        with open(out, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(text)
    sys.stdout.write(text)


if __name__ == '__main__':
    main()