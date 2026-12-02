r"""Item 149 r2 compile-certificate runner. Run from the repository root:

    python -I proposals/149-a-rank4-statelevel-egorov-bridge/make_cert_r2.py

Rebuilds the payload from payload_src_r2.tex, re-runs the payload guards and the splice (pins PRE/INS/POST,
identical to make_payload.py), then compiles an OUT-OF-REPO copy of the book with
chapters/appH-microscopic-proofs.tex replaced by the spliced bytes, and prints the certificate.
Expected invariants: CERT PASS, rc=[0, 0, 0, 0], undefined citations/references 0, multiply defined 0,
Overfull > 2.0pt count 0, the three probes each 1 (page count tracks the current tree; 477 at submission).
The scratch tree lives in %TEMP% and is removed at the end; nothing in the repository is written."""
import sys, os, hashlib, tempfile, shutil
sys.path.insert(0, 'scripts')
import payload_kit as pk

HERE = os.path.dirname(os.path.abspath(__file__))
PRE_SHA1 = 'd342a745b1e42e695d76efa70a7d30d6b8c7ec2e'
POST_SHA1 = '5d7f55f9ff82b8c96331b7d6ce1efe58e801b020'
pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=979674)
ANCHOR = b'\\paragraph{Missing step.}\r\nAn error-controlled identification of the algebraic inclusion'
assert pre.count(ANCHOR) == 1, 'anchor not unique'
keys = pk.bib_keys(open('bib/namcg.bib', 'rb').read())
cfg = pk.GuardConfig(closer=b'does not close Problem~A.\r\n\r\n',
                     closer_token=b'does not close Problem~A', cite_keys=keys)
src = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()
payload = pk.to_crlf_payload(src)
pk.check_payload(payload, cfg)
post = pk.splice_before(pre, ANCHOR, payload)
assert hashlib.sha1(post).hexdigest() == POST_SHA1, 'POST pin mismatch (payload drifted)'
scratch = tempfile.mkdtemp(prefix='s149cert_')
try:
    ok, lines = pk.compile_cert(
        scratch, {'chapters/appH-microscopic-proofs.tex': post},
        probes=('Egorov', 'Per-order vanishing', 'exact finite-time Egorov identity'),
        tag='cert149r2', keep=False)
finally:
    shutil.rmtree(scratch, ignore_errors=True)
print('\n'.join(lines))
print('CERT-EXIT ' + ('PASS' if ok else 'FAIL'))
