# patch_verify_r1b_bug4.py -- byte surgery fixing BUG 4, a latent defect present in
# BOTH verify_356_r1.py (lines 390, 429) and verify_356_r1b.py (lines 500, 539).
#
# BUG 4. sympy 1.14.0 iterates a Matrix as FLATTENED SCALARS, not as rows:
#     [type(x).__name__ for x in sp.eye(3)][:5] == ['One','Zero','Zero','Zero','One']
# so `[[float(x) for x in row] for row in <Matrix>]` raises
# TypeError: 'One' object is not iterable. Fixed at the conversion site with
# Matrix.tolist(); the numeric content of both checks is unchanged.
#
# Both sites were latent in the original r1 run, which crashed earlier (line 244,
# BUG 2) and never reached CHECK 7 or CHECK 8. They are reported as found, not as
# regressions introduced by the r1b repair.
#
# Guards: each anchor occurs exactly once; edited bytes DIFFER from the original
# before any battery runs; no CR; the patched text compiles; after the write no
# occurrence of the old pattern remains and both new conversions are present.
# Run: python -I proposals/356-problem-a-route-a-dictionary/patch_verify_r1b_bug4.py
import io
import sys

P = 'proposals/356-problem-a-route-a-dictionary/verify_356_r1b.py'

REPL = [
    ("Kcb = np.array([[float(x) for x in row] for row in (Mcb.T * eta * Mcb)])",
     "Kcb = np.array((Mcb.T * eta * Mcb).tolist(), dtype=float)"),
    ("Mn = np.array([[float(x) for x in row] for row in M])",
     "Mn = np.array(M.tolist(), dtype=float)"),
]


def main():
    raw = io.open(P, 'rb').read()
    orig = raw
    text = raw.decode('utf-8')
    for i, (old, new) in enumerate(REPL):
        n = text.count(old)
        if n != 1:
            print('ABORT: BUG-4 anchor %d occurred %d times (need exactly 1)' % (i, n))
            sys.exit(1)
        if old == new:
            print('ABORT: replacement %d is a no-op' % i)
            sys.exit(1)
        text = text.replace(old, new, 1)
    edited = text.encode('utf-8')
    if edited == orig:
        print('ABORT: edited bytes identical to original -- patch did not land')
        sys.exit(1)
    if b'\r' in edited:
        print('ABORT: patched file would contain a CR')
        sys.exit(1)
    compile(text, P, 'exec')
    io.open(P, 'wb').write(edited)
    print('PATCH LANDED %s: %d -> %d bytes, %d BUG-4 fixes' % (P, len(orig), len(edited), len(REPL)))
    back = io.open(P, 'rb').read().decode('utf-8')
    if 'for x in row] for row in' in back:
        print('ABORT: an old row-iteration pattern remains')
        sys.exit(1)
    for i, (old, new) in enumerate(REPL):
        if new not in back:
            print('ABORT: replacement %d absent after write' % i)
            sys.exit(1)
    print('POST: no row-iteration pattern remains; both .tolist() conversions present')
    # positive control on the fix itself: the conversion now works
    import sympy as sp
    import numpy as np
    Mcb = sp.zeros(4, 4)
    Mcb[0, 1], Mcb[1, 0] = 1, -1
    Mcb[2, 3], Mcb[3, 2] = 1, -1
    eta = sp.diag(-1, 1, 1, 1)
    K = np.array((Mcb.T * eta * Mcb).tolist(), dtype=float)
    print('POST-CTRL: Kcb =\n%s' % K.tolist())
    print('POST-CTRL: diag = %s' % np.diag(K).tolist())


if __name__ == '__main__':
    main()