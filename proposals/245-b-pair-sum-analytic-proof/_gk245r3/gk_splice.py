import hashlib, os, sys
sys.path.insert(0, 'scripts')
import payload_kit as pk

pre = pk.read('chapters/appH-microscopic-proofs.tex',
              sha1='a88867eebc603ea5aae7cb15f3d041946d1433a6', length=1389496)
anchor = pre.split(b'\r\n')[2594]
assert pre.count(anchor) == 1 and pre.find(anchor) == 369975
stored = open('proposals/245-b-pair-sum-analytic-proof/payload_r3.tex', 'rb').read()
assert hashlib.sha1(stored).hexdigest() == 'e9c291b83adff55d90a2d7d4ea2b26944117719a'
payload = pk.to_crlf_payload(stored)
print('stored block      :', len(stored), 'B, CRLF', stored.count(b'\r\n'), ', bare LF', stored.count(b'\n') - stored.count(b'\r\n'))
print('crlf payload (kit):', len(payload), 'B, lines', payload.count(b'\r\n'), ', ends CRLF CRLF:', payload.endswith(b'\r\n\r\n'))
post = pk.splice_before(pre, anchor, payload)   # kit enforces anchor count, blank before, payload tail, slicing equality
print('PRE  :', len(pre), 'B,', pre.count(b'\r\n'), 'CRLF,', pre.count(b'\n') - pre.count(b'\r\n'), 'bare LF')
print('POST :', len(post), 'B,', post.count(b'\r\n'), 'CRLF,', post.count(b'\n') - post.count(b'\r\n'), 'bare LF')
print('inserted by slicing:', len(post) - len(pre), 'B  (model in proposal-r3.md L349-351 says 1760)')
print('POST sha1:', hashlib.sha1(post).hexdigest())
print('POST starts BOM:', post.startswith(b'\xef\xbb\xbf'))
# join inspection
i = post.find(anchor)
print('--- 3 lines before anchor in POST ---')
for k in range(3):
    print(repr(post.split(b'\r\n')[post[:i].count(b'\r\n') - 3 + k][:80]))
print('--- payload first/last lines in POST ---')
pl = post.split(b'\r\n')
j = next(k for k, L in enumerate(pl) if L.startswith(b'\paragraph{Analytic structure'))
print('first:', repr(pl[j][:70]))
print('last :', repr(pl[j + 23][:70]))
print('next :', repr(pl[j + 24][:70]))
print('after:', repr(pl[j + 25][:70]))
os.makedirs('proposals/245-b-pair-sum-analytic-proof/_gk245r3/splice', exist_ok=True)
open('proposals/245-b-pair-sum-analytic-proof/_gk245r3/splice/appH-spliced.tex', 'wb').write(post)
print('wrote _gk245r3/splice/appH-spliced.tex')
