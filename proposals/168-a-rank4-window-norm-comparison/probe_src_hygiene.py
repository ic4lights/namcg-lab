# probe_src_hygiene.py -- item 168: inline-balance / inline-length / token-count
# scan of payload_src_r1.tex (pre-kit check; the kit re-checks on the CRLF bytes).
import re
src = open('payload_src_r1.tex', 'rb').read()
print('CRLF in source:', b'\r' in src)
lines = src.split(b'\n')
bad = [i + 1 for i, l in enumerate(lines) if l.count(b'\\(') != l.count(b'\\)')]
print('unbalanced-inline lines:', bad)
inl = re.findall(b'\\\\((.*?)\\\\)', src, re.S)
print('inline count:', len(inl), 'max inline body bytes:', max(len(m) for m in inl))
print('worst inline:', max(inl, key=len))
print('Lambda count:', len(re.findall(b'\\\\Lambda(?![A-Za-z])', src)))
print('ell count:', len(re.findall(b'\\\\ell(?![A-Za-z])', src)))
print('widetilde:', src.count(b'\\widetilde'), 'aligned pair:',
      src.count(b'\\begin{aligned}'), src.count(b'\\end{aligned}'))
print('disp:', src.count(b'\\['), src.count(b'\\]'), 'brace:',
      src.count(b'{') - src.count(b'\\{'), src.count(b'}') - src.count(b'\\}'))
print('ascii:', all(c < 128 for c in src), 'cite:', src.count(b'\\cite'),
      'label:', src.count(b'\\label'))
print('refs:', re.findall(b'\\\\ref\\{([^}]*)\\}', src))
print('trailing-ws lines:', [i + 1 for i, l in enumerate(lines) if l.endswith((b' ', b'\t'))])
print('Problem~A. count:', src.count(b'Problem~A.'))
print('ends single blank:', src.endswith(b'Problem~A.\n'))
print('double blank:', b'\n\n\n' in src, 'nonempty last:', lines[-1] == b'')
