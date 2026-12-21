"""Write the round-2 spliced appH bytes (POST) to a scratch file OUTSIDE the repository, for the
out-of-repo compile certificate.  Re-derives the splice from the pinned PRE and the standalone
payload_r2.tex, and asserts the kit splice equals independent slicing (POST = PRE + payload)."""
import hashlib
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk  # noqa: E402

PRE_SHA = '160d9fbb9f18f592a39de3f4d9dd7f572bae869e'
PRE_LEN = 1391233
PAY_SHA = '17840ee15869c2f9f2175209431e4f0ac3112f08'
PAY_LEN = 4813
ANCHOR = (b'\\paragraph{The interface-deformed cone operator '
          b'(model classification; not closure).}')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.environ.get('TEMP', '/tmp'),
                                                         'appH_spliced_r2.tex')

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA, length=PRE_LEN)
pay_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'payload_r2.tex'), 'rb').read()
assert hashlib.sha1(pay_src).hexdigest() == PAY_SHA and len(pay_src) == PAY_LEN, 'payload pin'
pay = pk.to_crlf_payload(pay_src)
assert hashlib.sha1(pay).hexdigest() == '399f85cad1eaccd6a487fa9a4499e18a9f9e28df', len(pay)

assert pre.count(ANCHOR) == 1
i = pre.index(ANCHOR)
post = pk.splice_before(pre, ANCHOR, pay)
assert post == pre[:i] + pay + pre[i:], 'kit splice != slicing'
assert len(post) == len(pre) + len(pay)

os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True)
open(OUT, 'wb').write(post)
back = open(OUT, 'rb').read()
assert back == post
print('PRE  %s  %d B' % (hashlib.sha1(pre).hexdigest(), len(pre)))
print('PAY  %s  %d B (CRLF %d)' % (hashlib.sha1(pay).hexdigest(), len(pay), pay.count(pk.CRLF)))
print('POST %s  %d B' % (hashlib.sha1(back).hexdigest(), len(back)))
print('wrote %s' % os.path.abspath(OUT))