# -*- coding: utf-8 -*-
"""Generator for the 321 round-2 payload: guards + positive controls + canonical splice + out-of-repo cert.

Usage (from the repository root):
    python -I proposals/321-a-c2-spectral-bound/make_payload_r2.py

Touches no repository file.  The compile certificate is built in a throwaway directory
OUTSIDE the repository and removed afterwards (CLAUDE.md: no builds inside the repository).
"""
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk  # noqa: E402

TARGET = 'chapters/appH-microscopic-proofs.tex'
# PRE pins: re-verified against the live tree at the start of round 2 (this session).
PRE_SHA1 = '7f8eb7e16ceaa95ea97631bae9e01908091c1a23'
PRE_LEN = 1804399
ANCHOR = (r'\paragraph{Overall sign of the tree-level transfer of the quartic term '
          r'on a constant background (not closure).}').encode('ascii')
CLOSER = b'PROGRAMME CONDITIONAL.\r\n\r\n'


def main():
    pre = pk.read(TARGET, sha1=PRE_SHA1, length=PRE_LEN)
    print('PRE   %s  sha1 %s  %d B' % (TARGET, pk.sha1(pre), len(pre)))
    assert pre.count(ANCHOR) == 1, 'anchor occurs %d times' % pre.count(ANCHOR)
    i = pre.index(ANCHOR)
    assert pre[i - 4:i] == b'\r\n\r\n', 'anchor not preceded by a CRLF blank line'
    print('anchor unique at byte %d (line %d), preceded by a blank line' % (i, pk.line_of(pre, i)))

    src = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()
    pay = pk.to_crlf_payload(src)
    print('SRC   sha1 %s  %d B' % (pk.sha1(src), len(src)))
    print('INS   sha1 %s  %d B  CRLF=%d' % (pk.sha1(pay), len(pay), pay.count(pk.CRLF)))

    cfg = pk.GuardConfig(
        start=b'\\paragraph{',
        closer=CLOSER,
        closer_token=b'PROGRAMME CONDITIONAL',
        ascii_only=True,
        max_inline=90,
        closure_check=True,
        escape_checks=True,
        allow_inline_split=False,
    )
    pk.check_payload(pay, cfg, verbose=True)

    diff = pk.escape_survival(src, pay)
    assert not diff, ('backslash-command multiset differs between source and payload: %r' % diff)
    print('escape-survival: identical backslash-command multiset (item-144 guard)')

    post = pk.splice_before(pre, ANCHOR, pay)
    pk.splice_report(pre, pay, post, ANCHOR)
    out = os.path.join(HERE, 'appH-spliced-r2.tex')
    open(out, 'wb').write(post)
    print('wrote spliced candidate (proposal folder, not the manuscript): %s' % out)

    scratch = tempfile.mkdtemp(prefix='payload-cert-321r2-')
    try:
        ok, _ = pk.compile_cert(scratch, {TARGET: post}, probes=[
            'Exact lattice reduction of the first-order mean number',
            'compactly supported cuts (not closure)',
        ], tag='cert321r2')
    finally:
        import shutil
        shutil.rmtree(scratch, ignore_errors=True)
    print('CERT ' + ('PASS' if ok else 'FAIL'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())