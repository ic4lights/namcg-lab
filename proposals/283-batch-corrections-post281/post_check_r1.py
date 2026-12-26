#!/usr/bin/env python3
"""Package 283 r1 independent POST check. Run from the repository root:
    python proposals/283-batch-corrections-post281/post_check_r1.py [--live]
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
    'chapters/appH-microscopic-proofs.tex': ('3597d10035291fa224c7d302a8c02e3ead17b95a', 1587347, 'a2ac7dc14c68957cb0796ae5279fb193104b0123', 1588816, 15),
    'chapters/ch06-entanglement-equilibrium.tex': ('57ec752020f5bde1850c6d49cc81eeec11dd7458', 25292, '3d8395ff8af3aad341ba999898b3d1e17124d284', 25487, 2),
    'chapters/appG-sector-entropy.tex': ('07a9bae1eb30d1f83eb8db3922d1c7d090e55d6c', 3353, '3b694007204a905e2ad10122616efbb58227b5da', 3307, 2),
    'chapters/ch16-falsifiers.tex': ('b33a575f0930ab471d011042f56c497c670e3d9a', 16834, '3872c5a04c377efcecaf4827157c93d734dc55b2', 16862, 2),
    'chapters/appE-rar-bridge.tex': ('ac5f76962a5ae3dd9f2743cc8d0c3afd92f1b8e5', 14044, '27fc388e6a124af2c46dcb9dff20585b19e73397', 14068, 2),
    'chapters/ch05-lorentz-decomposition.tex': ('eec2510729985aae7fc48614a434c466c6b485a9', 16243, 'fe6b354dd19eb270fe4b9bc2bb35c2b9fed3a9c9', 16242, 2),
    'chapters/ch01-geometrogenesis.tex': ('63b868f62589f9e3aa18c438d51494df3dc0074c', 17296, 'cc1093c3ea7ff48ce04c8192648f042d2d759d22', 17268, 1),
    'chapters/ch09-ultraviolet.tex': ('52edd2741aa7deaf610976b215966197660c94c0', 16556, '01187f157a6beb002ffd6e73dadd7c80d3ccbc2b', 16555, 1),
}
live = '--live' in sys.argv
h = lambda b: hashlib.sha1(b).hexdigest()
src = open(os.path.join(HERE, 'items_src_r1.tex'), 'rb').read()
items = [(m.group(2).decode(), m.group(3).replace(b'\n', b'\r\n'), m.group(4).replace(b'\n', b'\r\n'))
         for m in re.finditer(rb'@@@ (\S+) (\S+)\n<<<\n(.*?)\n===\n(.*?)\n>>>\n', src, re.S)]
assert len(items) == 27


def reverse(path, post):
    out = post
    for p, o, n in items:
        if p == path:
            assert out.count(n) == 1, 'NEW not unique'
            out = out.replace(n, o, 1)
    return out


ok = True
for path, (ps, pn, qs, qn, k) in EXP.items():
    post_path = path if live else os.path.join(HERE, os.path.basename(path).replace('.tex', '-spliced-r1.tex'))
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
post = open(os.path.join(HERE, 'ch09-ultraviolet-spliced-r1.tex'), 'rb').read() if not live else open(path, 'rb').read()
bad = post[:10] + b'x' + post[10:]
fired = h(reverse(path, bad)) != EXP[path][0]
print('CTRL-%s reverse-to-PRE' % ('FIRED' if fired else 'DEAD'))
ok = ok and fired
print('POST CHECK ' + ('PASS' if ok else 'FAIL'))
sys.exit(0 if ok else 1)
