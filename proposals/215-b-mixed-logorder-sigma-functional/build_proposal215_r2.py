# -*- coding: utf-8 -*-
"""Assemble proposal-r2.md from proposal-r2.template.md: the latex block is payload_src_r2.tex byte for byte; the
r1 -> r2 diff, hashes, kit lines, symbolic/independence and CERT lines are read from the files.  No TeX is typed
here, and no backslash occurs in this file (newline = bytes([10]))."""
import hashlib, os
HERE = os.path.dirname(os.path.abspath(__file__))
NL = bytes([10])
rd = lambda f: open(os.path.join(HERE, f), 'rb').read()
t = rd('proposal-r2.template.md')
payload = rd('payload_src_r2.tex')
assert payload.endswith(NL) and bytes([13]) not in payload
t = t.replace(b'@@PAYLOAD@@' + NL, payload, 1)
t = t.replace(b'@@DIFF@@' + NL, rd('payload_r1_r2.diff'), 1)
for f in ('sym215_r2.py', 'indep215_r2.py', 'edit215_r2.py', 'make215_r2.py', 'test_pins_r2.py', 'cert215_r2.py',
          'build_proposal215_r2.py', 'jet215.py', 'jet211.py', 'verify215.py', 'verify215_span.py', 'coeff215.py'):
    t = t.replace(b'@@H:' + f.encode() + b'@@', hashlib.sha1(rd(f)).hexdigest()[:12].encode())
kv = dict(l.split('=', 1) for l in rd('pins_r2.txt').decode().split())
t = t.replace(b'@@SRC@@', ('%s, %s B' % (kv['SRC_SHA1'], kv['SRC_LEN'])).encode())
t = t.replace(b'@@INS@@', ('%s, %s B, %s CRLF' % (kv['INS_SHA1'], kv['INS_LEN'], kv['INS_CRLF'])).encode())
mk = rd('make215_r2-output.txt').decode().splitlines()
post = [l for l in mk if l.startswith('POST   sha1')][0].split()
t = t.replace(b'@@POST@@', ('%s, %s B' % (post[2], post[3])).encode())
keep = [l for l in mk if l.startswith(('SELFTEST', 'PRE ', 'PAYLOAD', 'payload guards', 'CTRL', 'POST', 'GUARD',
                                       'anchor PRE', 'payload POST'))]
t = t.replace(b'@@MAKE@@', NL.join(x.encode() for x in keep), 1)
t = t.replace(b'@@SYM@@', NL.join(x.encode() for x in rd('sym215_r2-output.txt').decode().splitlines()), 1)
t = t.replace(b'@@INDEP@@', NL.join(x.encode() for x in rd('indep215_r2-output.txt').decode().splitlines()), 1)
ce = rd('cert215_r2-output.txt').decode().splitlines()
keepc = [l for l in ce if l.startswith(('new probes', 'sequence', 'undefined', 'bibtex', 'Overfull', 'Output', 'throwaway',
                                        'control', 'CERT', 'overfull', 'closer count', 'negative', 'kit ok', 'probe', '6568'))]
t = t.replace(b'@@CERT@@', NL.join(x.encode() for x in keepc), 1)
assert b'@@' not in t, t[t.index(b'@@') - 40:t.index(b'@@') + 40]
assert bytes([13]) not in t
open(os.path.join(HERE, 'proposal-r2.md'), 'wb').write(t)
blk = t.split(b'```latex' + NL, 1)[1].split(b'```' + NL, 1)[0]
assert blk == payload, 'latex block differs from payload_src_r2.tex'
print('proposal-r2.md written, %d B; latex block == payload_src_r2.tex (%d B)' % (len(t), len(payload)))
