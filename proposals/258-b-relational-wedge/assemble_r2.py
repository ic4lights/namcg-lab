"""Assemble proposal-r2.md from its parts with the payload source embedded byte-identically; remove the parts."""
import os
D = 'proposals/258-b-relational-wedge/'
parts = ['_r2_head.md', '_r2_body1.md', 'payload_src_r2.tex', '_r2_body2.md']
out = ''.join(open(D + p, encoding='utf-8').read() for p in parts)
open(D + 'proposal-r2.md', 'w', encoding='utf-8', newline='\n').write(out)
pay = open(D + 'payload_src_r2.tex', encoding='utf-8').read()
print('latex block synced:', ('```latex\n' + pay + '```') in out, 'bytes', len(out.encode('utf-8')))
for p in ('_r2_head.md', '_r2_body1.md', '_r2_body2.md'):
    os.remove(D + p)
