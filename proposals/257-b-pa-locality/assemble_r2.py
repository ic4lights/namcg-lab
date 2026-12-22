"""Assemble proposal-r2.md from _r2_head.md + _r2_body.md, inserting payload_src_r2.tex verbatim.
Run from the proposal folder: python assemble_r2.py
"""
import os
here = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: open(os.path.join(here, f), encoding='utf-8').read()
src = rd('payload_src_r2.tex')
head, body = rd('_r2_head.md'), rd('_r2_body.md')
assert body.count('@@PAYLOAD@@') == 1
doc = head + body.replace('@@PAYLOAD@@', src.rstrip('\n'))
blk = doc.split('```latex\n')[1].split('\n```')[0]
assert blk + '\n' == src, 'latex block not verbatim'
open(os.path.join(here, 'proposal-r2.md'), 'w', encoding='utf-8', newline='\n').write(doc)
print('proposal-r2.md written; latex block == payload_src_r2.tex: True;', len(doc.encode('utf-8')), 'B')
