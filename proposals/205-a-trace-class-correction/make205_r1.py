#!/usr/bin/env python3
"""Item 205 r1 generator: three in-line replacements in the item-201 paragraph of appH (trace-class correction).

Run from the repo root:  python -B proposals/205-a-trace-class-correction/make205_r1.py
Writes only inside the proposal folder: appH-spliced-r1.tex, splice-r1.txt (stdout is the pack log).
"""
import os, re, sys
from collections import Counter
sys.path.insert(0, 'scripts')
import payload_kit as pk

DIR = 'proposals/205-a-trace-class-correction'
APPH = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1, PRE_LEN = 'a109bed8cfac5b23981a67d14e9fbca768553c78', 1223839

OLD1 = (rb"are trace class, because \(|\mathsf L_{\mathrm P}|\sim2\operatorname{Re}(1/\mathsf q)\) decays like "
        rb"\(|\mathsf q|^{-1}\) at infinity while the cube is integrable, and they are odd under the involution")
NEW1 = (rb"are integrable functions, \(\mathsf L_{\mathrm P}^{2k+1}\in L^1(\mathbb C,\mathrm d^2\mathsf q)\), "
        rb"because \(\mathsf L_{\mathrm P}\sim2\operatorname{Re}(1/\mathsf q)\) decays like "
        rb"\(|\mathsf q|^{-1}\) at infinity while the cube is integrable there and the logarithmic singularities "
        rb"at \(\mathsf q=0\) and \(\mathsf q=-1\) are integrable; as multiplication operators they are not "
        rb"trace class, since no nonzero multiplication operator on \(\mathfrak K\) is compact; and they are odd "
        rb"under the involution")
OLD2 = rb"The flow multipliers, the resolvents and the projection onto \(\mathfrak K_>\) are not trace class;"
NEW2 = rb"The flow multipliers, the resolvents and the projection onto \(\mathfrak K_>\) are not even integrable functions;"
OLD3 = rb"with their trace-class and involution behaviour"
NEW3 = rb"with their integrability, trace-class and involution behaviour"
PAIRS = [(OLD1, NEW1, 1780), (OLD2, NEW2, 1783), (OLD3, NEW3, 1785)]

# pinned backslash-command deltas (new minus old), the backslash-survival guard
CMD = rb'\\[A-Za-z]+'
DELTA = [Counter({rb'\mathsf': 4, rb'\mathrm': 2, rb'\in': 1, rb'\mathbb': 1, rb'\mathfrak': 1}),
         Counter(), Counter()]
INLINE = [Counter({'+': 4}), Counter(), Counter()]   # inline math count delta per pair


def cmd_delta(o, n):
    d = Counter(re.findall(CMD, n)); d.subtract(Counter(re.findall(CMD, o)))
    return Counter({k: v for k, v in d.items() if v})


def frag_guards(o, n, k, pre):
    """Own guards for a replacement pair; returns list of failed names."""
    bad = []
    if pre.count(o) != 1: bad.append('old-once')
    if pre.count(n) != 0: bad.append('new-absent-pre')
    if b'\r' in n or b'\n' in n: bad.append('new-no-eol')
    if any(c > 127 or c < 32 for c in n): bad.append('new-ascii')
    if cmd_delta(o, n) != +DELTA[k]: bad.append('backslash-survival')
    if n.count(b'\\(') - o.count(b'\\(') != INLINE[k]['+']: bad.append('inline-count')
    if n.count(b'\\(') != n.count(b'\\)'): bad.append('inline-balance')
    return bad


def controls(o, n, k, pre):
    """Positive controls: each mutation must make the named own-guard fire."""
    return {'old-once': (o + b'#', n), 'new-absent-pre': (o, o[:20]),
            'new-no-eol': (o, n + b'\r\n'), 'new-ascii': (o, n + b'\xc3\xa9'),
            'backslash-survival': (o, re.sub(rb'\\(?=[A-Za-z])', b'', n, count=1) if re.search(CMD, n) else n + rb' \rho'),
            'inline-count': (o, n + rb' \(x\)'), 'inline-balance': (o, n + rb' \(')}


