# build245_payload_r3.py -- item 245 round 3 (M1): construct the M1-corrected manuscript
# payload block BYTE-FROM-BYTE from two existing auditable records, retyping nothing.
#
# Sources (both read-only in this script):
#   proposal-r2.md  L372-L395  the round-2 payload block (fence at L371 / L396)
#   review-r2.md    L223-L226  the review's "currently" block  (= round-2 payload L18-L21)
#   review-r2.md    L232-L235  the review's "with" block       (= round-3 payload L18-L21)
#
# The round-3 block is assembled as:  round2[1..17] + review_after[1..4] + round2[22..24].
# Every assertion below has an injected positive control in check245_margin_r3.py; the
# assertions here are the construction-time guards.
#
# NO COMPILATION is performed or claimed here (review-r2 F9: the compile-level 2pt Overfull
# scan is the integrator's obligation).  This script writes bytes only.
#
# Run:  python -I -X utf8 build245_payload_r3.py
import hashlib
import sys

R2 = 'proposal-r2.md'
R2_LO, R2_HI = 372, 395          # 1-based inclusive, inside the ```latex fence at L371 / L396
RV = 'review-r2.md'
RV_BEFORE_LO, RV_BEFORE_HI = 223, 226
RV_AFTER_LO, RV_AFTER_HI = 232, 235
OLD_SHA1 = '7bdbaa896ed8da2c6e03e6c34233933f7f4c3592'
OLD_BYTES = 1688
OLD_LINES = 24
OUT = 'payload_r3.tex'
LF = b'\n'
CR = b'\r'

# The exact text the review prescribes inserting after "not available: ".
# Raw bytes literal: no Python escape processing, so backslashes survive verbatim.
INSERT = b'for non-integer \\(a\\) '
ANCHOR_PHRASE = b'not available: '
# Backslash characters carried by INSERT: one in "\( " and one in "\)".  Counted, not assumed.
INSERT_BS = INSERT.count(b'\\')
# The OPTIONAL enrichment sentence the review marked "not required".  It must be ABSENT.
ENRICH = b'At \\(a=0,1\\) the reflection coefficient'


def p(*a):
    print(*a)
    sys.stdout.flush()


def fenced(path, lo, hi, tag):
    raw = open(path, 'rb').read()
    lines = raw.split(LF)
    assert len(lines) >= hi, (path, len(lines), hi)
    assert lines[lo - 2].strip() == b'```latex', (tag, 'open fence', repr(lines[lo - 2]))
    assert lines[hi].strip() == b'```', (tag, 'close fence', repr(lines[hi]))
    blk = LF.join(lines[lo - 1:hi])
    return blk, lines


