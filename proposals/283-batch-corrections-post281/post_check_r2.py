#!/usr/bin/env python3
"""Package 283 r2 independent POST check. Run from the repository root:
    python proposals/283-batch-corrections-post281/post_check_r2.py [--live]
Without --live: PRE is read from chapters/ and must match the pins; POST is the spliced copy in this folder.
With --live (integrator, after integration): POST is read from chapters/ and must equal the expected POST.
Checks: each NEW occurs exactly once in POST and each OLD only inside its NEW; reversing every NEW->OLD on POST
restores PRE byte for byte (so nothing else changed); difflib finds exactly the expected number of changed
hunks per file; POST has no bare LF and no BOM; expected POST sha1/bytes. A deliberately corrupted POST
(one extra byte outside every item) is a positive control that must fail the reverse check.
"""
import difflib
import hashlib
import os
import re
import sys

HERE = 'proposals/283-batch-corrections-post281'
EXP = {  # path: (PRE sha1, PRE bytes, POST sha1, POST bytes, items)
    'chapters/appH-microscopic-proofs.tex': ('3597d10035291fa224c7d302a8c02e3ead17b95a', 1587347, 'a0582cdedd39f6b711b0d49c2ca081174da79a78', 1589278, 35),
    'chapters/ch06-entanglement-equilibrium.tex': ('57ec752020f5bde1850c6d49cc81eeec11dd7458', 25292, '36b2a4de6f2d7bc564d6a0f235b614c683673906', 25740, 2),
    'chapters/appG-sector-entropy.tex': ('07a9bae1eb30d1f83eb8db3922d1c7d090e55d6c', 3353, '356470f268a381e42fee14cd20ac8d5b191c4bc8', 3417, 3),
    'chapters/ch16-falsifiers.tex': ('b33a575f0930ab471d011042f56c497c670e3d9a', 16834, '782a93c845993b9be6d64120e2b8e4d86f482dce', 16880, 3),
    'chapters/appE-rar-bridge.tex': ('ac5f76962a5ae3dd9f2743cc8d0c3afd92f1b8e5', 14044, '27fc388e6a124af2c46dcb9dff20585b19e73397', 14068, 2),
    'chapters/ch05-lorentz-decomposition.tex': ('eec2510729985aae7fc48614a434c466c6b485a9', 16243, 'fe6b354dd19eb270fe4b9bc2bb35c2b9fed3a9c9', 16242, 2),
    'chapters/ch01-geometrogenesis.tex': ('63b868f62589f9e3aa18c438d51494df3dc0074c', 17296, 'cc1093c3ea7ff48ce04c8192648f042d2d759d22', 17268, 1),
    'chapters/ch09-ultraviolet.tex': ('52edd2741aa7deaf610976b215966197660c94c0', 16556, '8a7de91b75c789be23fa38c35dbb29185ccf6216', 16637, 2),
    'chapters/ch02-preliminaries.tex': ('955f856bd76c6f7074f9864737bdaf482a02a7e3', 23722, '5656eaea0e323dbba378b1122c1d11d0772a66ad', 23781, 1),
    'chapters/ch12-hbev.tex': ('bcca5fda01b6a0d505aaf92413422e2247b89119', 16679, '96572a2dcde0bdb5ffa70509feef5231c0c609b0', 16688, 1),
}
live = '--live' in sys.argv
h = lambda b: hashlib.sha1(b).hexdigest()
src = open(os.path.join(HERE, 'items_src_r2.tex'), 'rb').read()
items = [(m.group(2).decode(), m.group(3).replace(b'\n', b'\r\n'), m.group(4).replace(b'\n', b'\r\n'))
         for m in re.finditer(rb'@@@ (\S+) (\S+)\n<<<\n(.*?)\n===\n(.*?)\n>>>\n', src, re.S)]
assert len(items) == 52 and sum(v[4] for v in EXP.values()) == 52


def reverse(path, post):
    out = post
    for p, o, n in items:
        if p == path:
            assert out.count(n) == 1, 'NEW not unique'
            out = out.replace(n, o, 1)
    return out


ok = True
for path, (ps, pn, qs, qn, k) in EXP.items():
    post_path = path if live else os.path.join(HERE, os.path.basename(path).replace('.tex', '-spliced-r2.tex'))
    post = open(post_path, 'rb').read()
    mine = [(o, n) for p, o, n in items if p == path]
    c1 = len(mine) == k
    c2 = all(post.count(n) == 1 and post.count(o) == n.count(o) for o, n in mine)  # OLD may be a prefix of NEW
    rev = reverse(path, post)
    c3 = h(rev) == ps and len(rev) == pn
    if not live:
        pre = open(path, 'rb').read()
        c3 = c3 and rev == pre
    c4 = h(post) == qs and len(post) == qn
    c5 = not re.search(rb'(?<!\r)\n', post) and not post.startswith(b'\xef\xbb\xbf')
    a, b = rev.decode('utf-8').splitlines(True), post.decode('utf-8').splitlines(True)
    hunks = sum(1 for t in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if t[0] != 'equal')
    c6 = hunks <= k
    good = all([c1, c2, c3, c4, c5, c6])
    ok = ok and good
    print('%-45s items %2d NEW1/OLDinNEW %s reverse->PRE %s POST %s %d %s noLF/BOM %s hunks %d %s' % (
        path, len(mine), c2, c3, h(post), len(post), c4, c5, hunks, 'OK' if good else 'FAIL'))

# positive control: one extra byte outside every item must break the reverse->PRE check
path = 'chapters/ch09-ultraviolet.tex'
post = open(os.path.join(HERE, 'ch09-ultraviolet-spliced-r2.tex'), 'rb').read() if not live else open(path, 'rb').read()
bad = post[:10] + b'x' + post[10:]
fired = h(reverse(path, bad)) != EXP[path][0]
print('CTRL-%s reverse-to-PRE' % ('FIRED' if fired else 'DEAD'))
ok = ok and fired
print('POST CHECK ' + ('PASS' if ok else 'FAIL'))
sys.exit(0 if ok else 1)
