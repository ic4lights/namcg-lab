#!/usr/bin/env python3
"""Package 287 r2: build payload_src_r2.tex from payload_src_r1.tex by applying the gatekeeper's snippets A-D of
review-r1.md (whitespace-insensitive replacements, text taken verbatim from the pinned review) and the optional Q1
wording ("with respect to the background"). Only the paragraphs touched are re-wrapped (whitespace only).
Run from the repository root:
    python proposals/287-b-kref-normal-boundary/build_src_r2.py
"""
import hashlib
import os
import re

HERE = 'proposals/287-b-kref-normal-boundary'
REVIEW_SHA1, REVIEW_LEN = 'f88babab47694b121edd6864856e55d613a59d18', 16176
SRC1_SHA1, SRC1_LEN = '87410126efdfe05fa8c6d0b15788e4caf5578929', 7233
Q1_OLD = r'Their variations with respect to \(G\) and their canonical tensors'
Q1_NEW = r'Their variations with respect to the background and their canonical tensors'
WIDTH = 118


def pinned(path, sha, n):
    b = open(path, 'rb').read()
    assert hashlib.sha1(b).hexdigest() == sha and len(b) == n, 'pin mismatch: ' + path
    return b


def snippets():
    rev = pinned(os.path.join(HERE, 'review-r1.md'), REVIEW_SHA1, REVIEW_LEN).decode('utf-8')
    rev = rev.replace('\r\n', '\n')
    out = {}
    for m in re.finditer(r'\*\*([A-D])\.\*\* Replace\n`([^`]*)`\nwith\n`([^`]*)`', rev):
        out[m.group(1)] = (m.group(2), m.group(3))
    assert sorted(out) == ['A', 'B', 'C', 'D'], sorted(out)
    return out


def ws_pattern(s):
    return r'\s+'.join(re.escape(w) for w in s.split())


def ws_replace_once(text, old, new):
    rx = re.compile(ws_pattern(old))
    hits = rx.findall(text)
    assert len(hits) == 1, ('old snippet occurrences', len(hits), old[:60])
    return rx.sub(lambda _m: new, text, count=1)


def tokens(par):
    words, cur, depth = [], [], 0
    for w in par.split():
        cur.append(w)
        depth += w.count('\\(') - w.count('\\)')
        if depth == 0:
            words.append(' '.join(cur)); cur = []
    assert not cur and depth == 0
    return words


def wrap(par):
    lines, line = [], ''
    for t in tokens(par):
        if line and len(line) + 1 + len(t) > WIDTH:
            lines.append(line); line = t
        else:
            line = (line + ' ' + t) if line else t
    lines.append(line)
    return '\n'.join(lines)


def reflow_block(block):
    """Re-wrap a paragraph block, keeping a leading \\paragraph line and display lines fixed."""
    out, buf, in_disp = [], [], False
    head = block.split('\n')
    for ln in head:
        if in_disp and ln.strip() == '\\]':
            out.append(ln); in_disp = False; continue
        if ln.startswith('\\paragraph{') or ln.strip() == '\\[' or in_disp:
            if buf:
                out.append(wrap(' '.join(buf))); buf = []
            out.append(ln)
            if ln.strip() == '\\[':
                in_disp = True
            continue
        buf.append(ln)
    if buf:
        out.append(wrap(' '.join(buf)))
    return '\n'.join(out)


def build():
    src1 = pinned(os.path.join(HERE, 'payload_src_r1.tex'), SRC1_SHA1, SRC1_LEN).decode('ascii')
    assert '\r' not in src1
    blocks = src1.rstrip('\n').split('\n\n')
    sn = snippets()
    reps = [sn['A'], sn['B'], sn['C'], sn['D'], (Q1_OLD, Q1_NEW)]
    touched = set()
    for old, new in reps:
        idx = [i for i, b in enumerate(blocks) if re.search(ws_pattern(old), b)]
        assert len(idx) == 1, (idx, old[:60])
        blocks[idx[0]] = ws_replace_once(blocks[idx[0]], old, new)
        touched.add(idx[0])
    for i in sorted(touched):
        blocks[i] = reflow_block(blocks[i])
    return '\n\n'.join(blocks) + '\n', src1, reps, sorted(touched)


if __name__ == '__main__':
    src2, src1, reps, touched = build()
    # whitespace-only check outside the replacements
    norm = lambda s: ' '.join(s.split())
    expect = norm(src1)
    for old, new in reps:
        assert expect.count(norm(old)) == 1
        expect = expect.replace(norm(old), norm(new))
    assert norm(src2) == expect
    open(os.path.join(HERE, 'payload_src_r2.tex'), 'wb').write(src2.encode('ascii'))
    print('touched paragraphs (0-based):', touched)
    print('payload_src_r2.tex sha1 %s %d B' % (hashlib.sha1(src2.encode()).hexdigest(), len(src2)))
    print('max line length:', max(len(l) for l in src2.split('\n')))
