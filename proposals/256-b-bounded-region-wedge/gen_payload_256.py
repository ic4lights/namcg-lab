#!/usr/bin/env python3
"""Item 256 generator, round 1: one insertion into chapters/appH-microscopic-proofs.tex.

  E1 (insertion) payload_src_r1.tex (LF source -> CRLF) spliced immediately before the unique anchor line
                 \\paragraph{The interface-deformed cone operator (model classification; not closure).}
                 i.e. directly after the item-255 paragraph (the response of the cover w at finite twist ...).

POST is recomputed independently by slicing. Writes appH-spliced-r1.tex and payload_r1_crlf.tex into the proposal
folder only. Run from the repository root:

    python proposals/256-b-bounded-region-wedge/gen_payload_256.py
"""
import re
import sys
import hashlib

sys.path.insert(0, 'scripts')
import payload_kit as pk

DIR = 'proposals/256-b-bounded-region-wedge/'
PRE_SHA1 = '880697581c5247a78c67c0dae838c3fc061cb2df'
PRE_LEN = 1432597
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
PREV = b'\\paragraph{The response of the cover \\(w\\) at finite twist under the pull-back of radial profiles'

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
print('PRE   sha1 %s  %d B' % (pk.sha1(pre), len(pre)))
assert pre.count(ANCHOR) == 1 and pre.count(PREV) == 1
i_prev, i_anc = pre.index(PREV), pre.index(ANCHOR)
assert i_prev < i_anc and pre[i_prev:i_anc].count(b'\\paragraph{') == 1, 'anchor must directly follow the item-255 paragraph'
print('anchor unique at PRE L%d; directly preceded by the item-255 paragraph (PRE L%d)' %
      (pk.line_of(pre, i_anc), pk.line_of(pre, i_prev)))
labels = pk.chapter_labels()
for lab in (b'ass:EE', b'ass:dictionary', b'ass:emergent-op', b'ass:lorentzian', b'eq:Smatrix'):
    assert lab in labels, lab
print('labels verified: ass:EE ass:dictionary ass:emergent-op ass:lorentzian eq:Smatrix')

src = open(DIR + 'payload_src_r1.tex', 'rb').read()
assert b'\r' not in src, 'payload source must be LF'
payload = pk.to_crlf_payload(src)
cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', labels=labels)
print('[E1] kit guards')
pk.check_payload(payload, cfg)

# ---------------------------------------------------------------- extra guards, each with a positive control
NEED = [b'\\bar\\Theta', b'\\bar\\omega', b'\\varepsilon', b'\\mathrm d\\varpi', b'\\Theta\\Theta^{\\mathrm T}',
        b'\\delta G=-(F\\bar\\omega+\\bar\\omega F)', b'\\tau=\\bar\\Theta^{\\alpha\\beta}F_{\\alpha\\beta}=-2\\delta\\rho/\\bar\\rho',
        b'\\mathfrak J^\\nu=\\rho^{-1}\\partial_\\mu(\\rho G^{\\mu\\nu})=0',
        b'\\mathfrak J^\\nu_{(1)}=\\bar\\Theta^{\\mu\\alpha}\\partial_\\alpha\\delta\\Theta^{\\mu\\nu}',
        b'J_\\nu=\\bar\\omega_{\\alpha\\nu}\\mathfrak J^\\alpha_{(1)}', b'\\tfrac12\\,\\partial_\\mu\\partial_\\nu\\tau',
        b'\\bar\\omega_{\\mu\\alpha}\\partial_\\alpha J_\\nu+\\bar\\omega_{\\nu\\alpha}\\partial_\\alpha J_\\mu',
        b'R^{(1)}=\\Box_{\\bar G}\\,\\tau', b'\\epsilon_{\\mu\\nu\\lambda\\sigma}v^\\sigma', b'16\\theta_1^2\\theta_2^2\\neq0',
        b'n=\\theta_1\\partial_2', b'\\frac{2\\pi}{15}\\,\\ell^4R^{(1)}_\\Pi(p)', b'\\frac{\\pi}{105}\\,\\ell^6\\,\\Delta R^{(1)}_\\Pi(p)',
        b'\\Box_{\\bar G}\\tau-\\theta_1^2\\,\\partial_2^2\\tau-2\\,\\partial_1\\mathfrak J^1_{(1)}',
        b'\\frac{4\\pi}{15}\\,\\ell^4\\,\\partial_1\\mathfrak J^1_{(1)}(p)', b'\\theta_1\\theta_2\\,\\delta\\rho',
        b'\\int_{\\partial D}\\iota^*\\delta\\omega=0', b'\\LUV^2', b'\\delta S_D\\big|_{\\LUV^2}', b"R\\'enyi",
        b'\\ref{ass:EE}', b'\\ref{ass:dictionary}', b'\\ref{ass:emergent-op}', b'\\ref{ass:lorentzian}',
        b'\\eqref{eq:Smatrix}', b'\\mathbb R^4', b'\\theta_1=-1']


def survival(p):
    return [t for t in NEED if t not in p]


assert survival(payload) == [], survival(payload)
assert pk.escape_survival(src, payload) == {}, pk.escape_survival(src, payload)
bad = payload.replace(b'\\rho', b'\rho')
assert survival(bad) != [] and pk.escape_survival(src, bad) != {}, 'backslash control dead'
print('CTRL backslash-survival FIRED (\\rho -> CR+ho corruption detected)')
bad2 = payload.replace(b'\\theta', b'\theta')
assert survival(bad2) != [], 'tab control dead'
print('CTRL backslash-survival FIRED (\\theta -> TAB+heta corruption detected)')
bad3 = payload.replace(b'\\varpi', b'\x0barpi')
assert survival(bad3) != [], 'vtab control dead'
print('CTRL backslash-survival FIRED (\\varpi -> VT+arpi corruption detected)')
bad4 = payload.replace(b'\\bar\\omega', b'\x08ar\\omega')
assert survival(bad4) != [], 'backspace control dead'
print('CTRL backslash-survival FIRED (\\bar -> BS+ar corruption detected)')

