#!/usr/bin/env python3
r"""Item 178 r2: byte-level replace-once housekeeping edits in ch01, ch04 and appF.

Same edits as edit178_r1.py except the new text of item1-ch04-A (review-r1 Finding 1) and
item2-ch01-B (Finding 2). Unchanged r1 block files are consumed read-only and hash-pinned.

Run from the repository root (after mkblocks_r2.py):
    python proposals/178-ch01-ch04-appF-housekeeping/edit178_r2.py
Writes only ch01-spliced-r2.tex, ch04-spliced-r2.tex and appF-spliced-r2.tex inside the proposal folder.
"""
import hashlib
import os
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/178-ch01-ch04-appF-housekeeping'
CRLF = b'\r\n'

FILES = {
    'chapters/ch01-geometrogenesis.tex': ('d823e999acd49774a63a10a13f3e9eec7de5baac', 16920, 'ch01-spliced-r2.tex'),
    'chapters/ch04-vierbein-emergence.tex': ('8c812aee6f8e70e9cdb58ece21240af65a2171e4', 19570, 'ch04-spliced-r2.tex'),
    'chapters/appF-field-equation.tex': ('1628b18ac23b1059d0539daef8734c987ef462aa', 3211, 'appF-spliced-r2.tex'),
}

# r1 block files reused read-only (bytes as accepted/verified in review-r1)
R1_PINS = {
    'old_appF_C_r1.tex': '17412e75745833958c8aea455f035423b3cae4cd',
    'old_appF_D_r1.tex': '0cb076593e2f9a328660533328fbc8449f81314d',
    'old_ch01_B_r1.tex': '186717efcbe382d56dfe2907ca44afbea03f086e',
    'old_ch01_E_r1.tex': '8501ca22b037af223ca8044b805edbc3c4570965',
    'old_ch01_F_r1.tex': '5bd0fb0142995c6bce6ad714777a476aec6bbce6',
    'old_ch01_I_r1.tex': '1fbca00c7242227f29ee5ba8f162603617c22285',
    'old_ch04_A_r1.tex': 'a914a16aa01a7fd7c99487768569ba18d912c784',
    'new_appF_C_r1.tex': '3a2b16f323461af1ca03316af49aa9b11c584d82',
    'new_appF_D_r1.tex': 'f971ddb273ee341064b5144f79b2e20f259a6b6b',
    'new_ch01_E_r1.tex': '67d26c08d2b13057f3619b42a4861034deeaf113',
    'new_ch01_F_r1.tex': 'f0ca72e2be130b4baceb1b06d209ab0189f6451f',
    'new_ch01_I_r1.tex': 'e26a328751290b17fc71086be18478cb2bea394b',
    # superseded r1 new blocks: read only for the r1->r2 stale controls
    'new_ch04_A_r1.tex': 'c5b3510cf7ed824198201d4218b9eedb96012f50',
    'new_ch01_B_r1.tex': '93c5a124bb0d1ba3d4055a8ca4983d9850966e15',
}

EDITS = [
    # repo path, tag, old src, new src, (first, last) 1-based PRE lines, stale phrases (each exactly once in PRE)
    ('chapters/ch04-vierbein-emergence.tex', 'item1-ch04-A', 'old_ch04_A_r1.tex', 'new_ch04_A_r2.tex', (269, 274),
     [rb'Chapters~8' + CRLF + rb'and~11 compute pieces of it', rb'the Einstein--Hilbert term from the']),
    ('chapters/ch01-geometrogenesis.tex', 'item4-ch01-E', 'old_ch01_E_r1.tex', 'new_ch01_E_r1.tex', (268, 268),
     [rb'(Problem~\ref{sec:status-B})']),
    ('chapters/ch01-geometrogenesis.tex', 'item4-ch01-I', 'old_ch01_I_r1.tex', 'new_ch01_I_r1.tex', (279, 280),
     [rb'in Problem~\ref{sec:status-I}']),
    ('chapters/ch01-geometrogenesis.tex', 'item2-ch01-B', 'old_ch01_B_r1.tex', 'new_ch01_B_r2.tex', (307, 310),
     [rb'The same conserved extra tensor']),
    ('chapters/ch01-geometrogenesis.tex', 'item3-ch01-F', 'old_ch01_F_r1.tex', 'new_ch01_F_r1.tex', (330, 332),
     [rb'Chapter~17' + CRLF + rb'lists what would falsify', rb'Chapter~16 restates']),
    ('chapters/appF-field-equation.tex', 'item2-appF-C', 'old_appF_C_r1.tex', 'new_appF_C_r1.tex', (1, 1),
     [rb'Plus a Conserved Extra Tensor']),
    ('chapters/appF-field-equation.tex', 'item2-appF-D', 'old_appF_D_r1.tex', 'new_appF_D_r1.tex', (92, 94),
     [rb'plus a divergenceless']),
]