def main():
    p('=== (0) round-2 payload block, extracted from ' + R2 + ' L' +
      str(R2_LO) + '-L' + str(R2_HI) + ' ===')
    r2, r2lines = fenced(R2, R2_LO, R2_HI, 'r2')
    sha2 = hashlib.sha1(r2).hexdigest()
    p('bytes = ' + str(len(r2)) + '   lines = ' + str(r2.count(LF) + 1) +
      '   sha1 = ' + sha2)
    p('contains CR (0x0d): ' + str(CR in r2) + '   ends with LF: ' + str(r2.endswith(LF)))
    assert sha2 == OLD_SHA1, ('round-2 pin drift', sha2, OLD_SHA1)
    assert len(r2) == OLD_BYTES, (len(r2), OLD_BYTES)
    assert r2.count(LF) + 1 == OLD_LINES, (r2.count(LF) + 1, OLD_LINES)
    assert CR not in r2 and not r2.endswith(LF)
    p('ROUND-2 PIN CONFIRMED (sha1 ' + OLD_SHA1[:12] + '... / ' + str(OLD_BYTES) +
      ' B / ' + str(OLD_LINES) + ' lines).  Per review-r2 this pin is VOID for integration.')

    p('')
    p('=== (1) review-r2 before/after blocks ===')
    before, _ = fenced(RV, RV_BEFORE_LO, RV_BEFORE_HI, 'rv-before')
    after, _ = fenced(RV, RV_AFTER_LO, RV_AFTER_HI, 'rv-after')
    p('before: ' + str(len(before)) + ' B, ' + str(before.count(LF) + 1) + ' lines, sha1 ' +
      hashlib.sha1(before).hexdigest()[:16])
    p('after : ' + str(len(after)) + ' B, ' + str(after.count(LF) + 1) + ' lines, sha1 ' +
      hashlib.sha1(after).hexdigest()[:16])

    r2_pl = r2.split(LF)
    assert len(r2_pl) == OLD_LINES, len(r2_pl)
    p('')
    p('=== (2) the review before-block IS round-2 payload lines 18-21 ===')
    seg = LF.join(r2_pl[17:21])
    p('round2 L18-L21 sha1 = ' + hashlib.sha1(seg).hexdigest()[:16] +
      '   review before sha1 = ' + hashlib.sha1(before).hexdigest()[:16])
    assert seg == before, 'review before-block does not match round-2 payload lines 18-21'
    p('MATCH (byte-exact).  The review quotes the round-2 payload faithfully.')

    p('')
    p('=== (3) assemble the round-3 block ===')
    out_pl = r2_pl[:17] + after.split(LF) + r2_pl[21:]
    assert len(out_pl) == OLD_LINES, ('line count changed', len(out_pl))
    r3 = LF.join(out_pl)
    p('bytes = ' + str(len(r3)) + '   lines = ' + str(r3.count(LF) + 1) +
      '   sha1 = ' + hashlib.sha1(r3).hexdigest())
    p('delta vs round 2 = ' + str(len(r3) - len(r2)) + ' bytes, line count unchanged')

    p('')
    p('=== (4) the delta is EXACTLY the prescribed insertion, once ===')
    # Normalise newlines to single spaces so the reflow is invisible to the string test.
    n2 = r2.replace(LF, b' ')
    n3 = r3.replace(LF, b' ')
    assert n2.count(ANCHOR_PHRASE) == 1, ('anchor phrase count', n2.count(ANCHOR_PHRASE))
    assert n3.count(ANCHOR_PHRASE) == 1
    expect_n3 = n2.replace(ANCHOR_PHRASE, ANCHOR_PHRASE + INSERT, 1)
    assert n3 == expect_n3, 'normalised round-3 block != round-2 block + one insertion'
    p('normalised round-3 == normalised round-2 with ONE occurrence of "' +
      INSERT.decode() + '" inserted after "' + ANCHOR_PHRASE.decode() + '"')
    p('inserted text length = ' + str(len(INSERT)) + ' bytes'
      '  (phrase "for non-integer \\(a\\)" = ' + str(len(INSERT) - 1) +
      ' bytes + 1 separating space).  review-r2 L238 calls the insertion "21-character";'
      ' that count is the phrase without its separating space, so the byte delta is ' +
      str(len(INSERT)) + '.')
    p('occurrences of the inserted text in the round-3 block: ' + str(n3.count(INSERT)))
    assert n3.count(INSERT) == 1, n3.count(INSERT)

    p('')
    p('=== (5) the OPTIONAL enrichment sentence is NOT added (review marked it not required) ===')
    p('occurrences of the enrichment fragment: ' + str(n3.count(ENRICH)))
    assert ENRICH not in n3, 'the optional enrichment sentence was added; it is not required'
    p('ABSENT, as required.  The minimal insertion is the smallest accurate record.')

    p('')
    p('=== (6) lines outside the 18-21 window are byte-identical to round 2 ===')
    changed = [k + 1 for k in range(OLD_LINES) if r2_pl[k] != out_pl[k]]
    p('payload lines that CHANGED: ' + ', '.join(str(c) for c in changed))
    for k in changed:
        assert 18 <= k <= 21, ('change outside the review window', k)
    for k in range(OLD_LINES):
        if 17 <= k <= 20:
            continue
        assert r2_pl[k] == out_pl[k], ('unexpected change at payload line', k + 1)
    p('every changed line lies inside the review window 18-21; the other ' +
      str(OLD_LINES - len(changed)) + ' lines are byte-identical.')

    p('')
    p('=== (7) backslash-survival guard (payload-escape-eating memory note) ===')
    nb2 = r2.count(b'\\')
    nb3 = r3.count(b'\\')
    p('backslashes: round-2 ' + str(nb2) + ' -> round-3 ' + str(nb3) +
      '  (delta ' + str(nb3 - nb2) + ', INSERT carries ' + str(INSERT_BS) + ')')
    assert nb3 - nb2 == INSERT_BS, ('backslash count delta', nb3 - nb2, INSERT_BS)
    assert CR not in r3, 'CR byte appeared in the payload'
    p('no CR byte; backslash count accounts for the insertion exactly.')

    p('')
    p('=== (8) write ' + OUT + ' (no CR, no trailing LF, UTF-8 without BOM) ===')
    assert not r3.startswith(b'\xef\xbb\xbf'), 'BOM present'
    r3.decode('utf-8')
    open(OUT, 'wb').write(r3)
    back = open(OUT, 'rb').read()
    assert back == r3, 'write/read mismatch'
    p('wrote ' + str(len(back)) + ' bytes, sha1 ' + hashlib.sha1(back).hexdigest())
    p('')
    p('NEW ROUND-3 PINS:  sha1 ' + hashlib.sha1(r3).hexdigest() +
      '   bytes ' + str(len(r3)) + '   lines ' + str(r3.count(LF) + 1) +
      '   CR 0   no trailing LF')
    p('BUILD OK')


if __name__ == '__main__':
    main()