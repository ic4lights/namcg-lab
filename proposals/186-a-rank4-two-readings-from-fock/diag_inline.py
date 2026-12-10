"""Diagnostic: list every inline math body in the payload with its byte length,
and report which guards fire. Run from the proposal folder. No repository write.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

BS = chr(92)
raw = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
p = pk.to_crlf_payload(raw)

open_paren = (BS + '(').encode()
close_paren = (BS + ')').encode()
bodies = re.findall(re.escape(open_paren) + b'(.*?)' + re.escape(close_paren), p, re.S)
print('n inline bodies:', len(bodies))
for m in sorted(bodies, key=len, reverse=True)[:8]:
    print(len(m), m[:130])

cfg = pk.GuardConfig(closer=b'and close nothing in Problem~A.' + b'\r\n\r\n',
                     closer_token=b'and close nothing in Problem~A')
cfg.labels = pk.chapter_labels()
print('guards:', pk.guards(p, cfg))