#!/usr/bin/env python3
"""Item 256 generator, round 2: one insertion into chapters/appH-microscopic-proofs.tex (F1-F5 of review-r1)
and one appended entry (Rivelles2003) in bib/namcg.bib.

  E1 (insertion) payload_src_r2.tex (LF source -> CRLF) spliced immediately before the unique anchor line
                 \\paragraph{The interface-deformed cone operator (model classification; not closure).}
                 i.e. directly after the item-255 paragraph (the response of the cover w at finite twist ...).

  E2 (bib)       bib_payload_r2.bib appended at the end of bib/namcg.bib after the last entry
                 (MorinelliNeeb2023Euler), separated by one blank line (payload_kit.append_bib).

POST is recomputed independently by slicing for both files. Writes appH-spliced-r2.tex, payload_r2_crlf.tex and
bib-spliced-r2.bib into the proposal folder only. Run from the repository root:

    python proposals/256-b-bounded-region-wedge/gen_payload_256_r2.py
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
BIB_PRE_SHA1 = '998b517f4569af2a6923c067ed5ec48f603ab4f3'
BIB_PRE_LEN = 42597
bib_pre = pk.read('bib/namcg.bib', sha1=BIB_PRE_SHA1, length=BIB_PRE_LEN)
print('BIB PRE sha1 %s  %d B' % (pk.sha1(bib_pre), len(bib_pre)))
entry = open(DIR + 'bib_payload_r2.bib', 'rb').read()
keys_pre = pk.bib_keys(bib_pre)
assert b'Rivelles2003' not in keys_pre and bib_pre.count(b'Rivelles') == 0
print('[E2] kit bib guards')
pk.check_bib_entry(entry, keys_pre)
LAST = b'@misc{MorinelliNeeb2023Euler,'
assert bib_pre.count(LAST) == 1 and bib_pre.rindex(b'@') == bib_pre.index(LAST), 'last entry must be MorinelliNeeb2023Euler'
bib_post = pk.append_bib(bib_pre, entry)
bib_post2 = bib_pre + b'\r\n' + entry
assert bib_post == bib_post2 and len(bib_post) == len(bib_pre) + 2 + len(entry)
assert bib_post[:len(bib_pre)] == bib_pre and bib_post.endswith(entry) and bib_post.count(b'@article{Rivelles2003,') == 1
assert pk.bib_keys(bib_post) == keys_pre | {b'Rivelles2003'}
assert b'\r\n' in bib_post and bib_post.count(b'\n') == bib_post.count(b'\r\n')
print('BIB POST recomputed independently by concatenation: equal; keys = PRE + {Rivelles2003}; CRLF clean')
print('BIB INS sha1 %s  %d B  %d CRLF' % (pk.sha1(entry), len(entry), entry.count(b'\r\n')))
print('BIB POST sha1 %s  %d B' % (pk.sha1(bib_post), len(bib_post)))
open(DIR + 'bib-spliced-r2.bib', 'wb').write(bib_post)
labels = pk.chapter_labels()
for lab in (b'ass:EE', b'ass:dictionary', b'ass:emergent-op', b'ass:lorentzian', b'eq:Smatrix'):
    assert lab in labels, lab
print('labels verified: ass:EE ass:dictionary ass:emergent-op ass:lorentzian eq:Smatrix')

src = open(DIR + 'payload_src_r2.tex', 'rb').read()
assert b'\r' not in src, 'payload source must be LF'
payload = pk.to_crlf_payload(src)
cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', labels=labels, cite_keys=pk.bib_keys(bib_post))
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
        b'\\eqref{eq:Smatrix}', b'\\mathbb R^4', b'\\theta_1=-1', b'~\\cite{Rivelles2003}', b'\\Delta',
        b'\\tfrac{4\\pi}{15}\\ell^4\\partial_1s^1(p)', b'Laplace--Beltrami']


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

def cites(p):
    return re.findall(rb'\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]*)\}', p)
assert b'\\label{' not in payload and cites(payload) == [b'Rivelles2003'], cites(payload)
assert cites(payload + b' \\cite{Steinacker2010}') != [b'Rivelles2003']
assert cites(payload.replace(b'\\cite{Rivelles2003}', b'')) != [b'Rivelles2003']
assert b'\\label{' in payload + b'\\label{x}'
print('CTRL single-cite FIRED on injected second \\cite{Steinacker2010} and on removed \\cite{Rivelles2003}')
def yang(p):
    return re.search(rb'Yang(?!--Mills)', p) is not None or b'Steinacker' in p
assert not yang(payload) and b'Yang--Mills' in payload
assert yang(payload + b' H.~S.~Yang') and yang(payload + b' Steinacker')
print('CTRL no-Yang/no-Steinacker FIRED on injected "H.~S.~Yang" and "Steinacker" (Yang--Mills exempt)')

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

# review-r1 wording guard: F1-F5 phrases present, replaced r1 phrases absent (whitespace-normalised)
F_NEW = {
 'F1': rb'and need not vanish for directions with \(\delta\rho=0\) that violate the linearised equation near \(p\).',
 'F2': rb'This extends the area formula of the paragraph on the Dirichlet-to-Neumann data, stated there for the wedge and '
       rb'rotation-invariant \(\varpi\), to bounded regions and arbitrary \(\varpi\), and it is not derived here.',
 'F3': rb'To first order about flat space the corresponding statement, a linearised Ricci tensor that vanishes on the '
       rb'Maxwell shell while the Riemann tensor does not, is in~\cite{Rivelles2003}; the identity above holds about an '
       rb'anisotropic constant block and keeps the term in \(\tau\) and the term in \(J\) off the shell.',
 'F4': rb'with \(R_\Pi\) the scalar curvature of the induced metric and \(\Delta\) the Laplace--Beltrami operator of the flat '
       rb'metric that \(\bar G\) induces on \(\Pi\), for both definitions.',
 'F5': rb'If the linearised equation carries a source, \(\mathfrak J_{(1)}=s\), as the one-loop equation of the paragraph on '
       rb'the response with the tip carried by a displacement of the background would in a Poisson limit not taken here, then '
       rb'on \(\delta\rho=0\) the area term at fixed volume is \(\tfrac{4\pi}{15}\ell^4\partial_1s^1(p)+O(\ell^6)\).',
}
F_OLD = {
 'F1': rb'and is not zero for directions with \(\delta\rho=0\) that violate the linearised equation.',
 'F2': rb'This is the extension to bounded regions of the area formula',
 'F4': rb'the scalar curvature of the induced metric, for both definitions.',
 'F5': rb'is proportional to the derivative of the source.',
 'F5b': rb'Where the tree-level equation carries a source',
}
def wording(p):
    q = normsp(p)
    return ([k for k, v in F_NEW.items() if normsp(v) not in q] +
            [k + '-old' for k, v in F_OLD.items() if normsp(v) in q])
assert wording(payload) == [], wording(payload)
for k, v in F_NEW.items():
    mut = normsp(payload).replace(normsp(v), normsp(v)[:-1] + b' X.')
    assert k in wording(mut), k
for k, v in F_OLD.items():
    assert k + '-old' in wording(payload + b' ' + v), k
print('CTRL review-wording FIRED on each altered F-phrase (%d) and each re-injected replaced phrase (%d)'
      % (len(F_NEW), len(F_OLD)))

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
open(DIR + 'payload_r2_crlf.tex', 'wb').write(payload)
open(DIR + 'appH-spliced-r2.tex', 'wb').write(post)
print('PAYLOAD sha1 %s  %d B  %d CRLF' % (pk.sha1(payload), len(payload), payload.count(b'\r\n')))
print('POST  sha1 %s  %d B' % (pk.sha1(post), len(post)))
print('INS   at PRE L%d (anchor moves to POST L%d)' % (pk.line_of(pre, i_anc), pk.line_of(post, i_anc + len(payload))))
r = pk.splice_report(pre, payload, post, ANCHOR)
if r is not None:
    print(r)
