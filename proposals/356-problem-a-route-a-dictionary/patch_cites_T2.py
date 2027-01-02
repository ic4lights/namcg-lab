# patch_cites_T2.py -- corrects one mis-transcribed quote in
# check_coordinator_cites_356_r1.py. Claim T2 MISSed on the first run; the cause was
# a transcription error in MY quote, not in the source: appH L9352 reads
#   \(D_\mu\Phi=\partial_\mu\Phi-iA_\mu\Phi\)
# with a plain -i, not -\mathrm i. The substantive claim ("the bridge of
# Assumption ass:dictionary ... [is] not shift-covariant") is present verbatim.
# Guards: anchor occurs exactly once; edited bytes differ from the original before
# any battery; no CR; patched text compiles.
# Run: python -I proposals/356-problem-a-route-a-dictionary/patch_cites_T2.py
import io
import sys

P = 'proposals/356-problem-a-route-a-dictionary/check_coordinator_cites_356_r1.py'
OLD = r"r\"whereas the lift of Equation~\eqref{eq:Smicro} with \(D_\mu\Phi=\partial_\mu\Phi-\mathrm iA_\mu\Phi\) acting on the \(I\) index, and the bridge of Assumption~\ref{ass:dictionary}, are not shift-covariant\""
NEW = r"r\"whereas the lift of Equation~\eqref{eq:Smicro} with \(D_\mu\Phi=\partial_\mu\Phi-iA_\mu\Phi\) acting on the \(I\) index, and the bridge of Assumption~\ref{ass:dictionary}, are not shift-covariant\""


def main():
    raw = io.open(P, 'rb').read()
    orig = raw
    text = raw.decode('utf-8')
    n = text.count(OLD)
    if n != 1:
        print('ABORT: T2 anchor occurred %d times (need exactly 1)' % n)
        sys.exit(1)
    text = text.replace(OLD, NEW, 1)
    edited = text.encode('utf-8')
    if edited == orig:
        print('ABORT: edited bytes identical to original')
        sys.exit(1)
    if b'\r' in edited:
        print('ABORT: CR introduced')
        sys.exit(1)
    compile(text, P, 'exec')
    io.open(P, 'wb').write(edited)
    print('PATCH LANDED %s: %d -> %d bytes' % (P, len(orig), len(edited)))
    back = io.open(P, 'rb').read().decode('utf-8')
    if r'-\mathrm iA_\mu\Phi' in back:
        print('ABORT: mis-transcribed quote still present')
        sys.exit(1)
    if r'\Phi-iA_\mu\Phi' not in back:
        print('ABORT: corrected quote absent')
        sys.exit(1)
    print('POST: T2 quote corrected')


if __name__ == '__main__':
    main()