def main():
    pre = pk.read(APPH, sha1=PRE_SHA1, length=PRE_LEN)
    print('PRE %s %s %d B, %d lines, CRLF %d' % (APPH, pk.sha1(pre), len(pre), pre.count(b'\n'), pre.count(b'\r\n')))
    lines_pre = pre.split(b'\r\n')
    post = pre
    for k, (o, n, ln) in enumerate(PAIRS):
        bad = frag_guards(o, n, k, pre)
        print('pair %d guards: %s' % (k + 1, 'CLEAN' if not bad else bad)); assert not bad
        for name, (mo, mn) in controls(o, n, k, pre).items():
            fired = name in frag_guards(mo, mn, k, pre)
            print('CTRL-%s pair%d %s' % ('FIRED' if fired else 'DEAD', k + 1, name)); assert fired
        assert o in lines_pre[ln - 1] and sum(o in l for l in lines_pre) == 1, 'old not on line %d' % ln
        i = post.index(o)
        print('OLD%d at byte %d (line %d), %d B -> NEW%d %d B, delta %+d' % (k + 1, i, pk.line_of(post, i), len(o), k + 1, len(n), len(n) - len(o)))
        post = pk.replace_once(post, o, n)
    # whole-text accounting and invariants
    dl = sum(len(n) - len(o) for o, n, _ in PAIRS)
    assert len(post) == len(pre) + dl
    assert post.count(b'\r\n') == pre.count(b'\r\n') and post.count(b'\n') == pre.count(b'\n')
    assert not re.search(rb'(?<!\r)\n', post) and not re.search(rb'\r(?!\n)', post)
    lines_post = post.split(b'\r\n')
    changed = [j + 1 for j, (a, b) in enumerate(zip(lines_pre, lines_post)) if a != b]
    assert changed == [1780, 1783, 1785], changed
    for o, n, _ in PAIRS:
        assert post.count(o) == 0 and post.count(n) == 1
    assert post.count(b'are trace class, because') == 0
    for j in changed:   # rest of each changed line byte-identical
        a, b = lines_pre[j - 1], lines_post[j - 1]
        o, n, _ = [p for p in PAIRS if p[2] == j][0]
        assert a.replace(o, n) == b
    print('POST %s %d B (delta %+d), lines %d, CRLF %d; changed lines %s' % (pk.sha1(post), len(post), dl, post.count(b'\n'), post.count(b'\r\n'), changed))
    # kit guards on the three changed POST lines (labels, inline length, escape, process language, ...)
    unit = b'\r\n'.join(lines_post[j - 1] for j in changed) + b'\r\n'
    cfg = pk.GuardConfig(start=None, closer=None, closer_token=None)
    pk.check_payload(unit, cfg)
    surv = pk.escape_survival(b''.join(lines_pre[j - 1] for j in changed), unit)
    want = {k.decode(): v for k, v in DELTA[0].items()}
    assert {k: b - a for k, (a, b) in surv.items()} == want, surv
    print('escape survival: changed-line command deltas %s == pinned' % sorted(want.items()))
    open(os.path.join(DIR, 'appH-spliced-r1.tex'), 'wb').write(post)
    rep = ['PRE  %s %d' % (pk.sha1(pre), len(pre)), 'POST %s %d' % (pk.sha1(post), len(post)), 'delta %+d B' % dl]
    for k, (o, n, ln) in enumerate(PAIRS):
        rep += ['--- line %d OLD%d (%d B):' % (ln, k + 1, len(o)), o.decode(), '+++ NEW%d (%d B):' % (k + 1, len(n)), n.decode()]
    open(os.path.join(DIR, 'splice-r1.txt'), 'w', encoding='ascii', newline='\n').write('\n'.join(rep) + '\n')
    print('MAKE PASS')


if __name__ == '__main__':
    main()
