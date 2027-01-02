# patch_anchors_356_r1b.py -- v2 of the byte surgery on check_anchors_356_r1.py.
#
# v1 (patch_anchors_356_r1.py) ABORTED at its own compile() guard and wrote nothing:
# two corrected triples quote manuscript text containing a literal apostrophe
# (appH L3228 "\(K'^{00}\neq0\)", L3229 "\(K'\)"), which terminates a raw
# single-quoted Python string. v2 uses double-quoted raw strings for exactly those
# two. Every other triple is unchanged from v1.
#
# Guards, in order: each old triple occurs exactly once; old != new; the edited
# bytes DIFFER from the original (asserted before any battery); no CR introduced;
# the patched text compiles; after the write every corrected triple is present and
# every original triple is absent.
# Run: python -I proposals/356-problem-a-route-a-dictionary/patch_anchors_356_r1b.py
import io
import sys

P = 'proposals/356-problem-a-route-a-dictionary/check_anchors_356_r1.py'

REPL = [
    (r"(APP, 11129, r'identification of a Presentation-A boundary cut with \partial M'),",
     r"(APP, 11129, r'identification of a Presentation-A boundary cut with \(\partial M\) that would replace'),"),
    (r"(APP, 4724, r'sub-problem is part of the statement of Assumption~\ref{ass:dictionary},'),",
     r"(APP, 4725, r'sub-problem is part of the statement of Assumption~\ref{ass:dictionary},'),"),
    (r"(APP, 4725, r'and the two do not meet the item by themselves; for example, the chain'),",
     r"(APP, 4726, r'and the two do not meet the item by themselves; for example, the chain'),"),
    # --- the two triples whose manuscript text contains a literal apostrophe ---
    (r"(APP, 3228, r'is bounded below, for \(K^{\prime 00}\neq0\), exactly when \(\sigma K^{\prime 00}>0\) and the spatial block \(\sigma K^{\prime ij}\) is negative semidefinite.'),",
     r"""(APP, 3228, r"is bounded below, for \(K'^{00}\neq0\), exactly when \(\sigma K'^{00}>0\) and the spatial block \(\sigma K'^{ij}\) is negative semidefinite."),"""),
    (r"(APP, 3229, r'By Cauchy interlacing that block of \(K^\prime\) has at least two positive eigenvalues'),",
     r"""(APP, 3229, r"By Cauchy interlacing that block of \(K'\) has at least two positive eigenvalues"),"""),
    # --- end apostrophe triples ---
    (r"(CH03, 210, r'is the kinetic tensor of a fluctuation \([\hat X^I,\cdot\,]\) in the'),",
     r"(CH03, 209, r'is the kinetic tensor of a fluctuation \([\hat X^I,\cdot\,]\) in the'),"),
    (r"(CH03, 239, r'= \int\mathrm{d}^4x\,\sqrt{-g^{(0)}}\,'),",
     r"(CH03, 239, r'=\int\mathrm{d}^4x\,\sqrt{-g^{(0)}}'),"),
    (r"(CH03, 249, r'In the signature \((-,+,+,+)\) of Chapter~2 the kinetic term is written with the minus sign'),",
     r"(CH03, 249, r'In the signature \((-,+,+,+)\) of Chapter~2 the kinetic term is written with'),"),
    (r"(CH03, 252, r'of~\eqref{eq:Smatrix} is part of the unproved dictionary'),",
     r"(CH03, 252, r'of Presentation~A reproduces this sign is part of the unproved dictionary'),"),
    (r"(CH04, 172, r'on the region of spacetime under consideration, \(e^A_\mu\) has'),",
     r"(CH04, 172, r'On the region of spacetime under consideration, \(e^A_\mu\) has'),"),
]


def main():
    raw = io.open(P, 'rb').read()
    orig = raw
    text = raw.decode('utf-8')
    for i, (old, new) in enumerate(REPL):
        n = text.count(old)
        if n != 1:
            print('ABORT: replacement %d occurred %d times (need exactly 1)' % (i, n))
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
    compile(text, P, 'exec')  # syntax guard: fired on v1, must pass on v2
    io.open(P, 'wb').write(edited)
    print('PATCH LANDED %s: %d -> %d bytes, %d replacements'
          % (P, len(orig), len(edited), len(REPL)))
    back = io.open(P, 'rb').read().decode('utf-8')
    if back.encode('utf-8') != edited:
        print('ABORT: bytes read back differ from bytes written')
        sys.exit(1)
    for i, (old, new) in enumerate(REPL):
        if new not in back:
            print('ABORT: corrected triple %d not found after write' % i)
            sys.exit(1)
        if old in back:
            print('ABORT: uncorrected triple %d still present after write' % i)
            sys.exit(1)
    print('POST: all %d corrected triples present, all %d originals absent'
          % (len(REPL), len(REPL)))


if __name__ == '__main__':
    main()