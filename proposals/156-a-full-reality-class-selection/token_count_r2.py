# token_count_r2.py -- exact token and inline-size audit of payload_src_r2.tex (kit regex semantics).
import io, os, re
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'payload_src_r2.tex')
b = io.open(p, 'rb').read()
for tok in (b'\\bar', b'\\sigma', b'\\alpha', b'\\mathrm', b'\\neq', b'\\varphi',
            b'\\tau', b'\\theta', b'\\mathcal', b'\\nu', b'\\paragraph', b'\\hat', b'\\ker', b'\\in'):
    print(tok.decode('latin-1'), len(re.findall(re.escape(tok) + b'(?![A-Za-z])', b)))
ms = re.findall(b'\\(' + b'(.*?)' + b'\\)', b, re.S)
print('ninline', len(ms))
print('maxinline', max(len(m) for m in ms))
for m in sorted(ms, key=len, reverse=True)[:4]:
    print('  ', len(m), m[:80])
print('closer', b.count(b'do not close Problem~A.'))
print('inl-open', b.count(b'\\('), 'inl-close', b.count(b'\\)'), 'disp-open', b.count(b'\\['), 'disp-close', b.count(b'\\]'))
MAXOK = 61
assert max(len(m) for m in ms) <= MAXOK, 'inline math exceeds r1 baseline %d chars' % MAXOK
print('MAXINLINE-OK <=', MAXOK)
