# -*- coding: utf-8 -*-
"""Item 171 r2: derive payload_src_r2.tex from the hash-pinned payload_src_r1.tex (review-r1 findings 1-4).
Every hunk is applied with an exact expected count; stale-text guards (with positive controls) check that
no r1 wording or symbol survives; the backslash-command multiset changes exactly by the expected delta
(command-name survival, with a positive control). Run from the repo root. Byte literals with backslashes
are raw (item-144 lesson)."""
import os, re, hashlib
from collections import Counter

D = 'proposals/171-a-rank4-chart-frozen-general-symbols'
SRC_SHA1 = 'dcd86dd44eef1b5fd5dc0dede6a54238432d4784'

HUNKS = [
    # H1 (finding 1, MAJOR): false comparative -> neutral sentence of the review's corrected snippet
    ('H1', rb'The chart products are closer to the chart quantization of the frozen products,',
           rb'The chart products can also be compared with the chart quantization of the frozen products,', 1),
    # H2 (finding 1, optional wording): "at most of order" in the order sentence
    ('H2', rb'is thus of order \(\varepsilon\sigma=\ell/t\) up to the truncation term, while the gap to the frozen model itself is of order \(\sigma\).',
           rb'is thus at most of order \(\varepsilon\sigma=\ell/t\) up to the truncation term, while the gap to the frozen model itself is at most of order \(\sigma\).', 1),
    # H3/H4 (finding 2): defect functions D_n, D_1 -> \mathcal D_n, \mathcal D_1
    ('H3', rb'D_n', rb'\mathcal D_n', 4),
    ('H4', rb'D_1', rb'\mathcal D_1', 2),
    # H5 (finding 3): kappa(sigma) -> gamma(sigma)
    # H7 (right-margin discipline, kit long-inline guard): the renamed definition of \mathcal D_n exceeds the
    # 90-byte inline limit; split it as "\mathcal D_n is (...)" with the same difference, no change of content
    ('H7', rb'\(\mathcal D_n=B^1_n(', rb'\(\mathcal D_n\) is \(B^1_n(', 1),
    ('H5', rb'\kappa(\sigma)', rb'\gamma(\sigma)', 6),
    # H6 (finding 4, optional; section precedent appH L711-712, L745, L842): closer form
    ('H6', rb'and Problem~A remains OPEN, CRITICAL PATH and PROGRAMME CONDITIONAL.',
           rb'and it closes nothing in Problem~A.', 1),
]

STALE = [
    ('stale-comparative', rb'closer to'),
    ('stale-D', rb'(?<!\\mathcal )(?<![A-Za-z\\])D_[0-9n]'),
    ('stale-kappa', rb'\\kappa'),
    ('stale-closer', rb'remains OPEN'),
    ('stale-of-order', rb'thus of order'),
]
EXPECTED_DELTA = {'\\mathcal': 6, '\\gamma': 6, '\\kappa': -6}


def stale_hits(b):
    return [n for n, rx in STALE if re.search(rx, b)]


def cmd_delta(a, b):
    ca, cb = Counter(re.findall(rb'\\[A-Za-z]+', a)), Counter(re.findall(rb'\\[A-Za-z]+', b))
    return {k.decode(): cb[k] - ca[k] for k in set(ca) | set(cb) if cb[k] != ca[k]}


src = open(os.path.join(D, 'payload_src_r1.tex'), 'rb').read()
assert hashlib.sha1(src).hexdigest() == SRC_SHA1, 'payload_src_r1.tex hash drift'
print('payload_src_r1.tex sha1 %s %d B: pinned OK' % (SRC_SHA1, len(src)))
assert src.count(bytes([92])+b'gamma') == 0 and src.count(bytes([92])+b'mathcal D') == 0, 'targets already present in r1'
assert src.count(rb'\mathcal') == 1 and src.count(rb'\mathcal N') == 1  # only (4\mathcal N)^{-1/2}
out = src
for name, old, new, n in HUNKS:
    c = out.count(old)
    assert c == n, '%s: %d occurrences, expected %d' % (name, c, n)
    out = out.replace(old, new)
    assert out.count(new) >= n
    print('%s applied x%d' % (name, n))
assert out.count(rb'\mathcal \mathcal') == 0, 'double rename'

hits = stale_hits(out)
print('stale-text: ' + ('CLEAN' if not hits else repr(hits)))
assert not hits
assert set(stale_hits(src)) == {n for n, _ in STALE}, 'stale guard does not fire on r1 (%r)' % stale_hits(src)
print('CTRL-FIRED stale-text: all %d guards fire on payload_src_r1.tex' % len(STALE))
assert not stale_hits(out + rb' \(\mathcal D_1\) '), 'stale-D fires on the renamed symbol'
assert 'stale-D' in stale_hits(out + rb' \(D_1\) ') and 'stale-D' in stale_hits(out + rb' \|D_n\| ')
print('CTRL-FIRED stale-D on injected \\(D_1\\), \\|D_n\\|; negative control \\mathcal D_1 silent')

delta = cmd_delta(src, out)
print('command-name delta r1 -> r2: %r' % delta)
assert delta == EXPECTED_DELTA
assert cmd_delta(src, out.replace(rb'\varepsilon', b'\x0barepsilon', 1)) != EXPECTED_DELTA
print('CTRL-FIRED command-name survival (\\varepsilon -> \\x0b control)')

open(os.path.join(D, 'payload_src_r2.tex'), 'wb').write(out)
print('wrote payload_src_r2.tex sha1 %s %d B (delta %+d B)' % (hashlib.sha1(out).hexdigest(), len(out), len(out) - len(src)))
