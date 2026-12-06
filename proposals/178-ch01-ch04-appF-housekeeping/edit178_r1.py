#!/usr/bin/env python3
r"""Item 178 r1: byte-level replace-once housekeeping edits in ch01, ch04 and appF.

Run from the repository root (after mkblocks_r1.py):
    python proposals/178-ch01-ch04-appF-housekeeping/edit178_r1.py
Writes only ch01-spliced-r1.tex, ch04-spliced-r1.tex and appF-spliced-r1.tex inside the proposal folder.
"""
import os
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/178-ch01-ch04-appF-housekeeping'
CRLF = b'\r\n'

FILES = {
    # repo path: (PRE sha1, PRE bytes, spliced name)
    'chapters/ch01-geometrogenesis.tex': ('d823e999acd49774a63a10a13f3e9eec7de5baac', 16920, 'ch01-spliced-r1.tex'),
    'chapters/ch04-vierbein-emergence.tex': ('8c812aee6f8e70e9cdb58ece21240af65a2171e4', 19570, 'ch04-spliced-r1.tex'),
    'chapters/appF-field-equation.tex': ('1628b18ac23b1059d0539daef8734c987ef462aa', 3211, 'appF-spliced-r1.tex'),
}

EDITS = [
    # repo path, tag, old src, new src, (first, last) 1-based PRE lines, stale phrases (each exactly once in PRE)
    ('chapters/ch04-vierbein-emergence.tex', 'item1-ch04-A', 'old_ch04_A_r1.tex', 'new_ch04_A_r1.tex', (269, 274),
     [rb'Chapters~8' + CRLF + rb'and~11 compute pieces of it', rb'the Einstein--Hilbert term from the']),
    ('chapters/ch01-geometrogenesis.tex', 'item4-ch01-E', 'old_ch01_E_r1.tex', 'new_ch01_E_r1.tex', (268, 268),
     [rb'(Problem~\ref{sec:status-B})']),
    ('chapters/ch01-geometrogenesis.tex', 'item4-ch01-I', 'old_ch01_I_r1.tex', 'new_ch01_I_r1.tex', (279, 280),
     [rb'in Problem~\ref{sec:status-I}']),
    ('chapters/ch01-geometrogenesis.tex', 'item2-ch01-B', 'old_ch01_B_r1.tex', 'new_ch01_B_r1.tex', (307, 310),
     [rb'The same conserved extra tensor']),
    ('chapters/ch01-geometrogenesis.tex', 'item3-ch01-F', 'old_ch01_F_r1.tex', 'new_ch01_F_r1.tex', (330, 332),
     [rb'Chapter~17' + CRLF + rb'lists what would falsify', rb'Chapter~16 restates']),
    ('chapters/appF-field-equation.tex', 'item2-appF-C', 'old_appF_C_r1.tex', 'new_appF_C_r1.tex', (1, 1),
     [rb'Plus a Conserved Extra Tensor']),
    ('chapters/appF-field-equation.tex', 'item2-appF-D', 'old_appF_D_r1.tex', 'new_appF_D_r1.tex', (92, 94),
     [rb'plus a divergenceless']),
]


def crlf_block(src):
    """LF/CRLF source -> CRLF block. A source ending in a newline keeps exactly one final CRLF;
    a source without a final newline (end-of-file block) keeps none."""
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
    pres, posts = {}, {}
    for rp, (pin, length, _) in FILES.items():
        pres[rp] = pk.read(rp, sha1=pin, length=length)
        posts[rp] = pres[rp]
    for rp, tag, old_f, new_f, (a, b), stale in EDITS:
        pre = pres[rp]
        old = crlf_block(open(os.path.join(D, old_f), 'rb').read())
        new = crlf_block(open(os.path.join(D, new_f), 'rb').read())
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
        posts[rp] = nxt
        if verbose:
            print('-- %s  %s  PRE lines %d-%d%s  OLD %d B sha1 %s  NEW %d B sha1 %s  stale-ctrl FIRED, stale gone, '
                  'exactly-once ctrl %s, POST lines %d-%d'
                  % (tag, rp, a, b, ' (EOF)' if eof else '', len(old), pk.sha1(old), len(new), pk.sha1(new), twice,
                     pk.line_of(nxt, nxt.index(new)), pk.line_of(nxt, nxt.index(new)) + new.count(CRLF) - (0 if eof else 1)))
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
