# lists inline-math bodies longer than the kit limit (90 B) in payload_src_r1.tex, with their start offsets
import os, re, sys
D = os.path.dirname(os.path.abspath(__file__))
fn = sys.argv[1] if len(sys.argv) > 1 else 'payload_src_r1.tex'
s = open(os.path.join(D, fn), 'rb').read()
for m in re.finditer(rb'\\\((.*?)\\\)', s, re.S):
    if len(m.group(1)) > 90:
        print(m.start(), len(m.group(1)), repr(m.group(0)))
