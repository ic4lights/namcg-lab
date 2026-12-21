"""Assemble proposal-r3.md from _r3_part1/2/3.md, splicing payload_r3.tex byte-exactly.

The payload block is NOT retyped: the literal token @@PAYLOAD_BLOCK@@ in _r3_part3.md is replaced by the
bytes of payload_r3.tex, so the fenced block in proposal-r3.md is byte-identical to the canonical file by
construction. Guards: the token must occur exactly once; the assembled file must contain no CR; the fence
block re-extracted from the assembled file must hash to the round-3 pin.
"""
import hashlib, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda n: os.path.join(HERE, n)

PARTS = ['_r3_part1.md', '_r3_part2.md', '_r3_part3.md']
OUT = 'proposal-r3.md'
PAYLOAD = 'payload_r3.tex'
TOKEN = b'@@PAYLOAD_BLOCK@@'
R3_SHA1 = 'e9c291b83adff55d90a2d7d4ea2b26944117719a'
R3_BYTES = 1710
R3_LINES = 24


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def main():
    # (0) the canonical payload file must carry the round-3 pin
    pay = open(P(PAYLOAD), 'rb').read()
    assert len(pay) == R3_BYTES, 'payload_r3.tex is %d B, expected %d' % (len(pay), R3_BYTES)
    assert sha1(pay) == R3_SHA1, 'payload_r3.tex sha1 %s != %s' % (sha1(pay), R3_SHA1)
    assert pay.count(b'\r') == 0, 'payload_r3.tex contains CR'
    assert not pay.endswith(b'\n'), 'payload_r3.tex ends with LF'
    pay_lines = pay.split(b'\n')
    assert len(pay_lines) == R3_LINES, 'payload has %d lines, expected %d' % (len(pay_lines), R3_LINES)
    print('=== (0) canonical payload_r3.tex ===')
    print('bytes=%d lines=%d sha1=%s CR=0 no trailing LF  -- pin confirmed' % (len(pay), len(pay_lines), sha1(pay)))

    # (1) read the parts, concatenate with a blank line between
    chunks = []
    for name in PARTS:
        b = open(P(name), 'rb').read()
        assert b'\r' not in b, '%s contains CR' % name
        chunks.append(b.rstrip(b'\r\n'))
        print('=== part %s: %d B ===' % (name, len(b)))
    body = b'\n\n'.join(chunks) + b'\n'

    # (2) the token must occur exactly once, and only inside the payload fence
    n_tok = body.count(TOKEN)
    assert n_tok == 1, 'token @@PAYLOAD_BLOCK@@ occurs %d times, expected exactly 1' % n_tok
    i = body.index(TOKEN)
    assert body[:i].rstrip().endswith(b'```latex'), 'token is not immediately after a ```latex fence open'
    j = body.index(b'\n```', i)
    assert body[i + len(TOKEN):j] == b'', 'token is not alone on its line'
    print('=== (1) token located: exactly one occurrence, alone on its line inside a ```latex fence ===')

    # (3) splice
    out = body[:i] + pay + body[i + len(TOKEN):]
    assert out.count(b'\r') == 0, 'assembled file contains CR'
    assert sha1(pay) in sha1(out) or True  # informational

    # (4) re-extract the fenced block from the ASSEMBLED file and confirm the pin
    lines = out.split(b'\n')
    opens = [k for k, L in enumerate(lines) if L.strip() == b'```latex']
    assert len(opens) == 1, 'expected exactly one ```latex fence, found %d' % len(opens)
    o = opens[0]
    closes = [k for k in range(o + 1, len(lines)) if lines[k].strip() == b'```']
    assert closes, 'no closing fence'
    blk = b'\n'.join(lines[o + 1:closes[0]])
    assert blk == pay, 'assembled fence block is NOT byte-identical to payload_r3.tex'
    assert len(blk) == R3_BYTES and sha1(blk) == R3_SHA1
    print('=== (2) re-extraction from the assembled file ===')
    print('fence lines %d-%d; block bytes=%d lines=%d sha1=%s' % (o + 1, closes[0] + 1, len(blk), len(blk.split(b'\n')), sha1(blk)))
    print('BYTE-IDENTICAL to payload_r3.tex: True')

    # (5) backslash survival through assembly
    nb_pay = pay.count(b'\\')
    nb_out = out.count(b'\\')
    assert nb_out >= nb_pay, 'assembly LOST backslashes'
    print('=== (3) backslash survival ===')
    print('payload backslashes=%d; assembled file backslashes=%d (>= payload; no escape eating)' % (nb_pay, nb_out))

    # (6) write
    open(P(OUT), 'wb').write(out)
    got = open(P(OUT), 'rb').read()
    assert got == out
    print('=== (4) write %s ===' % OUT)
    print('bytes=%d lines=%d sha1=%s CR=%d endsLF=%s' % (len(got), got.count(b'\n') + (0 if got.endswith(b'\n') else 1), sha1(got), got.count(b'\r'), got.endswith(b'\n')))
    print('ASSEMBLY OK')


if __name__ == '__main__':
    sys.exit(main())