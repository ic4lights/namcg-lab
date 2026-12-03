# probe_inline.py -- list payload inline math bodies with length > 30 (item 163 helper)
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

src = open('proposals/163-b-edge-log-order-coefficient/payload_src_r1.tex', 'rb').read()
block = pk.CRLF.join([l for l in src.split(b'\n') if l and not l.startswith(b'@@')])
for m in re.findall(rb'\\\((.*?)\\\)', block, re.S):
    if len(m) > 30:
        print(len(m), m)