# r1 wording superseded in r2: must be present in the r1 block (control) and absent from the r2 block and POST
R1_STALE = {
    'item1-ch04-A': ('new_ch04_A_r1.tex', [rb'it does not determine the form of the entropic stress',
                                           rb'Theorem~\ref{thm:conservation} of Chapter~\ref{ch:conservation} gives']),
    'item2-ch01-B': ('new_ch01_B_r1.tex', [rb'(Theorem~\ref{thm:conservation}), sources',
                                           rb'is established' + b'\n' + rb'only jointly']),
}
# r2 wording that must be present exactly once in the r2 block and in POST
R2_MARK = {
    'item1-ch04-A': [rb'without evaluating it, and Theorem~\ref{thm:conservation} gives, under',
                     rb'variation of the mutual-information potential,~\eqref{eq:Tent-var},'],
    'item2-ch01-B': [rb'under the hypotheses of Theorem~\ref{thm:conservation}, only jointly'],
}


def readpin(name):
    data = open(os.path.join(D, name), 'rb').read()
    if name in R1_PINS:
        h = hashlib.sha1(data).hexdigest()
        assert h == R1_PINS[name], '%s: r1 block drifted (%s)' % (name, h)
    return data


def crlf_block(src):
    s = src.replace(CRLF, b'\n')
    eol = s.endswith(b'\n')
    s = s.rstrip(b'\n') + (b'\n' if eol else b'')
    return s.replace(b'\n', CRLF)


def lines_slice(data, first, last, eof=False):
    ls = data.split(CRLF)
    return CRLF.join(ls[first - 1:last]) + (b'' if eof else CRLF)


def stale_guard(data, phrases):
    return [p for p in phrases if p in data]


def run(verbose=True):
    for n in R1_PINS:
        readpin(n)
    if verbose:
        print('r1 block pins: %d/%d OK' % (len(R1_PINS), len(R1_PINS)))
    pres, posts = {}, {}
    for rp, (pin, length, _) in FILES.items():
        pres[rp] = pk.read(rp, sha1=pin, length=length)
        posts[rp] = pres[rp]
    for rp, tag, old_f, new_f, (a, b), stale in EDITS:
        pre = pres[rp]
        old = crlf_block(readpin(old_f))
        new_src = readpin(new_f)
        new = crlf_block(new_src)
        eof = not old.endswith(CRLF)
        assert eof == (not new.endswith(CRLF)), tag + ': old/new EOF form differ'
        if eof:
            assert pre.endswith(old), tag + ': EOF block is not the end of PRE'
        assert lines_slice(pre, a, b, eof) == old, '%s: old block is not PRE lines %d-%d' % (tag, a, b)
        assert pre.count(old) == 1, tag + ': old block not exactly once in PRE'
        for p in stale:
            assert pre.count(p) == 1, '%s: stale phrase not exactly once in PRE: %r' % (tag, p)
        assert stale_guard(pre, stale) == stale, tag + ': stale guard DEAD on PRE'
        cur = posts[rp]
        assert cur.count(old) == 1
        nxt = pk.replace_once(cur, old, new)
        left = stale_guard(nxt, stale)
        assert not left, '%s: stale text survives: %r' % (tag, left)
        try:
            pk.replace_once(nxt, old, new)
            twice = 'DEAD'
        except (AssertionError, ValueError):
            twice = 'FIRED'
        assert twice == 'FIRED', tag + ': exactly-once control DEAD'
        assert nxt.count(new) == 1
        assert cur[:cur.index(old)] == nxt[:nxt.index(new)]
        assert cur[cur.index(old) + len(old):] == nxt[nxt.index(new) + len(new):]
        extra = ''
        if tag in R1_STALE:
            r1f, phr = R1_STALE[tag]
            r1src = readpin(r1f)
            ctrl = stale_guard(r1src, phr)
            assert ctrl == phr, tag + ': r1->r2 stale control DEAD on r1 block'
            assert not stale_guard(new_src, phr), tag + ': r1 wording survives in r2 block'
            assert not stale_guard(nxt.replace(CRLF, b'\n'), phr), tag + ': r1 wording survives in POST'
            for mk in R2_MARK[tag]:
                assert new_src.count(mk) == 1, '%s: r2 marker not once in block: %r' % (tag, mk)
                assert nxt.count(mk) == 1, '%s: r2 marker not once in POST: %r' % (tag, mk)
            extra = ', r1->r2 stale ctrl FIRED (%d), r1 wording gone, r2 markers %d/%d' % (
                len(phr), len(R2_MARK[tag]), len(R2_MARK[tag]))
        posts[rp] = nxt
        if verbose:
            print('-- %s  %s  PRE lines %d-%d%s  OLD %d B sha1 %s  NEW %s %d B sha1 %s  stale-ctrl FIRED, stale gone, '
                  'exactly-once ctrl %s, POST lines %d-%d%s'
                  % (tag, rp, a, b, ' (EOF)' if eof else '', len(old), pk.sha1(old), new_f, len(new), pk.sha1(new),
                     twice, pk.line_of(nxt, nxt.index(new)),
                     pk.line_of(nxt, nxt.index(new)) + new.count(CRLF) - (0 if eof else 1), extra))
    res = []
    for rp, (pin, length, out_f) in FILES.items():
        pre, post = pres[rp], posts[rp]
        open(os.path.join(D, out_f), 'wb').write(post)
        if verbose:
            print('== %s' % rp)
            print('PRE   sha1 %s  %d B' % (pk.sha1(pre), len(pre)))
            print('POST  sha1 %s  %d B  (delta %+d B)  -> %s' % (pk.sha1(post), len(post), len(post) - len(pre), out_f))
        res.append((rp, pre, post, out_f))
    return res


if __name__ == '__main__':
    run()
