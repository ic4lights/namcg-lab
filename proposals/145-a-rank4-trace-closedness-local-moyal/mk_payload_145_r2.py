"""Build, guard and splice the item-145 r2 payload (run from the repo root).
python proposals/145-a-rank4-trace-closedness-local-moyal/mk_payload_145_r2.py
One edit to chapters/appH-microscopic-proofs.tex, written only into the proposal folder:
insert payload-r2.tex immediately before the Missing step of sec:status-A.
Writes: payload-r2.tex (CRLF) and appH-spliced-r2.tex in the proposal folder."""
import sys, re
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/145-a-rank4-trace-closedness-local-moyal/'
PRE_SHA1, PRE_LEN = '134a5aaa63af4e843b95a80b8e2de536cc22e866', 964231  # live after item 146 (ordinal 71)
pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
src = open(D + 'payload_src_r2.tex', 'rb').read()
payload = pk.to_crlf_payload(src)
labels = pk.chapter_labels()
keys = pk.bib_keys(open('bib/namcg.bib', 'rb').read())
closer = b'These three paragraphs therefore do not derive the dictionary assumption and do not close Problem~A.\r\n\r\n'
cfg = pk.GuardConfig(closer=closer, closer_token=b'do not close Problem~A.', labels=labels, cite_keys=keys)
pk.check_payload(payload, cfg)

BS = bytes([92])

# ---- extra guard 1 (own positive control): no status/priority/completion surface in the payload
RX_STATUS = rb'(?i)\b(Status:|Priority:|Completion:|CRITICAL PATH|PROGRAMME CONDITIONAL)'
def g_status(p): return re.search(RX_STATUS, p) is not None
assert not g_status(payload), 'status-surface'
assert g_status(payload + b' Status: OPEN'), 'status-surface control silent'
print('CTRL-FIRED status-surface')

# ---- extra guard 2: backslash-token survival
# (a) every control word in the payload is on a whitelist of commands this payload uses;
#     a mangled token (e.g. \rho -> CR + 'ho', or a doubled backslash) produces an unknown word or orphan.
WHITE = set(b'''paragraph operatorname Pf Omega rho ell zeta neq circ ref mathrm frac pi int bar dagger
Theta partial alpha bigl bigr mathbb varepsilon kappa exp tfrac quad qquad mathsf T sum gg le sum
Big big Vert hat Phi star mu tr ad mathcal ll theta'''.split())
def tokens(p): return re.findall(BS + BS + rb'([A-Za-z]+)', p)
def g_unknown(p): return sorted(set(t for t in tokens(p) if t not in WHITE))
unk = g_unknown(payload)
assert not unk, 'unknown control words: %r' % unk
assert g_unknown(payload.replace(BS + b'rho', BS + b'ho', 1)) == [b'ho'], 'unknown-token control silent'
print('CTRL-FIRED backslash-token unknown-word (\\rho -> \\ho)')
# (b) no doubled backslash before a letter (heredoc / escaping duplication)
def g_double(p): return re.search(BS + BS + BS + BS + rb'[A-Za-z]', p) is not None
assert not g_double(payload), 'doubled backslash'
assert g_double(payload.replace(BS + b'Theta', BS + BS + b'Theta', 1)), 'double-backslash control silent'
print('CTRL-FIRED backslash-token doubled (\\\\Theta)')
# (c) orphans: a command name that lost its backslash
ORPH = [b'rho', b'Theta', b'zeta', b'operatorname', b'mathrm', b'varepsilon', b'kappa', b'Omega', b'ell',
        b'mathbb', b'dagger', b'tfrac', b'frac', b'circ', b'alpha', b'bigl', b'bigr', b'partial', b'qquad', b'mathsf', b'mathcal', b'theta']
RX_ORPH = rb'(?<![A-Za-z' + BS + BS + rb'])(' + b'|'.join(ORPH) + rb')(?![A-Za-z])'
def g_orphan(p): return [m.group(1) for m in re.finditer(RX_ORPH, p)]
orph = g_orphan(payload)
assert not orph, 'orphan command names: %r' % orph
assert g_orphan(payload.replace(BS + b'kappa', b'kappa', 1)) == [b'kappa'], 'orphan control silent'
print('CTRL-FIRED backslash-token orphan (\\kappa -> kappa)')
# (d) survival counts pinned from the source as written (Write tool); recomputed here from the source bytes
PIN = {b'rho': 13, b'Theta': 19, b'partial': 8, b'ell': 15, b'zeta': 7, b'Omega': 15, b'kappa': 14, b'varepsilon': 4}  # = grep -o counts on payload_src_r1.tex
cnt = {k: len(re.findall(BS + BS + k + rb'(?![A-Za-z])', payload)) for k in PIN}
print('token counts:', {k.decode(): v for k, v in cnt.items()})
assert cnt == PIN, 'token survival counts changed: %r' % cnt
mut = payload.replace(BS + b'rho', b'\r\nho', 1)
assert {k: len(re.findall(BS + BS + k + rb'(?![A-Za-z])', mut)) for k in PIN} != PIN, 'count control silent'
print('CTRL-FIRED backslash-token survival count')

# ---- extra guard 3: line-start command tails (a command whose backslash+head was eaten at a line start)
CMDS = [t for t in WHITE if len(t) >= 3]
TAILS = sorted(set(c[k:] for c in CMDS for k in range(1, len(c) - 1) if len(c[k:]) >= 2), key=len, reverse=True)
def g_tail(p):
    hits = []
    for ln in p.split(b'\r\n'):
        for tl in TAILS:
            if ln.startswith(tl) and (len(ln) == len(tl) or not ln[len(tl):len(tl) + 1].isalpha()):
                hits.append((tl, ln[:30])); break
    return hits
th = g_tail(payload)
assert not th, 'line-start command tail: %r' % th
mut = payload.replace(BS + b'rho=1', b'\r\nho=1', 1)
assert mut != payload and g_tail(mut), 'line-start tail control silent (ho)'
mut2 = payload.replace(b'\r\nA=(' + BS + b'varepsilon', b'\r\narepsilon', 1)
assert mut2 != payload and g_tail(mut2), 'line-start tail control silent (arepsilon)'
print('CTRL-FIRED line-start command-tail (ho=1, arepsilon)')

# ---- splice before the Missing step
ANCHOR = BS + rb'paragraph{Missing step.}' + b'\r\n' + b'An error-controlled identification of the algebraic inclusion generated'
assert pre.count(ANCHOR) == 1, 'anchor not unique'
post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)
i = post.index(payload)
prev_par = post.rfind(BS + b'paragraph{', 0, i)
assert post[prev_par:prev_par + 60].startswith(BS + rb'paragraph{Weyl pairs of the rank-\(4\) stationary point.}'), 'wrong predecessor'
assert post[i - 4:i] == b'\r\n\r\n' and post[i + len(payload):].startswith(ANCHOR), 'join'
assert post == pre[:i] + payload + pre[i:], 'POST slice recomputation'
assert len(post) == len(pre) + len(payload)
print('join OK: predecessor = item-143 Weyl-pairs block; successor = Missing step')
print('PRE   sha1 %s  %d B' % (pk.sha1(pre), len(pre)))
print('INS   sha1 %s  %d B at PRE line %d' % (pk.sha1(payload), len(payload), pk.line_of(pre, i)))
print('POST  sha1 %s  %d B' % (pk.sha1(post), len(post)))
open(D + 'payload-r2.tex', 'wb').write(payload)
open(D + 'appH-spliced-r2.tex', 'wb').write(post)
print('wrote payload-r2.tex, appH-spliced-r2.tex')
