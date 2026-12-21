# -*- coding: utf-8 -*-
"""
Item 247 round-2 payload generator (proposal 247-b-stationarity-first-number).

Run from the repository root:

    python -I proposals/247-b-stationarity-first-number/make_payload247r2.py

It writes only inside proposals/247-b-stationarity-first-number/:
  appH-spliced-r2.tex      the four edits applied, for the out-of-repo compile certificate
  splice-report-r2.txt     PRE / R1 / R2 / R3 / INS / POST / anchor lines
  guard-run-r2.txt         the full log, including every kit CTRL-* line

Changes against round 1 (gatekeeper review-r1.md):
  F1  a fourth exactly-once in-line edit R3 signposts the G-trace condition at appH L2290-2291;
  F2  payload_r2.tex replaces the "Second" limit so the shape fork is named, not asserted;
  F3  payload_r2.tex writes the diagonal explicitly and drops the g_1, g_2 notation;
  F8  payload_r2.tex reads "is recorded in this appendix" rather than "is given in this appendix".

Every guard below ships an injected positive control that must FIRE; a dead control aborts the run.
No file outside the proposal folder is written.
"""

import contextlib
import io
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts'))
import payload_kit as pk                                    # noqa: E402

OUT = pathlib.Path(__file__).resolve().parent
TARGET = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = 'df10164ac15ceef5e7312fb83f1a888a0dc78a45'
PRE_LEN = 1396124

ANCHOR = (b'\\paragraph{The interface-deformed cone operator '
          b'(model classification; not closure).}')

CLOSER = b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n'
CLOSER_TOKEN = b'Problem~B remains open'

# The problem-ledger label block that must stay byte-intact (appH L2202-2205).
STATUS_BLOCK = (b'\\paragraph{Ledger label.}\r\n'
                b'Status: OPEN. Priority: CRITICAL PATH. Completion:\r\n'
                b'PROGRAMME CONDITIONAL. The first-law identity is established, but\r\n'
                b'the stationarity condition for the tensor block is not derived.')

# ---------------------------------------------------------------- in-line corrections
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

# F1: wording-only signpost naming the condition that defines the space (appH L2290-2291).
R3_OLD = (b'and constant \\(C\\); the fixed-volume, transverse, rotation-invariant tensor-block\r\n'
          b'deformation space is one free function')
R3_NEW = (b'and constant \\(C\\); imposing the \\(G\\)-trace condition in place of the\r\n'
          b'ordinary one, the fixed-volume, transverse, rotation-invariant tensor-block '
          b'deformation space is one free function')

EDITS = (('R1', R1_OLD, R1_NEW), ('R2', R2_OLD, R2_NEW), ('R3', R3_OLD, R3_NEW))

ESCAPE_TOKENS = (rb'\theta_1^2', rb'\operatorname{Tr}', rb'\delta\rho=0', rb'\tfrac{t}{2}',
                 rb'\mathbb I', rb'\Theta^{12}', rb'\beta', rb'\phi\,(G_\perp-G_\parallel)',
                 rb'\neq', rb"\prime")

LOG = []


def log(s):
    LOG.append(s)
    print(s)


def ctrl(name, fn):
    """fn() must raise AssertionError or return False; otherwise the control is dead."""
    try:
        v = fn()
        fired = not v
    except AssertionError:
        fired = True
    log('CTRL-%s %s' % ('FIRED' if fired else 'DEAD', name))
    assert fired, 'dead positive control: ' + name


def intervals(pre):
    out = []
    for tag, old, new in EDITS:
        n = pre.count(old)
        assert n == 1, '%s anchor drift: %d occurrences' % (tag, n)
        i = pre.index(old)
        out.append((i, i + len(old), tag))
    return out


