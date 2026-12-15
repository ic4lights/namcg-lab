# -*- coding: utf-8 -*-
"""Assemble proposal-r1.md from proposal-r1.template.md: the latex block is payload_src_r1.tex byte for byte;
hashes, kit lines and CERT lines are read from the files.  No TeX is typed here."""
import hashlib, os
HERE = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: open(os.path.join(HERE, f), 'rb').read()
t = rd('proposal-r1.template.md')
payload = rd('payload_src_r1.tex')
assert payload.endswith(b'\n') and b'\r' not in payload
t = t.replace(b'@@PAYLOAD@@\n', payload, 1)
for f in ('jet215.py', 'verify215_span.py', 'verify215.py', 'coeff215.py', 'make215_r1.py', 'test_pins_r1.py',
          'cert215_r1.py', 'edit215_r1.py', 'probe215.py'):
    t = t.replace(b'@@H:' + f.encode() + b'@@', hashlib.sha1(rd(f)).hexdigest()[:12].encode(), 1)
kv = dict(l.split('=', 1) for l in rd('pins_r1.txt').decode().split())
t = t.replace(b'@@SRC@@', ('%s, %s B' % (kv['SRC_SHA1'], kv['SRC_LEN'])).encode(), 1)
t = t.replace(b'@@INS@@', ('%s, %s B, %s CRLF' % (kv['INS_SHA1'], kv['INS_LEN'], kv['INS_CRLF'])).encode(), 1)
mk = rd('make215_r1-output.txt').decode().splitlines()
post = [l for l in mk if l.startswith('POST   sha1')][0].split()
t = t.replace(b'@@POST@@', ('%s, %s B' % (post[2], post[3])).encode(), 1)
keep = [l for l in mk if l.startswith(('SELFTEST', 'PRE ', 'PAYLOAD', 'payload guards', 'CTRL', 'POST', 'GUARD  escape',
                                       'GUARD  kit', 'anchor PRE', 'payload POST'))]
t = t.replace(b'@@MAKE@@', '\n'.join(keep).encode(), 1)
ce = rd('cert215_r1-output.txt').decode().splitlines()
keepc = [l for l in ce if l.startswith(('sequence', 'undefined', 'bibtex', 'Overfull', 'Output', 'throwaway', 'control',
                                        'CERT', 'overfull', 'closer count', 'negative', 'kit ok', '7052'))]
t = t.replace(b'@@CERT@@', '\n'.join(keepc).encode(), 1)
assert b'@@' not in t, t[t.index(b'@@') - 40:t.index(b'@@') + 40]
open(os.path.join(HERE, 'proposal-r1.md'), 'wb').write(t)
blk = t.split(b'```latex\n', 1)[1].split(b'```\n', 1)[0]
assert blk == payload, 'latex block differs from payload_src_r1.tex'
print('proposal-r1.md written, %d B; latex block == payload_src_r1.tex (%d B)' % (len(t), len(payload)))
