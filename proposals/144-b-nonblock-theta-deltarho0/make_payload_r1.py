"""Item 144 r1 payload generator. Run from the repo root:
    python proposals/144-b-nonblock-theta-deltarho0/make_payload_r1.py [PRE_SHA1]
Pins PRE of appH, runs payload_kit guards (with positive controls) plus a hard-number guard with its own control,
splices the payload before the unique 'Nearest published statements' paragraph line, writes insert/spliced files."""
import sys
sys.path.insert(0, 'scripts')
import payload_kit as pk
FOLDER = 'proposals/144-b-nonblock-theta-deltarho0'
APPH = 'chapters/appH-microscopic-proofs.tex'
PIN = sys.argv[1] if len(sys.argv) > 1 else '3322fef563f10700472eb1b744383a8a743b02b5'
pre = pk.read(APPH)
print('PRE appH sha1=%s bytes=%d' % (pk.sha1(pre), len(pre)))
assert pk.sha1(pre) == PIN, 'PRE drift: re-pin'
ANCHOR = b'\paragraph{Nearest published statements and the reduced-action charge mechanism'
assert pre.count(ANCHOR) == 1
payload = pk.to_crlf_payload(open(FOLDER + '/payload_src_r1.tex', 'rb').read())
HARDNUM = ('hard-number', rb'(?:Chapter|Appendix|Section|Equation)~?\s*[0-9A-Z]\b')
cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', cite_keys=set(pk.bib_keys(pk.read('bib/namcg.bib'))),
                     extra_forbidden=[HARDNUM])
pk.check_payload(payload, cfg)
ctrl = pk._inject(payload, b' Chapter~5 ')
fired = 'hard-number' in pk.guards(ctrl, cfg)
print('CTRL-%s hard-number' % ('FIRED' if fired else 'DEAD')); assert fired
post = pk.splice_before(pre, ANCHOR, payload)
open(FOLDER + '/insert-r1.tex', 'wb').write(payload)
open(FOLDER + '/appH-spliced-r1.tex', 'wb').write(post)
print('INS  sha1=%s bytes=%d' % (pk.sha1(payload), len(payload)))
print('POST appH sha1=%s bytes=%d (PRE+INS=%d) anchor PRE L%d -> POST L%d' % (
    pk.sha1(post), len(post), len(pre) + len(payload), pk.line_of(pre, pre.index(ANCHOR)), pk.line_of(post, post.index(ANCHOR))))
i = pre.index(ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
print('SLICE-CHECK OK')
