#!/usr/bin/env python3
"""Package 287 r3: build payload_src_r3.tex from payload_src_r2.tex by applying snippet E of review-r2.md
(whitespace-insensitive, exactly once; text taken verbatim from the pinned review) and re-wrapping paragraph 4
(block index 3) only. Run from the repository root:
    python proposals/287-b-kref-normal-boundary/build_src_r3.py
"""
import hashlib
import os
import re
import sys

sys.path.insert(0, 'proposals/287-b-kref-normal-boundary')
import build_src_r2 as bs2

HERE = 'proposals/287-b-kref-normal-boundary'
REVIEW2_SHA1, REVIEW2_LEN = '03a3d6fbd2f7815e172c82e3e9f19e5a88cd0014', 9020
SRC2_SHA1, SRC2_LEN = 'd981f11d70ac4a2ebd3d60a57d34b8f2a5f756fd', 7650
PARA = 3


def snippet_e():
    rev = bs2.pinned(os.path.join(HERE, 'review-r2.md'), REVIEW2_SHA1, REVIEW2_LEN).decode('utf-8')
    rev = rev.replace('\r\n', '\n')
    ms = re.findall(r'\*\*([A-Z])\.\*\* Replace\n`([^`]*)`\nwith\n`([^`]*)`', rev)
    assert [m[0] for m in ms] == ['E'], ms
    return ms[0][1], ms[0][2]


def build():
    src2 = bs2.pinned(os.path.join(HERE, 'payload_src_r2.tex'), SRC2_SHA1, SRC2_LEN).decode('ascii')
    assert '\r' not in src2
    blocks = src2.rstrip('\n').split('\n\n')
    old, new = snippet_e()
    idx = [i for i, b in enumerate(blocks) if re.search(bs2.ws_pattern(old), b)]
    assert idx == [PARA], idx
    blocks[PARA] = bs2.reflow_block(bs2.ws_replace_once(blocks[PARA], old, new))
    return '\n\n'.join(blocks) + '\n', src2, (old, new)


if __name__ == '__main__':
    src3, src2, (old, new) = build()
    norm = lambda s: ' '.join(s.split())
    assert norm(src2).count(norm(old)) == 1
    assert norm(src3) == norm(src2).replace(norm(old), norm(new))
    b2, b3 = src2.split('\n\n'), src3.split('\n\n')
    assert len(b2) == len(b3) and all(x == y for i, (x, y) in enumerate(zip(b2, b3)) if i != PARA)
    open(os.path.join(HERE, 'payload_src_r3.tex'), 'wb').write(src3.encode('ascii'))
    print('snippet E old: %s' % old)
    print('snippet E new: %s' % new)
    print('blocks other than paragraph 4 byte-identical: True')
    print('payload_src_r3.tex sha1 %s %d B' % (hashlib.sha1(src3.encode()).hexdigest(), len(src3)))
    print('max line length:', max(len(l) for l in src3.split('\n')))
