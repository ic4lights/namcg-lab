"""Proposal 355 r1: citation integrity.

Run from the repository root:

    python scripts/run_capped.py --timeout 120 -- python -u -I proposals/355-ch10-diagonal-stabilizer-vfactor/citations_355.py

Two jobs.

(1) EMIT. For every (file, line range) the proposal cites, print the exact bytes
    of those lines, so the proposal's citation table is copied from this output
    rather than transcribed by hand. Hard rule: every citation is paired as file
    path, line number and verbatim text, and each is verified here.

(2) ASSERT. For every label and every load-bearing substring used in the
    derivation, count occurrences across chapters/, frontmatter/ and the root
    .tex, and assert the expected count. A label used in the proposal must be
    defined exactly once; a substring claimed to occur once must occur once.

Exit code 0 iff every assertion holds.
"""
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

CITATIONS = [
    ('chapters/ch10-lorentz-locking.tex', 41, 48),
    ('chapters/ch10-lorentz-locking.tex', 82, 85),
    ('chapters/ch10-lorentz-locking.tex', 86, 86),
    ('chapters/ch10-lorentz-locking.tex', 87, 92),
    ('chapters/ch10-lorentz-locking.tex', 93, 97),
    ('chapters/ch10-lorentz-locking.tex', 99, 106),
    ('chapters/ch10-lorentz-locking.tex', 108, 118),
    ('chapters/ch10-lorentz-locking.tex', 120, 122),
    ('chapters/ch10-lorentz-locking.tex', 146, 153),
    ('chapters/ch10-lorentz-locking.tex', 154, 163),
    ('chapters/ch10-lorentz-locking.tex', 165, 175),
    ('chapters/ch10-lorentz-locking.tex', 177, 196),
    ('chapters/ch10-lorentz-locking.tex', 198, 208),
    ('chapters/ch10-lorentz-locking.tex', 353, 357),
    ('chapters/ch03-matrix-action.tex', 236, 244),
    ('chapters/ch03-matrix-action.tex', 256, 261),
    ('chapters/ch03-matrix-action.tex', 262, 272),
    ('chapters/ch03-matrix-action.tex', 273, 287),
    ('chapters/ch03-matrix-action.tex', 292, 305),
    ('chapters/ch04-vierbein-emergence.tex', 59, 67),
    ('chapters/ch04-vierbein-emergence.tex', 80, 96),
    ('chapters/ch04-vierbein-emergence.tex', 126, 137),
    ('chapters/ch07-massless-tensor.tex', 577, 587),
    ('chapters/ch17-agenda.tex', 339, 352),
    ('chapters/ch17-agenda.tex', 353, 371),
    ('chapters/ch17-agenda.tex', 668, 676),
    ('chapters/ch17-agenda.tex', 733, 738),
    ('chapters/appH-microscopic-proofs.tex', 8390, 8400),
    ('chapters/appH-microscopic-proofs.tex', 8399, 8400),
    ('chapters/appH-microscopic-proofs.tex', 9880, 9886),
    ('chapters/ch01-geometrogenesis.tex', 228, 236),
    ('frontmatter/notation.tex', 16, 20),
]

LABELS = [
    'eq:vac-lock', 'eq:diagonal', 'eq:Phi-inf', 'eq:Phi-tr-again', 'eq:Phi-transform',
    'eq:VEV', 'eq:vacuum-manifold', 'eq:V', 'eq:Smicro', 'eq:D-both', 'eq:Dmu-Phi',
    'ass:frame-lock', 'ass:local-lorentz', 'ass:nondeg', 'ass:lorentzian',
    'eq:polar', 'eq:polar-deriv', 'eq:vev-is-frame', 'eq:g-from-e',
    'prop:goldstone-count', 'thm:locking', 'prop:B-torsion-free',
    'sec:ch10-exercises', 'sec:ch10-broken', 'sec:ch10-groups', 'sec:ch10-eat',
    'sec:status-D', 'ch:lorentz-locking', 'ch:agenda', 'eq:linear-frame',
    'eq:vev-is-frame', 'eq:composite-vierbein', 'eq:local-lorentz',
]

