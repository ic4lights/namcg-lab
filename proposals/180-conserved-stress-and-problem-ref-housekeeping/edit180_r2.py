#!/usr/bin/env python3
r"""Item 180 r2: r1 edits (imported unchanged from edit180_r1.py) plus S4 in ch13 (review-r1 Findings 1 and 3).

S4 replaces ch13 PRE L338-L345 once: "an extra conserved tensor from entanglement" becomes the joint-conservation
wording of review-r1's corrected snippet (verbatim), and "a non-conserved extra density" becomes "an extra
density outside a conserved total stress". The four intervening lines (L340-L343) are carried unchanged.

Run from the repository root:
    python proposals/180-conserved-stress-and-problem-ref-housekeeping/edit180_r2.py
Writes only ch13-cores-galaxies-spliced-r2.tex. The other 10 POST files must be byte-identical to their r1
spliced files (asserted against the r1 POST pins); they are reused, not rewritten. All old/new texts are raw.
"""
import os
import sys

sys.path.insert(0, 'scripts')
sys.path.insert(0, 'proposals/180-conserved-stress-and-problem-ref-housekeeping')
import payload_kit as pk
import edit180_r1 as r1

D = r1.D
CRLF = r1.CRLF
FILES = r1.FILES
REFS = r1.REFS
FULL = r1.FULL
OLDREF = r1.OLDREF
b = r1.b
stem = r1.stem
CH13 = 'chapters/ch13-cores-galaxies.tex'

S4 = ('S4-ch13', CH13, 338,
      [r'acceleration scale \(a_0\). NAMCG obtains an extra conserved',
       r'tensor from entanglement. If \(\mu_{\mathrm{ent}}\) happens to',
       r'mimic MOND in disks and fails in clusters, that is a phenomenological',
       r'coincidence to be measured, not a founding principle.',
       r'',
       r'It is not a replacement for Chapters~3--12. A successful rotation-',
       r'curve fit that used an illegal drag, or a non-conserved extra',
       r'density, would not support the framework.'],
      [r'acceleration scale \(a_0\). NAMCG obtains an extra tensor from',
       r'entanglement, conserved only jointly with the matter and tensor',
       r'stresses (Theorem~\ref{thm:conservation}). If \(\mu_{\mathrm{ent}}\) happens to',
       r'mimic MOND in disks and fails in clusters, that is a phenomenological',
       r'coincidence to be measured, not a founding principle.',
       r'',
       r'It is not a replacement for Chapters~3--12. A successful rotation-',
       r'curve fit that used an illegal drag, or an extra density',
       r'outside a conserved total stress, would not support the framework.'],
      [rb'extra conserved', rb'non-conserved extra'])

EDITS = list(r1.EDITS) + [S4]

# r1 POST pins (review-r1 verified); all but ch13 must be reproduced byte for byte in r2
R1_POST = {
    'chapters/appE-rar-bridge.tex': ('ac5f76962a5ae3dd9f2743cc8d0c3afd92f1b8e5', 14044),
    'chapters/appJ-summary.tex': ('505a34f09c658e52121a2ec4636f471db4cef34f', 5814),
    'chapters/ch18-epilogue.tex': ('6f32f4a39a3b130e6522d702e934e6427beedb15', 4399),
    'chapters/appC-integrator.tex': ('0a88b1f183299d732528804a08aa2fb1cd91aeb8', 7901),
    'chapters/ch02-preliminaries.tex': ('b009e50e31263479452dde65434c37eaa74e239b', 23627),
    'chapters/ch06-entanglement-equilibrium.tex': ('693d82a1fe35cdf7d7b74c14e2476848246f9506', 20182),
    'chapters/ch10-lorentz-locking.tex': ('13aa049fead9528eaab0afeeac36d6d820813061', 18498),
    'chapters/ch11-conservation.tex': ('ccb796f5ddebb7abc561b27c4172ded77806b827', 18379),
    'chapters/ch13-cores-galaxies.tex': ('451b86f0592faf516fe54c919c8af9ed5650c13e', 17270),
    'chapters/ch14-dissipation.tex': ('f074631d092fb6b63cef70215fc0f320e1a5e7a1', 17432),
    'chapters/ch17-agenda.tex': ('76e2d8bfbb938631eae3295fa3caef30097e6e34', 39763),
}
# r2 POST pin for ch13 (the only changed file)
CH13_R2_POST = ('3995a0adb2ad1fd4e9e244a2caab2da9d738ed60', 17374)


