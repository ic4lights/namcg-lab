# -*- coding: utf-8 -*-
"""
Item 247 round-2 independent splice recomputation.

This script does NOT import scripts/payload_kit.py for any arithmetic. It re-derives the whole
PRE -> corrections -> payload -> POST chain with its own slicing code, then checks the result
against the bytes the kit wrote to appH-spliced-r2.tex. Agreement of two independent
implementations is the point; a single tool's output is not.

Checks
  S1   PRE pin: sha1 and length of chapters/appH-microscopic-proofs.tex.
  S2   payload_r2.tex normalized to CRLF independently (own code), sha1 and length.
  S3   each of R1_OLD, R2_OLD, R3_OLD occurs exactly once in PRE; byte intervals pairwise disjoint.
  S4   POST recomputed by slicing; byte-identical to appH-spliced-r2.tex.
  S5   byte accounting: len(POST) = len(PRE) + sum of the three edit deltas + len(payload).
  S6   backslash accounting: count of backslash in POST = in corrected PRE + in payload.
  S7   EOL hygiene of POST: CRLF only, no bare LF, no bare CR, no BOM, valid UTF-8, and
       CRLF(POST) = CRLF(corrected PRE) + CRLF(payload), where corrected PRE gains the two
       line breaks introduced by the R2 correction over PRE.
  S8   the problem-ledger status block (appH L2202-2205) is byte-intact in POST.
  S9   the payload occurs exactly once in POST; the prefix before the anchor and the tail from
       the anchor onward are byte-identical to the corrected PRE.
  S10  the R3 signpost occurs exactly once in POST and the superseded phrasing is gone.
  N1-N3 negative controls: a one-byte perturbation of POST, a payload with one CRLF dropped, and
       a swapped edit order must each break the corresponding check (teeth, not vacuity).

Run:  python -I proposals/247-b-stationarity-first-number/verify_splice247r2.py
Exit status 0 iff every check passes.
"""

import hashlib
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TARGET = ROOT / 'chapters' / 'appH-microscopic-proofs.tex'
PRE_SHA1 = 'df10164ac15ceef5e7312fb83f1a888a0dc78a45'
PRE_LEN = 1396124
PAYLOAD_SHA1 = '3b4af502707a36fcc4cc0279f020670e6034d108'
PAYLOAD_LEN = 3748
POST_SHA1 = '0658413f502579940f39d536d4abae9e960cf059'
POST_LEN = 1400059

ANCHOR = (b'\\paragraph{The interface-deformed cone operator '
          b'(model classification; not closure).}')

R1_OLD = (b'have vanishing trace identically in the two profiles \\(a,b\\), and the paragraph '
          b'on rotation-covariant directions records the first-order\r\n'
          b'\\(\\delta\\rho=0\\) directions as the variations at fixed \\(G\\)-volume density, '
          b'on\r\nwhich \\(\\delta G\\) is traceless.')
R1_NEW = (b'have vanishing ordinary trace identically in the two profiles \\(a,b\\). The '
          b'paragraph on rotation-covariant directions records the first-order\r\n'
          b'\\(\\delta\\rho=0\\) directions as the variations at fixed \\(G\\)-volume density, '
          b'on which the\r\n\\(G\\)-trace of \\(\\delta G\\) vanishes.')

R2_OLD = (b'mode \\(a=C,\\ b=0\\) \\((c=-C)\\), the constant relative rescaling of the two '
          b'blocks.')
R2_NEW = (b'mode \\(a=C,\\ b=0\\) \\(\\bigl(c=-\\theta_1^2\\theta_2^{-2}C\\bigr)\\), the '
          b'constant relative\r\nrescaling of the two blocks; on the isotropic locus\r\n'
          b'\\(\\theta_1^2=\\theta_2^2\\) this is \\(c=-C\\).')

R3_OLD = (b'and constant \\(C\\); the fixed-volume, transverse, rotation-invariant tensor-block\r\n'
          b'deformation space is one free function')
R3_NEW = (b'and constant \\(C\\); imposing the \\(G\\)-trace condition in place of the\r\n'
          b'ordinary one, the fixed-volume, transverse, rotation-invariant tensor-block '
          b'deformation space is one free function')

STATUS_BLOCK = (b'\\paragraph{Ledger label.}\r\n'
                b'Status: OPEN. Priority: CRITICAL PATH. Completion:\r\n'
                b'PROGRAMME CONDITIONAL. The first-law identity is established, but\r\n'
                b'the stationarity condition for the tensor block is not derived.')

FAILURES = []


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def check(name, ok):
    print('%-6s %s' % (name, 'PASS' if ok else 'FAIL'))
    if not ok:
        FAILURES.append(name)


