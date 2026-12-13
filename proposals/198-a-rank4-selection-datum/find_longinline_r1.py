# -*- coding: utf-8 -*-
"""Find the inline math body that trips the max_inline guard.
Run:  python -X utf8 proposals/198-a-rank4-selection-datum/find_longinline_r1.py
"""
import re
import sys
sys.path.insert(0, 'scripts')
import payload_kit as pk

raw = open('proposals/198-a-rank4-selection-datum/payload_src_r1.tex', 'rb').read()
payload = pk.to_crlf_payload(raw)
pat = re.compile(rb'\\\((.*?)\\\)', re.S)
bodies = pat.findall(payload)
print('total inline bodies:', len(bodies))
lens = sorted((len(b) for b in bodies), reverse=True)[:6]
print('longest body lengths:', lens)
for b in bodies:
    if len(b) > 85:
        print('LONG (%d): %r' % (len(b), b))