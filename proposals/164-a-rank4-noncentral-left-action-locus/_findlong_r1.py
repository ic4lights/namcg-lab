# _findlong_r1.py -- list inline-math bodies over cfg.max_inline in the payload.
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

src = open('proposals/164-a-rank4-noncentral-left-action-locus/payload_src_r1.tex', 'rb').read()
lines = [ln for ln in src.split(b'\n') if ln and not ln.startswith(b'@@')]
payload = pk.CRLF.join(lines) + pk.CRLF + pk.CRLF
bodies = re.findall(rb'\\\((.*?)\\\)', payload, re.S)
print('bodies=%d' % len(bodies))
over = [m for m in bodies if len(m) > 53]
print('over53=%d' % len(over))
for m in over:
    print(len(m), m)
b = sorted(bodies, key=len, reverse=True)
for m in b[:4]:
    print('top', len(m), m)
