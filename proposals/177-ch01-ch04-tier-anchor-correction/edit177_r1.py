#!/usr/bin/env python3
r"""Item 177 r1: byte-level in-line corrections of ch01 L58-66 and ch04 L330-333.

Run from the repository root:  python proposals/177-ch01-ch04-tier-anchor-correction/edit177_r1.py
Writes only ch01-spliced-r1.tex and ch04-spliced-r1.tex inside the proposal folder.
"""
import os
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/177-ch01-ch04-tier-anchor-correction'
CRLF = b'\r\n'

EDITS = [
    # repo path, PRE sha1, PRE bytes, old src, new src, (first, last) 1-based PRE lines of old, spliced name,
    # stale phrases that must vanish (each must occur exactly once in PRE)
    ('chapters/ch01-geometrogenesis.tex', 'd7c1ca4e4652856dada16d7fa89738763f14ab77', None,
     'old_ch01_r1.tex', 'new_ch01_r1.tex', (58, 66), 'ch01-spliced-r1.tex',
     [rb'Those are theorems \emph{inside the framework}',
      rb'supplies an explicit',
      rb'tensor remains covariantly conserved']),
    ('chapters/ch04-vierbein-emergence.tex', 'd97143034e45f34740cbec47217ac2615bf4f35a', None,
     'old_ch04_r1.tex', 'new_ch04_r1.tex', (330, 333), 'ch04-spliced-r1.tex',
     [rb'What the book does derive,',
      rb'is the dynamics of' + CRLF + rb'the resulting Lorentzian metric.']),
]


def crlf_block(src):
    """LF or CRLF source -> CRLF block ending in exactly one CRLF (full lines, no blank-line closer)."""
    s = src.replace(CRLF, b'\n').rstrip(b'\n') + b'\n'
    return s.replace(b'\n', CRLF)


def lines_slice(data, first, last):
    ls = data.split(CRLF)
    return CRLF.join(ls[first - 1:last]) + CRLF


def stale_guard(data, phrases):
    return [p for p in phrases if p in data]


def run(verbose=True):
    results = []
    for rp, pin, length, old_f, new_f, (a, b), out_f, stale in EDITS:
        pre = pk.read(rp, sha1=pin, length=length)
        old = crlf_block(open(os.path.join(D, old_f), 'rb').read())
        new = crlf_block(open(os.path.join(D, new_f), 'rb').read())
        assert lines_slice(pre, a, b) == old, '%s: old block is not PRE lines %d-%d' % (rp, a, b)
        assert pre.count(old) == 1
        for p in stale:
            assert pre.count(p) == 1, '%s: stale phrase not exactly once in PRE: %r' % (rp, p)
        # stale-text positive control: the guard fires on PRE
        fired = stale_guard(pre, stale)
        assert fired == stale, 'stale guard DEAD on PRE'
        post = pk.replace_once(pre, old, new)
        left = stale_guard(post, stale)
        assert not left, '%s: stale text survives in POST: %r' % (rp, left)
        # exactly-once control: replacing a second time must fail
        try:
            pk.replace_once(post, old, new)
            twice = 'DEAD'
        except AssertionError:
            twice = 'FIRED'
        assert twice == 'FIRED'
        assert post.count(new) == 1
        assert pre[:pre.index(old)] == post[:post.index(new)]
        assert pre[pre.index(old) + len(old):] == post[post.index(new) + len(new):]
        open(os.path.join(D, out_f), 'wb').write(post)
        if verbose:
            print('== %s' % rp)
            print('PRE   sha1 %s  %d B  lines %d' % (pk.sha1(pre), len(pre), pre.count(b'\n')))
            print('OLD   sha1 %s  %d B  PRE lines %d-%d' % (pk.sha1(old), len(old), a, b))
            print('NEW   sha1 %s  %d B  CRLF=%d' % (pk.sha1(new), len(new), new.count(CRLF)))
            print('POST  sha1 %s  %d B  lines %d  (delta %+d B)' % (pk.sha1(post), len(post), post.count(b'\n'), len(post) - len(pre)))
            print('POST new block lines %d-%d' % (pk.line_of(post, post.index(new)), pk.line_of(post, post.index(new)) + new.count(CRLF) - 1))
            print('CTRL-FIRED stale-text on PRE (%d phrases); POST stale count 0' % len(fired))
            print('CTRL-%s exactly-once (second replace rejected)' % twice)
            print('wrote %s/%s' % (D, out_f))
        results.append((rp, pre, old, new, post, out_f))
    return results


if __name__ == '__main__':
    run()