LABELWORDS = [b'CRITICAL PATH', b'Status:', b'Priority:', b'Completion:', b'DERIVED']
def labelhits(p):
    return [w for w in LABELWORDS if w in p]
assert labelhits(payload) == [], labelhits(payload)
assert labelhits(payload + b'Status: OPEN') != [], 'label-word control dead'
print('CTRL label-words FIRED on injected "Status: OPEN"')
assert payload.count(b'PROGRAMME') == 1 and (payload + b'PROGRAMME').count(b'PROGRAMME') == 2
print('CTRL single-PROGRAMME FIRED on injected duplicate')

assert b'\\label{' not in payload and b'\\cite' not in payload
assert b'\\cite' in payload + b'\\cite{x}'
print('CTRL no-label/no-cite FIRED on injected \\cite{x}')

opens, closes = payload.count(b'\\['), payload.count(b'\\]')
assert opens == closes == 4, (opens, closes)
assert (payload + b'\\[').count(b'\\[') != (payload + b'\\[').count(b'\\]')
print('CTRL display-balance FIRED on injected unclosed \\[ (4 displays)')

def inline_split(s):
    return [k for k, l in enumerate(s.split(b'\n'), 1) if l.count(b'\\(') != l.count(b'\\)')]
assert inline_split(src) == []
assert inline_split(src.replace(b'\\(\\delta\\rho=0\\)', b'\\(\\delta\n\\rho=0\\)', 1)) != []
print('CTRL inline-split FIRED on injected line break inside \\(...\\)')

longest = max(len(l) for l in src.split(b'\n')[1:])
assert longest <= 120, longest
assert max(len(l) for l in (src + b'x' * 130).split(b'\n')) > 120
print('CTRL source-line-length FIRED on injected 130-byte line; longest body line = %d' % longest)

# scope: no closure, no label language, no claim that stationarity of delta S_D (all terms) is derived
FORBID = [rb'stationarity (?:of \\\(\\delta S_D\\\) )?(?:is|has been) derived', rb'(?<!not )derives? Assumption',
          rb'selects the fixed-volume', rb'is a theorem', rb'proves that', rb'Problem~B is (?:solved|closed)',
          rb'Jacobson', rb'emergent metric is', rb'equilibrium hypothesis']
def forb(p):
    q = b' '.join(p.split())
    return [f for f in FORBID if re.search(f, q)]
assert forb(payload) == [], forb(payload)
for inj in (b' stationarity is derived', b' this derives Assumption~X', b' selects the fixed-volume class',
            b' Problem~B is closed', b' as in Jacobson', b' the emergent metric is G'):
    assert forb(payload + inj) != [], inj
    print('CTRL scope-forbidden FIRED on injected %r' % inj.decode())

REQUIRED = [b'Take as premise that the \\(\\LUV^2\\) term of \\(S_D\\)',
            b'and it is not derived here',
            b'They do not derive the area premise for bounded regions or its coefficient, which depends on Problem~F.',
            b'which is not computed here',
            b'they do not derive Assumption~\\ref{ass:EE}',
            b'uses Assumption~\\ref{ass:dictionary}',
            b'compute edge or corner contributions of a cut of the matrix algebra',
            b'for \\(\\mathfrak J_{(1)}\\) vanishing at infinity']
def normsp(p): return b' '.join(p.replace(b'\r\n', b'\n').split())
def req(p):
    q = normsp(p)
    return [x for x in REQUIRED if normsp(x) not in q]
assert req(payload) == [], req(payload)
ctrl = normsp(payload).replace(b'it is not derived here', b'it is derived here')
assert ctrl != normsp(payload) and req(ctrl) != []
print('CTRL required-scope FIRED on altered "it is not derived here"; %d required phrases present' % len(REQUIRED))

# ---------------------------------------------------------------- splice and independent POST
post = pk.splice_before(pre, ANCHOR, payload)
post2 = pre[:i_anc] + payload + pre[i_anc:]
assert post == post2 and len(post) == len(pre) + len(payload)
assert post.count(payload) == 1 and post.count(ANCHOR) == 1
assert post[:i_anc] == pre[:i_anc] and post[i_anc + len(payload):] == pre[i_anc:]
j = post.index(payload)
assert post[j - 4:j] == b'\r\n\r\n', 'payload must follow a blank line'
assert post[j + len(payload) - 4:j + len(payload)] == b'\r\n\r\n' and post[j + len(payload):].startswith(ANCHOR)
print('POST recomputed independently by slicing: equal; blank-line joins on both sides verified')
open(DIR + 'payload_r1_crlf.tex', 'wb').write(payload)
open(DIR + 'appH-spliced-r1.tex', 'wb').write(post)
print('PAYLOAD sha1 %s  %d B  %d CRLF' % (pk.sha1(payload), len(payload), payload.count(b'\r\n')))
print('POST  sha1 %s  %d B' % (pk.sha1(post), len(post)))
print('INS   at PRE L%d (anchor moves to POST L%d)' % (pk.line_of(pre, i_anc), pk.line_of(post, i_anc + len(payload))))
r = pk.splice_report(pre, payload, post, ANCHOR)
if r is not None:
    print(r)
