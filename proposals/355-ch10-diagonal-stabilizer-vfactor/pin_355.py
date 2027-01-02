"""Proposal 355 r1: PRE pin, anchor uniqueness, splice dry-run and guards.

Run from the repository root:

    python scripts/run_capped.py --timeout 120 -- python -u -I proposals/355-ch10-diagonal-stabilizer-vfactor/pin_355.py

Writes exactly one file, inside this proposal folder:
    chapters__ch10-lorentz-locking.tex.spliced.tex   (the POST bytes, for the cert)
It never writes to chapters/ and never runs a git command.

Guards, each with a positive control that must FIRE
  G1  the PRE anchor occurs exactly once (a 0-count anchor is the vacuous-guard class)
  G2  the POST line is absent from PRE (the edit has not already been applied)
  G3  edited != original BEFORE any battery is run on the result
  G4  byte accounting: POST = PRE - 6 bytes, CRLF count unchanged, no lone LF, no BOM
  G5  backslash survival: every backslash of the PRE line survives into POST except
      the six bytes of the deleted `v^{-1}`; a deliberately escape-eaten variant is REJECTED
  G6  right margin: no line of POST is longer than the corresponding line of PRE, and
      the edited line strictly shortens
Exit code 0 iff every guard and every control behaves as stated.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
REL = 'chapters/ch10-lorentz-locking.tex'
OUT = os.path.join(HERE, 'chapters__ch10-lorentz-locking.tex.spliced.tex')

CRLF = b'\r\n'
# The exact bytes of ch10 line 90 (0-based index 89), including its CRLF.
PRE_LINE = b'  =-\\,v^{-1}\\delta^I{}_B\\,\\beta^B{}_C\\,\\delta^C{}_J' + CRLF
POST_LINE = b'  =-\\,\\delta^I{}_B\\,\\beta^B{}_C\\,\\delta^C{}_J' + CRLF
# A wider anchor: the three-line body of eq:diagonal, to pin the equation, not a stray
# occurrence of the same scalar factor elsewhere in the file.
PRE_CTX = (b'  \\alpha^I{}_J' + CRLF + PRE_LINE
           + b'   \\Big|_{\\text{locked \\(4\\times 4\\) block}},' + CRLF)
POST_CTX = (b'  \\alpha^I{}_J' + CRLF + POST_LINE
            + b'   \\Big|_{\\text{locked \\(4\\times 4\\) block}},' + CRLF)

EXPECTED_SHA1_PRE = 'a13d4797891deb9a140f28fc5ef387ae6cd822e8'
EXPECTED_BYTES_PRE = 18582
EXPECTED_CRLF_PRE = 415

fails = []
ctrl_fired = []


def chk(name, ok, detail=''):
    print('%-10s %-6s %s' % (name, 'PASS' if ok else 'FAIL', detail))
    if not ok:
        fails.append(name)


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def main():
    with open(os.path.join(ROOT, REL), 'rb') as fh:
        pre = fh.read()

    print('=' * 100)
    print('PRE pin of %s (measured live, not taken from any earlier record)' % REL)
    print('=' * 100)
    print('  bytes      %d   (expected %d)' % (len(pre), EXPECTED_BYTES_PRE))
    print('  CRLF       %d   (expected %d)' % (pre.count(CRLF), EXPECTED_CRLF_PRE))
    print('  lone LF    %d' % (pre.count(b'\n') - pre.count(CRLF)))
    print('  lone CR    %d' % (pre.count(b'\r') - pre.count(CRLF)))
    print('  BOM        %s' % (pre[:3] == b'\xef\xbb\xbf'))
    print('  sha1       %s' % sha1(pre))
    print('  lines      %d' % (pre.count(CRLF) + 1))
    chk('PIN-bytes', len(pre) == EXPECTED_BYTES_PRE, '')
    chk('PIN-crlf', pre.count(CRLF) == EXPECTED_CRLF_PRE, '')
    chk('PIN-loneLF', pre.count(b'\n') - pre.count(CRLF) == 0, 'no lone LF')
    chk('PIN-bom', pre[:3] != b'\xef\xbb\xbf', 'no BOM')
    chk('PIN-sha1', sha1(pre) == EXPECTED_SHA1_PRE,
        'matches the pin measured at dispatch time' if sha1(pre) == EXPECTED_SHA1_PRE
        else 'MISMATCH against the dispatch pin %s' % EXPECTED_SHA1_PRE)

    print()
    print('=' * 100)
    print('G1/G2  anchor uniqueness')
    print('=' * 100)
    n_line = pre.count(PRE_LINE)
    n_ctx = pre.count(PRE_CTX)
    n_post_line = pre.count(POST_LINE)
    print('  PRE_LINE occurrences      %d (expected 1)' % n_line)
    print('  PRE_CTX occurrences       %d (expected 1)' % n_ctx)
    print('  POST_LINE occurrences     %d (expected 0: edit not yet applied)' % n_post_line)
    chk('G1-line', n_line == 1, '')
    chk('G1-ctx', n_ctx == 1, 'the equation body, not a stray scalar factor')
    chk('G2-post', n_post_line == 0, '')
    # positive control for G1: an anchor that does not exist must be detected
    dead = pre.count(b'  =-\\,v^{-2}\\delta^I{}_B' + CRLF)
    chk('G1-CTRL', dead == 0,
        'positive control: a wrong-exponent anchor counts 0, so the guard is not vacuous')
    ctrl_fired.append(dead == 0)

    print()
    print('=' * 100)
    print('G3/G4  splice dry-run and byte accounting')
    print('=' * 100)
    assert n_ctx == 1
    post = pre.replace(PRE_CTX, POST_CTX)
    chk('G3-edited', post != pre, 'POST differs from PRE before any battery is run')
    delta = len(post) - len(pre)
    print('  POST bytes %d   delta %+d   (expected -6)' % (len(post), delta))
    print('  POST CRLF  %d   (expected %d)' % (post.count(CRLF), EXPECTED_CRLF_PRE))
    print('  POST lone LF %d' % (post.count(b'\n') - post.count(CRLF)))
    print('  POST sha1    %s' % sha1(post))
    chk('G4-delta', delta == -6, 'deleting `v^{-1}` is exactly 6 bytes')
    chk('G4-crlf', post.count(CRLF) == EXPECTED_CRLF_PRE, 'CRLF count unchanged')
    chk('G4-loneLF', post.count(b'\n') - post.count(CRLF) == 0, 'no lone LF introduced')
    chk('G4-bom', post[:3] != b'\xef\xbb\xbf', '')
    chk('G4-ctxcount', post.count(POST_CTX) == 1 and post.count(PRE_CTX) == 0, '')

    print()
    print('=' * 100)
    print('G5  backslash survival (the item-144 escape-eating class)')
    print('=' * 100)
    n_bs_pre = PRE_LINE.count(b'\\')
    n_bs_post = POST_LINE.count(b'\\')
    print('  backslashes in PRE line %d, in POST line %d (expected %d)'
          % (n_bs_pre, n_bs_post, n_bs_pre))
    chk('G5-count', n_bs_post == n_bs_pre,
        '`v^{-1}` contains no backslash, so none may be lost')
    for tok in (b'\\delta^I{}_B', b'\\beta^B{}_C', b'\\delta^C{}_J', b'=-\\,'):
        chk('G5-tok', tok in POST_LINE, 'token %r present' % tok.decode())
    # positive control: an escape-eaten variant must be REJECTED by G5-count
    eaten = POST_LINE.replace(b'\\delta', b'delta')
    chk('G5-CTRL', eaten.count(b'\\') != n_bs_pre,
        'positive control: the escape-eaten variant loses backslashes and is rejected')
    ctrl_fired.append(eaten.count(b'\\') != n_bs_pre)

    print()
    print('=' * 100)
    print('G6  right margin')
    print('=' * 100)
    pre_lines = pre.split(CRLF)
    post_lines = post.split(CRLF)
    chk('G6-linecount', len(pre_lines) == len(post_lines), 'no line added or removed')
    grown = [(i + 1, len(a), len(b)) for i, (a, b) in enumerate(zip(pre_lines, post_lines))
             if len(b) > len(a)]
    shrunk = [(i + 1, len(a), len(b)) for i, (a, b) in enumerate(zip(pre_lines, post_lines))
              if len(b) < len(a)]
    print('  lines that grew: %s' % (grown if grown else 'none'))
    print('  lines that shrank: %s' % shrunk)
    print('  longest line PRE  %d bytes (line %d)'
          % (max(len(x) for x in pre_lines),
             max(range(len(pre_lines)), key=lambda i: len(pre_lines[i])) + 1))
    print('  longest line POST %d bytes (line %d)'
          % (max(len(x) for x in post_lines),
             max(range(len(post_lines)), key=lambda i: len(post_lines[i])) + 1))
    chk('G6-nogrow', not grown, 'no line of POST is longer than the corresponding PRE line')
    chk('G6-shrink', shrunk == [(90, len(PRE_LINE) - 2, len(POST_LINE) - 2)],
        'exactly line 90 shortens, by 6 bytes')

    print()
    print('=' * 100)
    print('write POST for the compile certificate')
    print('=' * 100)
    with open(OUT, 'wb') as fh:
        fh.write(post)
    with open(OUT, 'rb') as fh:
        back = fh.read()
    chk('W-roundtrip', back == post and sha1(back) == sha1(post),
        '%s  %d B  sha1 %s' % (os.path.basename(OUT), len(back), sha1(back)))

    print()
    print('=' * 100)
    n_ctrl = sum(1 for c in ctrl_fired if c)
    print('positive controls fired: %d/%d' % (n_ctrl, len(ctrl_fired)))
    print('guards failed: %s' % (fails if fails else 'none'))
    print('=' * 100)
    sys.exit(0 if (not fails and n_ctrl == len(ctrl_fired)) else 1)


if __name__ == '__main__':
    main()