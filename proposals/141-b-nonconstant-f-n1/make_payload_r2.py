"""Item 141 r2 payload generator (review-r1 N1-N3, N5; bib entries unchanged, read from bib-insert-r1.bib). Run from the repo root:
    python proposals/141-b-nonconstant-f-n1/make_payload_r2.py
Pins PRE of appH and bib, runs the kit guards (with positive controls), the proposal's own extra guard
(no hard-coded chapter/appendix numbers, with its positive control), splices the payload before the unique
'Nearest published statements' paragraph line, appends the two BibTeX entries, writes the spliced files
into the proposal folder. Compile certificate: see the reproduction pack (payload_kit.py cert)."""
import sys, re, hashlib
sys.path.insert(0, 'scripts')
import payload_kit as pk

FOLDER = 'proposals/141-b-nonconstant-f-n1'
APPH = 'chapters/appH-microscopic-proofs.tex'
BIB = 'bib/namcg.bib'
pre = pk.read(APPH)
bib = pk.read(BIB)
print('PRE appH sha1=%s bytes=%d' % (pk.sha1(pre), len(pre)))
print('PRE bib  sha1=%s bytes=%d' % (pk.sha1(bib), len(bib)))
if len(sys.argv) > 2:
    assert pk.sha1(pre) == sys.argv[1] and pk.sha1(bib) == sys.argv[2], 'PRE drift: re-pin'

ANCHOR = b'\\paragraph{Nearest published statements and the reduced-action charge mechanism'
payload = pk.to_crlf_payload(open(FOLDER + '/payload_src_r2.tex', 'rb').read())
entries = pk.to_crlf_payload(open(FOLDER + '/bib-insert-r1.bib', 'rb').read())
keys_pre = pk.bib_keys(bib)
cite_keys = set(keys_pre) | {b'KabatStrassler1994', b'Sewell1982'}

HARDNUM = ('hard-number', rb'(?:Chapter|Appendix|Section|Equation)~?\s*[0-9A-Z]\b')
cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', cite_keys=cite_keys,
                     extra_forbidden=[HARDNUM])
pk.check_payload(payload, cfg)
ctrl = pk._inject(payload, b' Chapter~5 ')
fired = 'hard-number' in pk.guards(ctrl, cfg)
print('CTRL-%s hard-number' % ('FIRED' if fired else 'DEAD'))
assert fired

# split the two bib entries at each '@' and guard each (each must end with }CRLF)
parts = [b'@' + q.strip(b'\r\n') + b'\r\n' for q in entries.split(b'@') if q.strip()]
assert len(parts) == 2
kp = set(keys_pre)
bibpost = bib
for e in parts:
    pk.check_bib_entry(e, kp)
    kp |= set(re.findall(rb'@\w+\{([^,]+),', e))
    bibpost = pk.append_bib(bibpost, e)

post = pk.splice_before(pre, ANCHOR, payload)
open(FOLDER + '/appH-spliced-r2.tex', 'wb').write(post)
open(FOLDER + '/namcg-spliced-r2.bib', 'wb').write(bibpost)
open(FOLDER + '/insert-r2.tex', 'wb').write(payload)
crlf_entries = b''.join((b'\r\n' if k else b'') + e for k, e in enumerate(parts))
open(FOLDER + '/bib-insert-crlf-r2.bib', 'wb').write(crlf_entries)
assert bibpost == bib + b'\r\n' + crlf_entries, 'CRLF bib output != POST - PRE - CRLF'
print('BIB CRLF form (generator output) sha1=%s bytes=%d == POST bib minus PRE minus CRLF' % (pk.sha1(crlf_entries), len(crlf_entries)))
print('INS  sha1=%s bytes=%d' % (pk.sha1(payload), len(payload)))
print('POST appH sha1=%s bytes=%d (PRE+INS=%d) anchor line PRE L%d -> POST L%d'
      % (pk.sha1(post), len(post), len(pre) + len(payload), pk.line_of(pre, pre.index(ANCHOR)),
         pk.line_of(post, post.index(ANCHOR))))
print('POST bib  sha1=%s bytes=%d' % (pk.sha1(bibpost), len(bibpost)))
i = pre.index(ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
print('SLICE-CHECK OK')
