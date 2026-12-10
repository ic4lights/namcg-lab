import io
p = 'proposals/185-a-rank4-hquad-specification/make185_r2.py'
d = open(p, 'rb').read()
old = b"ANCHOR = (b'\\\\paragraph{Missing step.}\\\\r\\\\n'"
new = b"ANCHOR = (b'\\\\paragraph{Missing step.}' + b'\\r\\n'"
assert d.count(old) == 1, 'anchor-fix pattern not found exactly once: %d' % d.count(old)
d = d.replace(old, new)
open(p, 'wb').write(d)
print('fixed: ANCHOR first line now ends with a real CRLF via explicit b\'\\r\\n\'')