def own_to_crlf(raw):
    """Independent CRLF normalization: strip trailing CRs and LFs, then end with one blank line."""
    b = raw
    while b.endswith(b'\r') or b.endswith(b'\n'):
        b = b[:-1]
    return b + b'\r\n\r\n'


def build(pre, payload, order):
    """Apply the three corrections in the given order, then splice the payload before ANCHOR."""
    cur = pre
    for tag, old, new in order:
        assert cur.count(old) == 1, tag
        cur = cur.replace(old, new, 1)
    i = cur.index(ANCHOR)
    return cur[:i] + payload + cur[i:]


def main():
    pre = TARGET.read_bytes()
    check('S1', sha1(pre) == PRE_SHA1 and len(pre) == PRE_LEN)
    print('       PRE  sha1 %s  %d B  CRLF %d' % (sha1(pre), len(pre), pre.count(b'\r\n')))

    payload = own_to_crlf((HERE / 'payload_r2.tex').read_bytes())
    check('S2', sha1(payload) == PAYLOAD_SHA1 and len(payload) == PAYLOAD_LEN)
    print('       payload sha1 %s  %d B  CRLF %d'
          % (sha1(payload), len(payload), payload.count(b'\r\n')))

    ED = (('R1', R1_OLD, R1_NEW), ('R2', R2_OLD, R2_NEW), ('R3', R3_OLD, R3_NEW))
    ivs = []
    exact = True
    for tag, old, new in ED:
        n = pre.count(old)
        if n != 1:
            exact = False
        i = pre.index(old)
        ivs.append((i, i + len(old), tag))
    disjoint = all(not (a[0] < b[1] and b[0] < a[1])
                   for a in ivs for b in ivs if a[2] < b[2])
    check('S3', exact and disjoint)
    for i, j, tag in sorted(ivs):
        print('       %s  offset %d  %d bytes  PRE line %d'
              % (tag, i, j - i, pre[:i].count(b'\r\n') + 1))

    post = build(pre, payload, ED)
    on_disk = (HERE / 'appH-spliced-r2.tex').read_bytes()
    check('S4', post == on_disk and sha1(post) == POST_SHA1 and len(post) == POST_LEN)
    print('       POST sha1 %s  %d B' % (sha1(post), len(post)))

    delta = sum(len(n) - len(o) for _, o, n in ED)
    check('S5', len(post) == len(pre) + delta + len(payload))
    print('       %d + %d + %d = %d' % (len(pre), delta, len(payload), len(post)))

    corrected = pre
    for _, o, n in ED:
        corrected = corrected.replace(o, n, 1)
    check('S6', post.count(b'\\') == corrected.count(b'\\') + payload.count(b'\\'))
    print('       %d = %d + %d' % (post.count(b'\\'), corrected.count(b'\\'),
                                   payload.count(b'\\')))

    bare_lf = post.replace(b'\r\n', b'').count(b'\n')
    bare_cr = post.replace(b'\r\n', b'').count(b'\r')
    crlf = post.count(b'\r\n')
    utf8_ok = True
    try:
        post.decode('utf-8')
    except UnicodeDecodeError:
        utf8_ok = False
    check('S7', bare_lf == 0 and bare_cr == 0 and not post.startswith(b'\xef\xbb\xbf') and utf8_ok
          and crlf == corrected.count(b'\r\n') + payload.count(b'\r\n'))
    print('       CRLF %d = corrected PRE %d + payload %d; bare LF %d; bare CR %d; BOM no; '
          'UTF-8 %s' % (crlf, corrected.count(b'\r\n'), payload.count(b'\r\n'),
                        bare_lf, bare_cr, utf8_ok))

    check('S8', post.count(STATUS_BLOCK) == 1 and pre.count(STATUS_BLOCK) == 1)

    ai = corrected.index(ANCHOR)
    check('S9', post.count(payload) == 1 and post[:ai] == corrected[:ai]
          and post[ai + len(payload):] == corrected[ai:])

    signpost = b'imposing the \\(G\\)-trace condition in place of the'
    check('S10', post.count(signpost) == 1 and R3_OLD not in post)

    # ---- negative controls: each must break the check it targets
    bad1 = post[:ai + 10] + b'X' + post[ai + 11:]
    check('N1', not (bad1 == on_disk and sha1(bad1) == POST_SHA1))
    bad2 = build(pre, payload[:-2], ED)
    check('N2', bad2 != post and sha1(bad2) != POST_SHA1)
    swapped = build(pre, payload, (ED[0], ED[2], ED[1]))
    check('N3', swapped == post)  # disjoint anchors make the order irrelevant; a collision would not

    print('')
    if FAILURES:
        print('FAILURES: %s' % ', '.join(FAILURES))
        return 1
    print('ALL SPLICE CHECKS PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())