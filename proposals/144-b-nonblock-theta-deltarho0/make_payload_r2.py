"""Item 144 r2 payload generator. Run from the repo root:
    python proposals/144-b-nonblock-theta-deltarho0/make_payload_r2.py [PRE_SHA1]
Pins PRE of appH; kit guards with positive controls; hard-number guard (own control); r2 escape guards
(review-r1 finding 1), each with a positive control and each also run on the corrupted r1 insert, which they must flag:
  ESC-TOKENS  every backslash-letter command of the source survives byte-for-byte into the payload;
  ESC-INLINE  every payload line has balanced \( ... \) (an eaten escape that breaks a line splits a formula);
  ESC-TAIL    no payload line begins with a command tail left by an eaten escape (ho, heta, au, abla, ...)."""
import sys, re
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
src = open(FOLDER + '/payload_src_r2.tex', 'rb').read()
payload = pk.to_crlf_payload(src)
HARDNUM = ('hard-number', rb'(?:Chapter|Appendix|Section|Equation)~?\s*[0-9A-Z]\b')
cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', cite_keys=set(pk.bib_keys(pk.read('bib/namcg.bib'))),
                     extra_forbidden=[HARDNUM])
pk.check_payload(payload, cfg)
ctrl = pk._inject(payload, b' Chapter~5 ')
fired = 'hard-number' in pk.guards(ctrl, cfg)
print('CTRL-%s hard-number' % ('FIRED' if fired else 'DEAD')); assert fired

TOK = re.compile(rb'\\[A-Za-z]+')
TAIL = re.compile(rb'^(?:ho|heta|au|abla|ewline|eq|ar|eta|ig|rac|ight|ef|ext|imes|angle|ightarrow)(?![a-z])')
def esc_guards(p, s):
    bad = []
    if TOK.findall(p) != TOK.findall(s): bad.append('ESC-TOKENS')
    for l in p.split(b'\r\n'):
        if l.count(rb'\(') != l.count(rb'\)'): bad.append('ESC-INLINE'); break
    for l in p.split(b'\r\n'):
        if TAIL.match(l): bad.append('ESC-TAIL'); break
    return bad
b0 = esc_guards(payload, src)
print('escape guards: %s' % ('CLEAN' if not b0 else ' '.join(b0))); assert not b0
# positive controls: an eaten \r in \rho (CR LF + 'ho') injected into the payload, source unchanged
k = payload.index(rb'\(\delta\rho=0\)')
corrupt = payload[:k] + b'\(\delta\r\nho=0\)' + payload[k + len(rb'\(\delta\rho=0\)'):]
cb = esc_guards(corrupt, src)
for g in ('ESC-TOKENS', 'ESC-INLINE', 'ESC-TAIL'):
    print('CTRL-%s %s' % ('FIRED' if g in cb else 'DEAD', g)); assert g in cb
# real control: the r1 insert (corrupted at source), checked against the restored r2 source tokens
r1 = open(FOLDER + '/insert-r1.tex', 'rb').read()
r1b = esc_guards(r1, pk.to_crlf_payload(open(FOLDER + '/payload_src_r1.tex', 'rb').read()))
print('R1-INSERT flagged by: %s' % ' '.join(r1b)); assert 'ESC-INLINE' in r1b and 'ESC-TAIL' in r1b
post = pk.splice_before(pre, ANCHOR, payload)
open(FOLDER + '/insert-r2.tex', 'wb').write(payload)
open(FOLDER + '/appH-spliced-r2.tex', 'wb').write(post)
print('INS  sha1=%s bytes=%d' % (pk.sha1(payload), len(payload)))
print('POST appH sha1=%s bytes=%d (PRE+INS=%d) anchor PRE L%d -> POST L%d' % (
    pk.sha1(post), len(post), len(pre) + len(payload), pk.line_of(pre, pre.index(ANCHOR)), pk.line_of(post, post.index(ANCHOR))))
i = pre.index(ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
print('SLICE-CHECK OK')
