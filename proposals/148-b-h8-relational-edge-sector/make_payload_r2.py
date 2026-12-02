"""Item 148 r2 payload generator.  Run from the repo root:
    python proposals/148-b-h8-relational-edge-sector/make_payload_r2.py [PRE_SHA1 PRE_BYTES]
Pins PRE, loads payload_src_r2.tex, runs the payload_kit guards (each with a firing positive control), the
kit's escape_survival (source vs payload backslash-command multiset) and one proposal guard with its own
positive control (MACRO: \\LUV must be used as a macro, never as bare LUV), splices the paragraph before the
'Nearest published statements' anchor, writes insert-r2.tex and appH-spliced-r2.tex, prints PRE/INS/POST and
recomputes POST independently by slicing.  The compile certificate is a separate kit call (see the proposal)."""
import sys, re, os, hashlib
sys.path.insert(0, 'scripts')
import payload_kit as pk

HERE = 'proposals/148-b-h8-relational-edge-sector'
PRE_SHA1 = sys.argv[1] if len(sys.argv) > 2 else 'd442e4e23f46f55d5ce8159de52dca8545a2fe61'
PRE_BYTES = int(sys.argv[2]) if len(sys.argv) > 2 else 971672
pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_BYTES)
ANCHOR = b'\\paragraph{Nearest published statements and the reduced-action charge mechanism'
assert pre.count(ANCHOR) == 1, 'anchor not unique'

src = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()
payload = pk.to_crlf_payload(src)
keys = pk.bib_keys(open('bib/namcg.bib', 'rb').read())
cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', cite_keys=keys)
pk.check_payload(payload, cfg)
diff = pk.escape_survival(src, payload)
print('escape_survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
# kit control for escape_survival: a payload with one \rho eaten must differ
mut = payload.replace(b'\\rho', b'ho', 1)
fired = bool(pk.escape_survival(src, mut))
print('CTRL-%s escape_survival (\\rho -> ho)' % ('FIRED' if fired else 'DEAD'))
assert fired


def macro_guard(p):
    return ['bare-LUV'] if re.search(rb'(?<!\\)LUV', p) else []


b = macro_guard(payload)
print('MACRO guard: ' + ('CLEAN' if not b else repr(b)))
assert not b
fired = bool(macro_guard(payload.replace(b'\\LUV', b'LUV', 1)))
print('CTRL-%s MACRO (\\LUV -> LUV)' % ('FIRED' if fired else 'DEAD'))
assert fired

post = pk.splice_before(pre, ANCHOR, payload)
i = pre.find(ANCHOR)
post2 = pre[:i] + payload + pre[i:]
assert post == post2, 'POST slice mismatch'
assert len(post) == len(pre) + len(payload)
open(os.path.join(HERE, 'insert-r2.tex'), 'wb').write(payload)
open(os.path.join(HERE, 'appH-spliced-r2.tex'), 'wb').write(post)
h = lambda x: hashlib.sha1(x).hexdigest()
print('PRE  %s / %d B' % (h(pre), len(pre)))
print('INS  %s / %d B' % (h(payload), len(payload)))
print('POST %s / %d B' % (h(post), len(post)))
print('SLICE-CHECK OK; anchor line %d (PRE)' % (pre[:i].count(b'\n') + 1))
pk.splice_report(pre, payload, post, ANCHOR)
