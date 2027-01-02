# patch_cites_T2b.py -- v2. Corrects one mis-transcribed quote in
# check_coordinator_cites_356_r1.py. Claim T2 MISSed on the first run; the cause was
# a transcription error in MY quote, not in the source: appH L9352 reads
#   \(D_\mu\Phi=\partial_\mu\Phi-iA_\mu\Phi\)
# with a plain -i, not -\mathrm i. The substantive claim ("the bridge of
# Assumption ass:dictionary ... [is] not shift-covariant") is present verbatim on
# that line, confirmed by Grep.
#
# v1 of this patch was itself malformed: it wrapped the anchor in r"..." while the
# anchor contains double quotes, and r"\"" is a 2-character string, not an escape.
# v2 anchors on the short unique fragment '=\\partial_\\mu\\Phi-\\mathrm iA_\\mu\\Phi'
# inside the raw string, which avoids the delimiter collision entirely.
#
# Guards: the anchor occurs exactly once; edited bytes DIFFER from the original
# before any battery; no CR; the patched text compiles; after the write the corrected
# fragment is present and the mis-transcribed one absent.
# Run: python -I proposals/356-problem-a-route-a-dictionary/patch_cites_T2b.py
import io
import sys

P = 'proposals/356-problem-a-route-a-dictionary/check_coordinator_cites_356_r1.py'
OLD = r'=\partial_\mu\Phi-\mathrm iA_\mu\Phi'
NEW = r'=\partial_\mu\Phi-iA_\mu\Phi'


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
        print('ABORT: edited bytes identical to original -- patch did not land')
        sys.exit(1)
    if b'\r' in edited:
        print('ABORT: CR introduced')
        sys.exit(1)
    compile(text, P, 'exec')
    io.open(P, 'wb').write(edited)
    print('PATCH LANDED %s: %d -> %d bytes' % (P, len(orig), len(edited)))
    back = io.open(P, 'rb').read().decode('utf-8')
    if OLD in back:
        print('ABORT: mis-transcribed fragment still present')
        sys.exit(1)
    if NEW not in back:
        print('ABORT: corrected fragment absent')
        sys.exit(1)
    print('POST: T2 quote corrected; anchor now unique-free')


if __name__ == '__main__':
    main()