def build(verbose=True):
    """Return {path: (pre, post)} and the list of (tag, path, old, new) edits applied (r1 edits + S4)."""
    pre = {p: pk.read(p, sha1=s, length=n) for p, (s, n) in FILES.items()}
    cur = dict(pre)
    applied = []
    for tag, path, line, old, new, stale in EDITS:
        o, nw = b(old), b(new)
        assert pre[path].count(o) == 1, tag + ': old text not unique in PRE'
        assert pk.line_of(pre[path], pre[path].index(o)) == line, tag + ': PRE line mismatch'
        for s in stale:
            assert pre[path].count(s) == 1, tag + ': stale phrase count in PRE != 1'
        cur[path] = pk.replace_once(cur[path], o, nw)
        for s in stale:
            assert cur[path].count(s) == 0, tag + ': stale phrase survives'
        applied.append((tag, path, o, nw))
        if verbose:
            print('%s %s L%d: replaced %d B -> %d B; stale phrases gone: %d' % (tag, path, line, len(o), len(nw), len(stale)))
    for tag, path, line, old, new in REFS:
        o, nw = b(old), b(new)
        assert OLDREF.encode() in o and OLDREF.encode() not in nw, tag + ': ref form'
        assert pre[path].count(o) == 1, tag + ': old text not unique in PRE'
        assert pk.line_of(pre[path], pre[path].index(o)) == line, tag + ': PRE line mismatch'
        cur[path] = pk.replace_once(cur[path], o, nw)
        applied.append((tag, path, o, nw))
        if verbose:
            print('%s %s L%d: replaced %d B -> %d B' % (tag, path, line, len(o), len(nw)))
    for p in FILES:
        assert cur[p].count(OLDREF.encode()) == 0, p + ': Problem~ref sec:status-I survives'
    for tag, path, o, nw in applied:
        try:
            pk.replace_once(cur[path], o, nw)
            raise SystemExit('CTRL-DEAD stale ' + tag)
        except AssertionError:
            pass
    if verbose:
        print('CTRL-FIRED stale-text re-application refused for all %d edits' % len(applied))
    # stale-phrase control for S4: the PRE view must contain each stale phrase exactly once
    for s in S4[5]:
        fired = pre[CH13].count(s) == 1 and cur[CH13].count(s) == 0
        print('CTRL-%s S4 stale phrase %r (PRE 1 -> POST 0)' % ('FIRED' if fired else 'DEAD', s.decode()))
        assert fired
    return {p: (pre[p], cur[p]) for p in FILES}, applied


def check_pins(res, verbose=True):
    """Assert r2 POST equals the r1 spliced files (pins + on-disk bytes) for every file except ch13."""
    for p, (pre, post) in res.items():
        r1file = os.path.join(D, stem(p) + '-spliced-r1.tex')
        disk = open(r1file, 'rb').read()
        assert (pk.sha1(disk), len(disk)) == R1_POST[p], p + ': r1 spliced file drifted from its pin'
        if p == CH13:
            assert post != disk, 'ch13 r2 POST equals r1 POST (S4 not applied)'
            assert (pk.sha1(post), len(post)) == CH13_R2_POST, 'ch13 r2 POST pin mismatch: %s %d' % (pk.sha1(post), len(post))
            # r1 -> r2 difference is exactly S4
            o, nw = b(S4[3]), b(S4[4])
            assert pk.replace_once(disk, o, nw) == post, 'ch13 r1->r2 difference is not exactly S4'
            if verbose:
                print('pin %s r2 POST %s %d B (r1 %s %d B; r1->r2 = S4 only)' % (p, pk.sha1(post), len(post), R1_POST[p][0], R1_POST[p][1]))
        else:
            assert post == disk, p + ': r2 POST differs from r1 spliced file'
            if verbose:
                print('pin %s POST %s %d B = r1 spliced file (byte-identical, reused)' % (p, pk.sha1(post), len(post)))
    # control: a one-byte mutation of a reused file must break its pin
    p0 = 'chapters/appE-rar-bridge.tex'
    mut = res[p0][1][:-3] + b'X' + res[p0][1][-2:]
    fired = (pk.sha1(mut), len(mut)) != R1_POST[p0]
    print('CTRL-%s reused-file pin (one-byte mutation detected)' % ('FIRED' if fired else 'DEAD'))
    assert fired


def main():
    res, _ = build()
    check_pins(res)
    pre, post = res[CH13]
    out = os.path.join(D, stem(CH13) + '-spliced-r2.tex')
    open(out, 'wb').write(post)
    for p, (pr, po) in res.items():
        print('%s PRE %s %d B -> POST %s %d B (%+d)' % (p, pk.sha1(pr), len(pr), pk.sha1(po), len(po), len(po) - len(pr)))
    print('wrote ' + out)


if __name__ == '__main__':
    main()
