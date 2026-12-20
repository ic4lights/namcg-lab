r"""Item 241 round r2 -- proposal/payload byte-identity check.

Extracts the ```latex fence from proposal-r2.md and asserts that it is the
canonical payload plus its embedded trailing blank line, byte for byte. This lets
the gatekeeper confirm mechanically that the text proposed for integration is
exactly the certified payload, without re-typesetting it.

Run:  python -I fencecheck241_r2.py
"""
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def main():
    md = open(os.path.join(HERE, 'proposal-r2.md'), 'rb').read()
    m = re.search(rb'```latex\r?\n(.*?)```', md, re.S)
    assert m, 'no latex fence in proposal-r2.md'
    fence = m.group(1).replace(b'\r\n', b'\n').replace(b'\n', b'\r\n')
    pay = open(os.path.join(HERE, 'payload_241_r2_canonical.tex'), 'rb').read()
    print('fence   %5d B  sha1 %s  lines=%d' % (len(fence), sha1(fence), fence.count(b'\r\n')))
    print('payload %5d B  sha1 %s  lines=%d' % (len(pay), sha1(pay), pay.count(b'\r\n')))
    ok = fence + b'\r\n' == pay
    print('fence + embedded trailing blank line == canonical payload : %s' % ok)
    assert ok, 'the proposal fence is not the canonical payload'
    assert pay.endswith(b'\r\n\r\n') and not pay.endswith(b'\r\n\r\n\r\n')
    print('payload ends with exactly one blank line (\\r\\n\\r\\n): True')
    print('FENCE CHECK PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())