# substrings that must occur exactly N times in the whole manuscript source set
ONCE_SUBSTRINGS = [
    ('chapters/ch10-lorentz-locking.tex', r'=-\,v^{-1}\delta^I{}_B', 1),
    ('chapters/ch10-lorentz-locking.tex', r'=-\,\delta^I{}_B\,\beta^B{}_C\,\delta^C{}_J', 0),
    ('chapters/ch10-lorentz-locking.tex', r'\label{eq:diagonal}', 1),
    ('chapters/ch10-lorentz-locking.tex', r'\label{eq:vac-lock}', 1),
    ('chapters/ch10-lorentz-locking.tex', r'\alpha^I{}_J', 2),
    ('chapters/ch10-lorentz-locking.tex', r'\delta\Phi^I{}_A', 1),
    ('chapters/ch10-lorentz-locking.tex', r'by \(v\beta^I{}_A\)', 1),
    ('chapters/ch10-lorentz-locking.tex', r'\Big|_{\text{locked', 1),
]

SRC_DIRS = ['chapters', 'frontmatter', 'figs']
SRC_FILES = ['namcg-book7.tex']


def read_bytes(rel):
    with open(os.path.join(ROOT, rel), 'rb') as fh:
        return fh.read()


def lines_of(rel):
    data = read_bytes(rel)
    assert not data.startswith(b'\xef\xbb\xbf'), 'BOM in ' + rel
    text = data.decode('utf-8')
    return text.split('\r\n')


def main():
    fails = []
    print('=' * 100)
    print('PART 1  EMIT: exact cited lines (copy the text below into the proposal)')
    print('=' * 100)
    for rel, a, b in CITATIONS:
        L = lines_of(rel)
        assert 1 <= a <= b <= len(L), 'range out of bounds: %s %d-%d of %d' % (rel, a, b, len(L))
        print('--- %s L%d-L%d ---' % (rel, a, b))
        for n in range(a, b + 1):
            print('%4d|%s|' % (n, L[n - 1]))
        print()

    print('=' * 100)
    print('PART 2  ASSERT: label definitions and use sites')
    print('=' * 100)
    srcs = []
    for d in SRC_DIRS:
        dp = os.path.join(ROOT, d)
        for fn in sorted(os.listdir(dp)):
            if fn.endswith('.tex'):
                srcs.append(os.path.join(d, fn).replace('\\', '/'))
    for f in SRC_FILES:
        if os.path.exists(os.path.join(ROOT, f)):
            srcs.append(f)
    blob = {s: read_bytes(s).decode('utf-8', 'replace') for s in srcs}
    print('source files scanned: %d' % len(srcs))
    for lab in sorted(set(LABELS)):
        defs = sum(len(re.findall(r'\\label\{%s\}' % re.escape(lab), t)) for t in blob.values())
        uses = sum(len(re.findall(r'\\(?:eq)?ref\{%s\}' % re.escape(lab), t)) for t in blob.values())
        status = 'OK ' if defs == 1 else 'BAD'
        if defs != 1:
            fails.append('label %s defined %d times' % (lab, defs))
        print('%s %-26s defined %d, referenced %d' % (status, lab, defs, uses))

    print()
    print('=' * 100)
    print('PART 3  ASSERT: eq:diagonal use sites (the correction has no downstream ref)')
    print('=' * 100)
    for s, t in blob.items():
        for m in re.finditer(r'\\(?:eq)?ref\{eq:diagonal\}', t):
            print('  use site: %s  @%d' % (s, m.start()))
        for m in re.finditer(r'v\^\{-1\}', t):
            ln = t[:m.start()].count('\n') + 1
            print('  v^{-1} in %s line %d' % (s, ln))
    n_use = sum(len(re.findall(r'\\(?:eq)?ref\{eq:diagonal\}', t)) for t in blob.values())
    print('  total \\ref/\\eqref of eq:diagonal in the manuscript: %d' % n_use)
    if n_use != 1:
        fails.append('eq:diagonal referenced %d times, expected 1' % n_use)

    print()
    print('=' * 100)
    print('PART 4  ASSERT: load-bearing substrings occur exactly once')
    print('=' * 100)
    for rel, sub, expect in ONCE_SUBSTRINGS:
        t = read_bytes(rel).decode('utf-8')
        got = t.count(sub)
        ok = got == expect
        print('%s %-40s %-50s got %d expect %d'
              % ('OK ' if ok else 'BAD', rel, sub, got, expect))
        if not ok:
            fails.append('literal %r in %s: got %d expect %d' % (sub, rel, got, expect))

    print()
    print('=' * 100)
    if fails:
        print('ASSERTIONS FAILED:')
        for f in fails:
            print('  -', f)
    else:
        print('ALL CITATION AND LABEL ASSERTIONS PASS')
    print('=' * 100)
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()