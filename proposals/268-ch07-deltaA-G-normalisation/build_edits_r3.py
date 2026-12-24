"""Builds edits_r3.txt = edits_r2.txt (ch07 E1-E8, bytes unchanged) + ch06 E9 extracted from review-r2.md.
Run from the repo root: python proposals/268-ch07-deltaA-G-normalisation/build_edits_r3.py"""
import re
D = 'proposals/268-ch07-deltaA-G-normalisation/'
r2 = open(D + 'edits_r2.txt', 'rb').read()
assert r2.endswith(b'@@@ END\n') and b'\r' not in r2
rv = open(D + 'review-r2.md', 'rb').read().decode('utf-8')
f = re.findall(r'```latex\n(.*?)\n```', rv, re.S)
assert len(f) == 2, len(f)
old, new = f
blk = '@@@ FILE chapters/ch06-entanglement-equilibrium.tex\n@@@ OLD\n%s\n@@@ NEW\n%s\n@@@ END\n' % (old, new)
out = r2 + blk.encode('utf-8')
open(D + 'edits_r3.txt', 'wb').write(out)
print('edits_r3.txt written: %d B (edits_r2 %d B + E9 block)' % (len(out), len(r2)))
