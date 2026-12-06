# -*- coding: utf-8 -*-
"""Item 171 r2: notation-only relabel of the hash-pinned r1 verification scripts (review-r1 findings 2-3).
kappa -> gamma (the payload's \\gamma(\\sigma)), D_1 -> calD_1 (the payload's \\mathcal D_1).
Writes factor171_r2.py and ops171_r2.py; the r1 scripts stay byte-identical. Guards: r1 hashes pinned,
replacement counts pinned, targets absent from r1 (so the map is invertible), inverse map reproduces r1.
After running the r2 scripts, `python relabel171_r2.py compare` checks that every r2 output equals the
r1 output under the same map, modulo wall-time fields. Run from the repo root."""
import sys, os, re, hashlib
D = 'proposals/171-a-rank4-chart-frozen-general-symbols'
PIN = {'factor171.py': ('a4f320a996708d60d0b0f0198831d58ea7d64c95', {b'kappa': 9, b'D_1': 0}),
       'ops171.py':    ('aaf02f3f4291cd80884d3a256faaa88c5a69eab4', {b'kappa': 10, b'D_1': 9})}
MAP = [(b'kappa', b'gamma'), (b'D_1', b'calD_1')]
OUTS = ['factor171', 'ops171-ctrl', 'ops171-scan', 'ops171-AB1', 'ops171-AB2',
        'ops171-CD1', 'ops171-CD2', 'ops171-BC1', 'ops171-BC2']


def fwd(b):
    for a, c in MAP:
        b = b.replace(a, c)
    return b


def make():
    for name, (h, counts) in PIN.items():
        b = open(os.path.join(D, name), 'rb').read()
        assert hashlib.sha1(b).hexdigest() == h, name + ' hash drift'
        for a, c in MAP:
            assert b.count(a) == counts[a], (name, a, b.count(a))
            assert b.count(c) == 0, (name, c, 'target already present')
        r2 = fwd(b)
        inv = r2
        for a, c in MAP:
            inv = inv.replace(c, a)
        assert inv == b, name + ' inverse map does not reproduce r1'
        assert r2.count(b'kappa') == 0 and r2.count(b'gamma') == counts[b'kappa']
        out = name.replace('.py', '_r2.py')
        open(os.path.join(D, out), 'wb').write(r2)
        print('%s sha1 %s -> %s sha1 %s (kappa->gamma x%d, D_1->calD_1 x%d)' % (
            name, h, out, hashlib.sha1(r2).hexdigest(), counts[b'kappa'], counts[b'D_1']))
    # positive control: a drifted r1 must be refused
    b = open(os.path.join(D, 'ops171.py'), 'rb').read() + b'#'
    assert hashlib.sha1(b).hexdigest() != PIN['ops171.py'][0]
    print('CTRL-FIRED hash-drift')


def norm(b):
    b = b.replace(b'\r\n', b'\n')
    b = re.sub(rb'\((\d+)s\)', b'(Ts)', b)
    b = re.sub(rb'wall=[0-9.]+s', b'wall=Ts', b)
    b = re.sub(rb'\d+(\.\d+)?\s*s\b(?=[^\n]*elapsed)', b'Ts', b)
    return b


def compare():
    ok = True
    for o in OUTS:
        a = norm(fwd(open(os.path.join(D, o + '.out'), 'rb').read()))
        b = norm(open(os.path.join(D, o + '-r2.out'), 'rb').read())
        same = a == b
        ok &= same
        print('%-12s r1-mapped vs r2: %s' % (o, 'IDENTICAL (mod wall time)' if same else 'DIFFERENT'))
        if not same:
            for la, lb in zip(a.split(b'\n'), b.split(b'\n')):
                if la != lb:
                    print('   r1: ' + la.decode()); print('   r2: ' + lb.decode())
    # positive control: a changed number must be detected
    a = norm(fwd(open(os.path.join(D, 'factor171.out'), 'rb').read()))
    assert a != a.replace(b'0.9900', b'0.9901', 1)
    print('CTRL-FIRED compare (0.9900 -> 0.9901)')
    print('RELABEL171 compare: ' + ('PASS' if ok else 'FAIL'))
    return ok


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'compare':
        sys.exit(0 if compare() else 1)
    make()
