#!/usr/bin/env python3
"""Item 255 generator, round 1: one insertion into chapters/appH-microscopic-proofs.tex.

  E1 (insertion) payload_src_r1.tex (LF source -> CRLF) spliced immediately before the unique anchor line
                 \\paragraph{The interface-deformed cone operator (model classification; not closure).}
                 i.e. directly after the item-254 paragraph (the cover of Tr rho_D^n as a displacement).

POST is recomputed independently by slicing. Writes appH-spliced-r1.tex and payload_r1_crlf.tex into the proposal
folder only. Run from the repository root:

    python proposals/255-b-w-relative-twist-response/gen_payload_255.py
"""
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

DIR = 'proposals/255-b-w-relative-twist-response/'
PRE_SHA1 = '4346586cce850c3db2e9ca5bae728066a064f5ce'
PRE_LEN = 1423305
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
PREV = b'\\paragraph{The cover of \\(\\operatorname{Tr}\\rho_D^n\\) of the constant-\\(\\Theta\\) state as a displacement'

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
print('PRE   sha1 %s  %d B' % (pk.sha1(pre), len(pre)))
assert pre.count(ANCHOR) == 1 and pre.count(PREV) == 1
i_prev, i_anc = pre.index(PREV), pre.index(ANCHOR)
assert i_prev < i_anc and pre[i_prev:i_anc].count(b'\\paragraph{') == 1, 'anchor must directly follow the item-254 paragraph'
print('anchor unique at PRE L%d; directly preceded by the item-254 paragraph (PRE L%d)' %
      (pk.line_of(pre, i_anc), pk.line_of(pre, i_prev)))
labels = pk.chapter_labels()

src = open(DIR + 'payload_src_r1.tex', 'rb').read()
assert b'\r' not in src, 'payload source must be LF'
payload = pk.to_crlf_payload(src)
cfg = pk.GuardConfig(closer=b'Problem~B remains open\r\nand PROGRAMME CONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', labels=labels)
print('[E1] kit guards')
pk.check_payload(payload, cfg)

# ---------------------------------------------------------------- extra guards, each with a positive control
NEED = [b'\\operatorname{Tr}', b'\\rho_D^n', b'\\Theta', b'\\Phi(J)', b'\\Phi(N)', b'\\mu_{np+r}^2', b'\\varepsilon',
        b'\\rho_V', b'\\lambda', b'\\alpha', b'\\Gamma(1+\\alpha)', b'\\Gamma(1+a)', b'\\sqrt{(m+1)(m+1+\\alpha)}',
        b'\\tfrac a2\\cdot\\tfrac1a', b'\\Box', b'\\lvert L\\rvert', b'\\lvert\\ell\\rvert', b'\\partial_t',
        b'\\tfrac1{12}(\\tfrac1n-n)', b'\\tfrac16', b'\\LUV^2', b'\\delta S_D\\big|_{\\LUV^2}', b'\\Delta_n',
        b'\\bar\\Theta', b'\\bar\\omega', b'\\mathrm d\\varpi', b'\\Theta\\Theta^{\\mathrm T}', b'\\iota^*\\delta\\omega',
        b'\\iota^*\\varpi', b'\\oint', b'\\frac2{\\theta_2}', b'\\frac{\\theta_2}{2\\theta_1}', b'\\theta_1\\delta\\omega_{12}',
        b'\\mathbb R^4', b'\\delta\\rho', b'\\partial D', b'\\subset\\Sigma', b'\\ref{ass:EE}', b"R\\'enyi",
        b'\\pm\\mathrm ia^2', b'\\dagger', b'\\to\\infty', b'\\times10^5', b'\\neq0', b'\\neq x+1']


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

LABELWORDS = [b'CRITICAL PATH', b'Status:', b'Priority:', b'Completion:', b'DERIVED']
def labelhits(p):
    return [w for w in LABELWORDS if w in p]
assert labelhits(payload) == [], labelhits(payload)
assert labelhits(payload + b'Status: OPEN') != [], 'label-word control dead'
print('CTRL label-words FIRED on injected "Status: OPEN"')
assert payload.count(b'PROGRAMME') == 1 and (payload + b'PROGRAMME').count(b'PROGRAMME') == 2
print('CTRL single-PROGRAMME FIRED on injected duplicate')

assert b'\\label{' not in payload and b'\\cite' not in payload
assert b'\\label{' in payload + b'\\label{x}'
print('CTRL no-label/no-cite FIRED on injected \\label{x}')

