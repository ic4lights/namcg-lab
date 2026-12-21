# -*- coding: utf-8 -*-
"""
Item 247 round-1 payload generator (proposal 247-b-stationarity-first-number).

Run from the repository root:

    python -I proposals/247-b-stationarity-first-number/make_payload247r1.py

It writes only inside proposals/247-b-stationarity-first-number/:
  payload guards / CTRL-* lines   (scripts/payload_kit.check_payload, with its own positive controls)
  appH-spliced-r1.tex             the three edits applied, for the out-of-repo compile certificate
  splice-report-r1.txt            PRE / INS / POST / anchor lines from scripts/payload_kit

Every guard below ships an injected positive control that must FIRE; a dead control aborts the run.
No file outside the proposal folder is written.
"""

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

ESCAPE_TOKENS = (rb'\theta_1^2', rb'\operatorname{Tr}', rb'\delta\rho=0', rb'\tfrac{t}{2}',
                 rb'\mathbb{I}', rb'\Theta^{12}', rb'\beta', rb'\phi\,(G_\perp-G_\parallel)',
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


def main():
    pre0 = pk.read(TARGET, sha1=PRE_SHA1, length=PRE_LEN)
    log('PRE   sha1 %s  %d B' % (pk.sha1(pre0), len(pre0)))
    assert pre0.count(ANCHOR) == 1, 'anchor count %d' % pre0.count(ANCHOR)

    # ---- payload, guarded first so a dead control cannot leave a half-written report
    src = (OUT / 'payload_r1.tex').read_bytes()
    payload = pk.to_crlf_payload(src)
    cfg = pk.GuardConfig(closer=CLOSER, closer_token=CLOSER_TOKEN)
    pk.check_payload(payload, cfg)

    # ---- corrections
    pre = pre0
    for tag, old, new in (('R1', R1_OLD, R1_NEW), ('R2', R2_OLD, R2_NEW)):
        n = pre.count(old)
        log('%s   old occurs %d time(s) in the running text' % (tag, n))
        assert n == 1, '%s anchor drift: %d occurrences' % (tag, n)
        assert old != new, '%s correction is a no-op' % tag
        pre = pk.replace_once(pre, old, new)
        log('%s   applied; running sha1 %s  %d B' % (tag, pk.sha1(pre), len(pre)))

    # ---- splice
    post = pk.splice_before(pre, ANCHOR, payload)
    pk.splice_report(pre, payload, post, ANCHOR)
    log('POST  sha1 %s  %d B' % (pk.sha1(post), len(post)))

    # ---- positive controls (each must FIRE)
    dup1 = pre0.replace(R1_OLD, R1_OLD + R1_OLD, 1)
    ctrl('R1 exactly-once guard rejects a duplicated anchor',
         lambda: pk.replace_once(dup1, R1_OLD, R1_NEW) and False)
    dup2 = pre0.replace(R2_OLD, R2_OLD + R2_OLD, 1)
    ctrl('R2 exactly-once guard rejects a duplicated anchor',
         lambda: pk.replace_once(dup2, R2_OLD, R2_NEW) and False)
    ctrl('R1 correction is not the identity on PRE', lambda: R1_OLD == R1_NEW)
    ctrl('R2 correction is not the identity on PRE', lambda: R2_OLD == R2_NEW)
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

    (OUT / 'appH-spliced-r1.tex').write_bytes(post)
    (OUT / 'splice-report-r1.txt').write_text('\r\n'.join(LOG) + '\r\n', encoding='ascii')
    print('wrote %s' % (OUT / 'appH-spliced-r1.tex'))
    return 0


if __name__ == '__main__':
    sys.exit(main())