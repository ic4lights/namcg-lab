#!/usr/bin/env python3
"""Fill the two verbatim blocks of proposal-r2.md from payload_src_r2.tex and bib_payload_r2.bib (run once, from
the proposal folder). Asserts each placeholder occurs exactly once and that the filled blocks equal the files."""
P = 'proposal-r2.md'
doc = open(P, encoding='utf-8').read()
src = open('payload_src_r2.tex', encoding='ascii').read()
bib = open('bib_payload_r2.bib', 'rb').read().decode('ascii').replace('\r\n', '\n')
for ph in ('@@PAYLOAD_SRC_R2@@', '@@BIB_PAYLOAD_R2@@'):
    assert doc.count(ph) == 1, ph
doc = doc.replace('@@PAYLOAD_SRC_R2@@', src).replace('@@BIB_PAYLOAD_R2@@', bib)
assert src in doc and bib in doc and '@@' not in doc
open(P, 'w', encoding='utf-8', newline='\n').write(doc)
print('proposal-r2.md filled: payload %d B, bib entry %d B' % (len(src), len(bib)))
