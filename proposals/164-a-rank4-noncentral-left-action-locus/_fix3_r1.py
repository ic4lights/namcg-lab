# _fix3_r1.py -- rebuild the V8 control block of verify_164_r1.py byte-exactly
# (heredoc/patch escaping had dropped a backslash level and left a tail line).
p = 'proposals/164-a-rank4-noncentral-left-action-locus/verify_164_r1.py'
B = chr(92).encode()
raw = open(p, 'rb').read()
eol = b'\r\n' if b'\r\n' in raw else b'\n'
lines = raw.split(eol)
i0 = next(i for i, l in enumerate(lines) if l.startswith(b'mutp = payload[:20]'))
i1 = next(i for i in range(i0, len(lines)) if b'> 53))' in lines[i])
assert i1 == i0 + 3, (i0, i1)
INLPAT = rb'\\\((.*?)\\\)'
new = [b"INLPAT = rb" + chr(39).encode() + INLPAT + chr(39).encode(),
       b"mutp = payload[:20] + B + b'(' + b'a' * 54 + B + b')' + payload[20:]",
       b"ctl('V8.C.long-inline-teeth', fired(all(len(m) <= 53 for m in bodies)",
       b"                                and not all(len(m) <= 53 for m in re.findall(INLPAT, mutp, re.S))))"]
lines[i0:i1 + 1] = new
open(p, 'wb').write(eol.join(lines))
import py_compile
py_compile.compile(p, doraise=True)
for i in range(i0 - 1, i0 + len(new) + 1):
    print(i + 1, lines[i])
print('FIX3PASS')
