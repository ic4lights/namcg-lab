# _fix_r1.py -- one-shot line fix for make_payload_r1.py token pin escaping.
p = 'proposals/164-a-rank4-noncentral-left-action-locus/make_payload_r1.py'
raw = open(p, 'rb').read()
eol = b'\r\n' if b'\r\n' in raw else b'\n'
lines = raw.split(eol)
BS = chr(92).encode()
Q = chr(39).encode()
fixed = 0
for i, ln in enumerate(lines):
    if b'token_counts=' in ln:
        lines[i] = (b'                     token_counts={rb' + Q + b'close nothing in Problem~A' + Q +
                    b': 1, rb' + Q + BS + b'mathcal A' + Q + b': 2},')
        fixed += 1
    if b'token-count:' in ln and b'mathcal' in ln:
        lines[i] = (b'                  (rb' + Q + b'token-count:' + BS + b'mathcal A' + Q +
                    b', rb' + Q + b' ' + BS + b'mathcal A ' + Q + b')]:')
        fixed += 1
assert fixed == 2, 'fixed %d' % fixed
open(p, 'wb').write(eol.join(lines))
for l in lines:
    if b'mathcal' in l:
        print(l)
print('FIXPASS')
