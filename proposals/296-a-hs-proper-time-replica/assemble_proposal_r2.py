# Assembles proposal-r2.md = header (proposal_r2_head.md) + exact payload LF source + tail (proposal_r2_tail.md),
# so the latex block in the proposal is byte-identical to payload_src_appH_r2.tex.
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
head = open('proposal_r2_head.md', encoding='utf-8').read()
src = open('payload_src_appH_r2.tex', encoding='ascii').read()
tail = open('proposal_r2_tail.md', encoding='utf-8').read()
open('proposal-r2.md', 'w', encoding='utf-8', newline='\n').write(head + src + tail)
print('proposal-r2.md assembled; payload block identical to payload_src_appH_r2.tex:', src in open('proposal-r2.md', encoding='utf-8').read())
