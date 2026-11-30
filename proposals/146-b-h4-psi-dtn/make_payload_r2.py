"""Item 146 r2 payload generator.  Run from the repo root:
    python proposals/146-b-h4-psi-dtn/make_payload_r2.py [PRE_SHA1 PRE_BYTES]
Pins PRE, loads payload_src_r2.tex, runs the payload_kit guards (each with a firing positive control) plus two
proposal-specific guards with their own positive controls:
  ESC  backslash-token survival: every listed command token occurs with its backslash, at least the expected number of
       times, and never as a bare word (catches heredoc collapse such as \\rho -> 'ho' or a CR byte);
  TAIL line-start command-tail guard: no line starts with the tail of a listed command whose backslash and first
       letter were eaten (e.g. 'ho', 'heta', 'artial'), and no line starts with a lone lowercase fragment followed by '{'.
Then splices (insert before the anchor; one in-line correction of the 144 sentence), writes insert-r2.tex,
appH-spliced-r2.tex and prints PRE/INS/POST.  The compile certificate is a separate kit call (see the proposal)."""
import sys, re, os
sys.path.insert(0, 'scripts')
import payload_kit as pk

HERE = 'proposals/146-b-h4-psi-dtn'
PRE_SHA1 = sys.argv[1] if len(sys.argv) > 2 else 'eeb15cd337824e578acd750dab6067632c6d3883'
PRE_BYTES = int(sys.argv[2]) if len(sys.argv) > 2 else 957084
pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_BYTES)
ANCHOR = b'\\paragraph{Nearest published statements and the reduced-action charge mechanism'
OLD = (b'in this class the argument of the preceding paragraph therefore does not give its modular flow or its area '
       b'response along nonconstant directions with \\(\\delta\\rho=0\\).')
NEW = (b'in this class the argument of the preceding paragraph therefore does not give its modular flow along '
       b'nonconstant directions with \\(\\delta\\rho=0\\), and its first-order area response is treated in the next '
       b'paragraph.')

payload = pk.to_crlf_payload(open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read())
keys = pk.bib_keys(open('bib/namcg.bib', 'rb').read())
cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', cite_keys=keys)
pk.check_payload(payload, cfg)

TOKENS = {b'rho': 3, b'varpi': 3, b'varepsilon': 4, b'partial': 1, b'Sigma': 4, b'Theta': 2, b'delta': 8,
          b'operatorname': 2, b'mathcal': 1, b'mathrm': 3, b'alpha': 2, b'pi': 3, b'LUV': 2, b'Lambda': 1,
          b'emph': 2, b'paragraph': 1, b'frac': 1, b'sum': 1, b'circ': 1, b'mapsto': 1, b'theta': 2, b'ref': 3}
TAILS = [t[1:] for t in TOKENS if len(t) > 3]


def esc_guard(p):
    bad = []
    for t, nmin in TOKENS.items():
        n_bs = len(re.findall(rb'\\' + t + rb'(?![A-Za-z])', p))
        if n_bs < nmin:
            bad.append('esc-count:' + t.decode())
        if t not in (b'pi', b'sum', b'ref', b'delta', b'alpha', b'circ', b'emph', b'frac', b'theta', b'paragraph'):
            if re.search(rb'(?<![\\A-Za-z])' + t + rb'(?![A-Za-z])', p):
                bad.append('esc-bare:' + t.decode())
    if b'\r' in p.replace(b'\r\n', b''):
        bad.append('esc-cr')
    return bad


def tail_guard(p):
    bad = []
    for line in p.split(b'\r\n'):
        for tl in TAILS:
            if re.match(rb'(?:[ \t{(]*)' + tl + rb'(?![A-Za-z])', line):
                bad.append('tail:' + tl.decode())
        if re.match(rb'[a-z]{1,3}\{', line):
            bad.append('tail-frag')
    return bad


for name, g in (('ESC', esc_guard), ('TAIL', tail_guard)):
    b = g(payload)
    print('%s guard: %s' % (name, 'CLEAN' if not b else repr(b)))
    assert not b
ctrl = {
    'ESC count (\\rho -> ho)': (esc_guard, payload.replace(b'\\rho', b'ho')),
    'ESC bare (\\varpi -> varpi)': (esc_guard, payload.replace(b'\\varpi', b'varpi', 1)),
    'ESC cr (\\r byte)': (esc_guard, payload.replace(b'\\rho', b'\rho', 1)),
    'TAIL line start (artial)': (tail_guard, payload.replace(b'\r\n\\emph{First', b'\r\nartial \\emph{First', 1)),
    'TAIL fragment (ef{)': (tail_guard, payload + b'ef{x}\r\n'),
}
for name, (g, mut) in ctrl.items():
    fired = bool(g(mut))
    print('CTRL-%s %s' % ('FIRED' if fired else 'DEAD', name))
    assert fired

post1 = pk.splice_before(pre, ANCHOR, payload)
post = pk.replace_once(post1, OLD, NEW)
i = pre.index(ANCHOR)
assert post == pre[:pre.index(OLD)] + NEW + pre[pre.index(OLD) + len(OLD):i] + payload + pre[i:], 'slice recompute'
assert len(post) == len(pre) + len(payload) - len(OLD) + len(NEW)
pk.splice_report(post1, payload, post1, ANCHOR)
print('PRE   sha1 %s  %d B' % (pk.sha1(pre), len(pre)))
print('INS   sha1 %s  %d B' % (pk.sha1(payload), len(payload)))
print('OLD   sha1 %s  %d B ; NEW sha1 %s  %d B' % (pk.sha1(OLD), len(OLD), pk.sha1(NEW), len(NEW)))
print('POST  sha1 %s  %d B (= PRE + INS - OLD + NEW)' % (pk.sha1(post), len(post)))
open(os.path.join(HERE, 'insert-r2.tex'), 'wb').write(payload)
open(os.path.join(HERE, 'appH-spliced-r2.tex'), 'wb').write(post)
print('SLICE-CHECK OK')
