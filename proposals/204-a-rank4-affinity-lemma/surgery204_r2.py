# -*- coding: utf-8 -*-
"""Byte surgery r1 -> r2 payload source for proposal 204 (review-r1 findings 1 and 2).

Applies exactly the two replacements of the review's "Corrected snippet", each
exactly once, to the pinned r1 LF source, and writes payload_src_r2.tex.
Re-running is idempotent: if payload_src_r2.tex exists it must equal the result.
"""
import hashlib, os
HERE = os.path.dirname(os.path.abspath(__file__))
BS = bytes([92])
R1_SHA1, R1_LEN = '9e6e4714fd09188a368dede77eae3a2039a1972c', 6553

# finding 1 (src L24): state T(X)=X in the sentence
OLD1 = b'that do not depend on ' + BS + b'(Y' + BS + b'), the kinetic action alone forces the recorded form, without the bracket condition.'
NEW1 = (b'that do not depend on ' + BS + b'(Y' + BS + b'), the condition ' + BS + b'(T(X)=X' + BS
        + b') and the kinetic action force the recorded form, without the bracket condition.')
# finding 2 (end of src L34): add the two hypotheses
OLD2 = b'with parameters independent of the configuration is of the recorded form.\n'
NEW2 = (b'with parameters independent of the configuration is of the recorded form'
        b' when it fixes the background and preserves the kinetic action.\n')
SUBS = [(OLD1, NEW1, 'F1 src L24'), (OLD2, NEW2, 'F2 src L34 end')]


def surgery(r1):
    out = r1
    for old, new, tag in SUBS:
        assert out.count(old) == 1, '%s: old text occurs %d times' % (tag, out.count(old))
        assert out.count(new) == 0, '%s: new text already present' % tag
        out = out.replace(old, new, 1)
        assert out.count(new) == 1 and out.count(old) == 0
    return out


if __name__ == '__main__':
    r1 = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
    assert hashlib.sha1(r1).hexdigest() == R1_SHA1 and len(r1) == R1_LEN, 'r1 source pin mismatch'
    r2 = surgery(r1)
    # control: surgery on already-patched bytes must fail (exactly-once has teeth)
    try:
        surgery(r2)
        raise RuntimeError('exactly-once control did not fire')
    except AssertionError:
        print('CTRL   exactly-once control fires on re-applied surgery')
    # only lines 24 and 34 change; line count unchanged
    l1, l2 = r1.split(b'\n'), r2.split(b'\n')
    assert len(l1) == len(l2)
    changed = [k + 1 for k in range(len(l1)) if l1[k] != l2[k]]
    assert changed == [24, 34], changed
    print('CHANGED lines', changed, '| delta bytes', len(r2) - len(r1))
    p = os.path.join(HERE, 'payload_src_r2.tex')
    if os.path.exists(p):
        assert open(p, 'rb').read() == r2, 'existing payload_src_r2.tex differs from surgery result'
        print('EXISTS payload_src_r2.tex matches surgery result')
    else:
        with open(p, 'wb') as fh:
            fh.write(r2)
        print('WROTE  payload_src_r2.tex')
    print('R2 SRC sha1 %s  %d B' % (hashlib.sha1(r2).hexdigest(), len(r2)))
