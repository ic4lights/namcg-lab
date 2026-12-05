# probe_src_hygiene.py -- item 168: inline-balance / inline-length / token-count
# scan of payload_src_r1.tex (pre-kit check; the kit re-checks on the CRLF bytes),
# plus a payload-level check of payload-r1.tex.
import re, os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
print('CRLF in source:', b'\r' in src)
lines = src.split(b'\n')
bad = [i + 1 for i, l in enumerate(lines) if l.count(b'\\(') != l.count(b'\\)')]
print('unbalanced-inline lines:', bad)
inl = re.findall(rb'\\\((.*?)\\\)', src, re.S)
print('inline count:', len(inl), 'max inline body bytes:', max(len(m) for m in inl))
print('worst inline:', max(inl, key=len))
print('Lambda count:', len(re.findall(rb'\\Lambda(?![A-Za-z])', src)))
print('ell count:', len(re.findall(rb'\\ell(?![A-Za-z])', src)))
print('widetilde:', src.count(b'\\widetilde'), 'aligned pair:',
      src.count(b'\\begin{aligned}'), src.count(b'\\end{aligned}'))
print('disp:', src.count(b'\\['), src.count(b'\\]'), 'brace:',
      src.count(b'{') - src.count(b'\\{'), src.count(b'}') - src.count(b'\\}'))
print('ascii:', all(c < 128 for c in src), 'cite:', src.count(b'\\cite'),
      'label:', src.count(b'\\label'))
print('refs:', re.findall(rb'\\ref\{([^}]*)\}', src))
print('trailing-ws lines:', [i + 1 for i, l in enumerate(lines) if l.endswith((b' ', b'\t'))])
print('Problem~A. count:', src.count(b'Problem~A.'))
print('double blank:', b'\n\n\n' in src)

# payload-level check (the artifact the integrator splices)
pay = open(os.path.join(HERE, 'payload-r1.tex'), 'rb').read()
print('--- payload-r1.tex ---')
print('len:', len(pay), 'CRLF count:', pay.count(b'\r\n'), 'bare LF:',
      len(re.findall(rb'(?<!\r)\n', pay)), 'bare CR:', len(re.findall(rb'\r(?!\n)', pay)))
print('BOM:', pay.startswith(b'\xef\xbb\xbf'), 'ascii:', all(c < 128 for c in pay))
print('ends closer:', pay.endswith(b'closes nothing in Problem~A.\r\n\r\n'))
print('starts paragraph:', pay.startswith(b'\\paragraph{'))
print('double blank:', b'\r\n\r\n\r\n' in pay)
print('inline count:', len(re.findall(rb'\\\((.*?)\\\)', pay, re.S)),
      'max inline body bytes:', max(len(m) for m in re.findall(rb'\\\((.*?)\\\)', pay, re.S)))