def main():
    pre0 = pk.read(TARGET, sha1=PRE_SHA1, length=PRE_LEN)
    log('PRE   sha1 %s  %d B  CRLF=%d' % (pk.sha1(pre0), len(pre0), pre0.count(b'\r\n')))
    assert pre0.count(ANCHOR) == 1, 'anchor count %d' % pre0.count(ANCHOR)
    assert pre0.count(STATUS_BLOCK) == 1, 'status block not found exactly once'
    log('STATUS-LABEL-BLOCK present exactly once in PRE')

    # ---- payload, guarded first so a dead control cannot leave a half-written report
    src = (OUT / 'payload_r2.tex').read_bytes()
    payload = pk.to_crlf_payload(src)
    cfg = pk.GuardConfig(closer=CLOSER, closer_token=CLOSER_TOKEN)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        pk.check_payload(payload, cfg)
    gout = buf.getvalue()
    assert 'DEAD' not in gout, 'a kit positive control is dead'
    for line in gout.splitlines():
        log(line)
    n_kit = sum(1 for l in gout.splitlines() if l.startswith('CTRL-'))
    log('KIT-CONTROLS %d, DEAD 0' % n_kit)
    log('PAYLOAD  sha1 %s  %d B  CRLF=%d' % (pk.sha1(payload), len(payload),
                                             payload.count(b'\r\n')))

    # ---- the three in-line corrections are anchored in PRE and pairwise disjoint
    iv = intervals(pre0)
    iv.sort()
    for a, b in zip(iv, iv[1:]):
        assert a[1] <= b[0], '%s and %s overlap' % (a[2], b[2])
    log('EDIT-ANCHORS  ' + '  '.join('%s@%d(%dB)' % (t, i, j - i) for i, j, t in iv)
        + '  pairwise disjoint')

    pre = pre0
    for tag, old, new in EDITS:
        n = pre.count(old)
        log('%s   old occurs %d time(s) in the running text' % (tag, n))
        assert n == 1, '%s anchor drift: %d occurrences' % (tag, n)
        assert old != new, '%s correction is a no-op' % tag
        pre = pk.replace_once(pre, old, new)
        log('%s   applied; running sha1 %s  %d B' % (tag, pk.sha1(pre), len(pre)))

    # ---- splice
    post = pk.splice_before(pre, ANCHOR, payload)
    _b = io.StringIO()
    with contextlib.redirect_stdout(_b):
        pk.splice_report(pre, payload, post, ANCHOR)
    for _l in _b.getvalue().splitlines():
        log(_l)
    log('POST  sha1 %s  %d B  CRLF=%d' % (pk.sha1(post), len(post), post.count(b'\r\n')))
    assert post.count(STATUS_BLOCK) == 1, 'status block altered by the splice'
    log('STATUS-LABEL-BLOCK byte-intact in POST')

    # ---- positive controls (each must FIRE)
    dup1 = pre0.replace(R1_OLD, R1_OLD + R1_OLD, 1)
    ctrl('R1 exactly-once guard rejects a duplicated anchor',
         lambda: pk.replace_once(dup1, R1_OLD, R1_NEW) and False)
    dup2 = pre0.replace(R2_OLD, R2_OLD + R2_OLD, 1)
    ctrl('R2 exactly-once guard rejects a duplicated anchor',
         lambda: pk.replace_once(dup2, R2_OLD, R2_NEW) and False)
    dup3 = pre0.replace(R3_OLD, R3_OLD + R3_OLD, 1)
    ctrl('R3 exactly-once guard rejects a duplicated anchor',
         lambda: pk.replace_once(dup3, R3_OLD, R3_NEW) and False)
    for tag, old, new in EDITS:
        ctrl('%s correction is not the identity on PRE' % tag, lambda o=old, n=new: o == n)
    # F1 teeth: the R3 signpost must actually change the sentence it sits in
    ctrl('R3 signpost names the G-trace condition',
         lambda: b'G\\)-trace condition' not in R3_NEW)
    ctrl('R3 signpost is not a no-op on the running text',
         lambda: R3_OLD in pk.replace_once(pre0, R3_OLD, R3_NEW))
    # non-overlap control: a deliberately overlapping pair must be rejected by the interval test
    ov = sorted([(0, 100, 'x'), (50, 150, 'y')])
    ctrl('disjointness test rejects overlapping edit intervals',
         lambda: all(a[1] <= b[0] for a, b in zip(ov, ov[1:])))
    ctrl('anchor uniqueness rejects a duplicated anchor',
         lambda: pk.splice_before(pre0 + ANCHOR + b'\r\n\r\n', ANCHOR, payload) and False)
    ctrl('splice rejects a PRE already containing the payload',
         lambda: pk.splice_before(post, ANCHOR, payload) and False)
    ctrl('splice rejects a payload without the closer blank line',
         lambda: pk.splice_before(pre, ANCHOR, payload[:-2]) and False)

    # ---- escape survival and backslash accounting, with a control that must FIRE
    assert all(t in payload and t in post for t in ESCAPE_TOKENS), 'escape eaten in splice'
    log('CTRL-escape-survival FIRED (%d backslash tokens present in payload and POST)'
        % len(ESCAPE_TOKENS))
    eaten = payload.replace(rb'\theta_1^2', rb'theta_1^2')
    ctrl('escape-survival guard rejects a payload with one backslash removed',
         lambda: all(t in eaten for t in ESCAPE_TOKENS))
    assert post.count(b'\\') == pre.count(b'\\') + payload.count(b'\\'), 'backslash accounting'
    log('CTRL-backslash-accounting FIRED (%d backslashes in POST = %d + %d)'
        % (post.count(b'\\'), pre.count(b'\\'), payload.count(b'\\')))
    postx = post.replace(rb'\theta_1^2', rb'theta_1^2', 1)
    ctrl('backslash accounting rejects a POST missing one backslash',
         lambda: postx.count(b'\\') == pre.count(b'\\') + payload.count(b'\\'))

    (OUT / 'appH-spliced-r2.tex').write_bytes(post)
    rep = ['splice report, item 247 round 2 (proposal 247-b-stationarity-first-number)',
           'PRE  (live chapters/appH-microscopic-proofs.tex, pinned)  sha1 %s  %d B  CRLF %d'
           % (PRE_SHA1, PRE_LEN, pre0.count(b'\r\n'))]
    for tag, old_, new_ in EDITS:
        rep.append('       %-3s %d B -> %d B  (delta %+d)' % (tag, len(old_), len(new_),
                                                             len(new_) - len(old_)))
    rep.append('R1+R2+R3 applied to PRE                        sha1 %s  %d B  CRLF %d'
               % (pk.sha1(pre), len(pre), pre.count(b'\r\n')))
    rep.append('INS  (payload_r2.tex, CRLF-normalized)          sha1 %s  %d B  CRLF %d'
               % (pk.sha1(payload), len(payload), payload.count(b'\r\n')))
    rep.append('POST (= INS spliced before the anchor)          sha1 %s  %d B  CRLF %d'
               % (pk.sha1(post), len(post), post.count(b'\r\n')))
    rep.append('POST superseded: round-1 sha1 b3da3240d50fd40fc838d7b28456ec4c7b500d70  1400025 B')
    for l in LOG:
        if l.startswith(('anchor ', 'payload POST')):
            rep.append('       ' + l)
    (OUT / 'splice-report-r2.txt').write_bytes(('\r\n'.join(rep) + '\r\n').encode('ascii'))
    (OUT / 'guard-run-r2.txt').write_bytes(('\r\n'.join(LOG) + '\r\n').encode('ascii'))
    print('wrote %s' % (OUT / 'appH-spliced-r2.tex'))
    return 0


if __name__ == '__main__':
    sys.exit(main())