opens, closes = payload.count(b'\\['), payload.count(b'\\]')
assert opens == closes == 3, (opens, closes)
assert (payload + b'\\[').count(b'\\[') != (payload + b'\\[').count(b'\\]')
print('CTRL display-balance FIRED on injected unclosed \\[ (3 displays)')

def inline_split(s):
    return [k for k, l in enumerate(s.split(b'\n'), 1) if l.count(b'\\(') != l.count(b'\\)')]
assert inline_split(src) == []
assert inline_split(src.replace(b'\\(a^1\\pm\\mathrm ia^2\\)', b'\\(a^1\\pm\\mathrm\nia^2\\)')) != []
print('CTRL inline-split FIRED on injected line break inside \\(...\\)')

longest = max(len(l) for l in src.split(b'\n')[1:])
assert longest <= 120, longest
assert max(len(l) for l in (src + b'x' * 130).split(b'\n')) > 120
print('CTRL source-line-length FIRED on injected 130-byte line; longest body line = %d' % longest)

# scope: no closure, no metric or equilibrium input, no claim that the fixed-volume class is selected,
# no claim that w_Phi realises Tr rho^n of the deformed state
FORBID = [rb'stationarity (?:is|has been) derived', rb'emergent metric', rb'Jacobson', rb'Einstein',
          rb'(?<!not )derives? Assumption', rb'selects the fixed-volume', rb'(?<!whether )it realises \\\(\\operatorname\{Tr\}',
          rb'is a theorem', rb'proves that']
def forb(p):
    q = b' '.join(p.split())
    return [f for f in FORBID if re.search(f, q)]
assert forb(payload) == [], forb(payload)
for inj in (b' stationarity is derived', b' this derives Assumption~X', b' selects the fixed-volume class',
            b' so it realises \\(\\operatorname{Tr}\\rho_D^n\\) of the deformed state'):
    assert forb(payload + inj) != [], inj
    print('CTRL scope-forbidden FIRED on injected %r' % inj.decode())

# required scope phrases
REQUIRED = [b'whether it realises \\(\\operatorname{Tr}\\rho_D^n\\) of the deformed state is not shown here',
            b'Within these checks, no block of the cover',
            b'The vanishing uses neither \\(\\delta\\rho=0\\) nor the field equations',
            b'distinguishes no fixed-volume class',
            b'which does not vanish in general',
            b'They do not show that the cover with \\(\\Phi\\neq x+1\\) realises',
            b'and they do not derive Assumption~\\ref{ass:EE}']
def normsp(p): return b' '.join(p.replace(b'\r\n', b'\n').split())
def req(p):
    q = normsp(p)
    return [x for x in REQUIRED if normsp(x) not in q]
assert req(payload) == [], req(payload)
assert req(payload.replace(b'distinguishes no', b'distinguishes the')) != []
print('CTRL required-scope FIRED on altered "distinguishes no fixed-volume class"; %d required phrases present' % len(REQUIRED))

# numeric tokens quoted in the payload (pinned; checked against the verify outputs by check_quoted_255.py)
def numtokens(p):
    sci = re.findall(rb'\d+\\times10\^\d+', p)
    rest = re.sub(rb'\d+\\times10\^\d+|\\tfrac\d\d|\\tfrac\d\{\d+\}', b'', p)
    return sorted(set(sci + re.findall(rb'(?<![\d^{_])\d{2,}(?![\d}])', rest)))
nums = numtokens(payload)
print('quoted numeric tokens in payload:', b' '.join(nums).decode())
assert nums == sorted([b'2\\times10^5', b'3\\times10^3', b'3\\times10^4', b'1500', b'320', b'40', b'20']), nums
assert not re.search(rb'\d\.\d', payload), 'no decimals expected in the payload'
assert re.search(rb'\d\.\d', payload + b' 0.5') is not None
print('CTRL decimal guard FIRED on injected 0.5')
assert numtokens(payload + b' at \\(t\\le640\\)') != nums
print('CTRL numeric-token pin FIRED on injected t<=640')

post = pk.splice_before(pre, ANCHOR, payload)
i = pre.index(ANCHOR)
post2 = pre[:i] + payload + pre[i:]
assert post == post2 and len(post) == len(pre) + len(payload)
open(DIR + 'payload_r1_crlf.tex', 'wb').write(payload)
open(DIR + 'appH-spliced-r1.tex', 'wb').write(post)
pk.splice_report(pre, payload, post, ANCHOR)
print('payload starts at POST L%d; anchor moves to POST L%d' % (pk.line_of(post, i), pk.line_of(post, post.index(ANCHOR))))
print('GENERATOR DONE')
