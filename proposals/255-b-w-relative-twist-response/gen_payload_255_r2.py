#!/usr/bin/env python3
"""Item 255 generator, round 2 (review-r1 wording findings F1-F5 applied): one insertion into chapters/appH-microscopic-proofs.tex.

  E1 (insertion) payload_src_r2.tex (LF source -> CRLF) spliced immediately before the unique anchor line
                 \\paragraph{The interface-deformed cone operator (model classification; not closure).}
                 i.e. directly after the item-254 paragraph (the cover of Tr rho_D^n as a displacement).

POST is recomputed independently by slicing. Writes appH-spliced-r2.tex and payload_r2_crlf.tex into the proposal
folder only. Run from the repository root:

    python proposals/255-b-w-relative-twist-response/gen_payload_255_r2.py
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

src = open(DIR + 'payload_src_r2.tex', 'rb').read()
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
        b'\\pm\\mathrm ia^2', b'\\dagger', b'\\to\\infty', b'\\times10^5', b'\\tfrac1a=\\tfrac12', b'\\neq x+1']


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
            b'If this holds at every integer \\(n\\), the twist factor is unchanged',
            b'The vanishing of \\(\\delta A_G(\\Sigma)\\) uses neither \\(\\delta\\rho=0\\) nor the field equations',
            b'selects no fixed-volume class',
            b'which does not vanish in general',
            b'They do not show that the cover with \\(\\Phi\\neq x+1\\) realises',
            b'and they do not derive Assumption~\\ref{ass:EE}']
def normsp(p): return b' '.join(p.replace(b'\r\n', b'\n').split())
def req(p):
    q = normsp(p)
    return [x for x in REQUIRED if normsp(x) not in q]
assert req(payload) == [], req(payload)
assert req(payload.replace(b'selects no', b'selects the')) != []
print('CTRL required-scope FIRED on altered "selects no fixed-volume class"; %d required phrases present' % len(REQUIRED))

# review-r1 wording guard: every F1-F5 phrase present, every replaced r1 phrase absent (whitespace-normalised)
F_NEW = {
 'F1a': rb'acquires a constant in its first-order response for \(n=2,3,4\) within the checks above',
 'F1b': rb'none does at any \(n\) when \(h=0\), or, when \(h\) has finite support, for the blocks \((0,s)\) with \(\ell=0\)',
 'F1c': rb'If this holds at every integer \(n\), the twist factor is unchanged with the continuation used for the commutative cone.',
 'F1d': rb'Under that premise \(\delta S_D\big|_{\LUV^2}=0\) along them',
 'F2a': rb'The vanishing of \(\delta A_G(\Sigma)\) uses neither \(\delta\rho=0\) nor the field equations',
 'F2b': rb'on the directions to which the area formula applies',
 'F2c': rb'is therefore stationary whenever the flux vanishes, by conservation of the symplectic flux, and its stationarity selects no fixed-volume class.',
 'F3': rb'Since \(1-\tfrac a2\cdot\tfrac1a=\tfrac12\), as in the paragraph on the R\'enyi trace',
 'F4': rb'\(\rho_V(\lambda)=O(\lambda^2)\) for \(V\) of finite support wherever',
 'F5a': rb'for \(n=2,3,4\) with \(g=(x+1)e^{-x/8}\), and for \(n=3\) with \(g\) of finite support, a bump at \(x=20\) and \(g=(x+1)^{-3/2}\)',
 'F5b': rb'Summed over \(\lvert\ell\rvert\le40\) at \(t\le320\), the response to \(g=(x+1)e^{-x/8}\) does not change',
 'F5c': rb'For \(g\) of finite support the block with \(r=s=0\)',
 'F5d': rb'and for \(g=(x+1)e^{-x/8}\) it vanishes within these checks.',
 'F5e': rb'and for \(g=(x+1)e^{-x/8}\) the diagonal blocks decay as \(t^{-2}\)',
 'F5f': rb'and for \(n=2,3\) its responses decay',
}
F_OLD = {
 'F1-old': rb'no block of the cover then acquires a constant in its first-order response at any integer \(n\)',
 'F1-hence': rb'Hence \(\delta S_D\big|_{\LUV^2}=0\)',
 'F2-old': rb'The vanishing uses neither',
 'F2-old2': rb'distinguishes no fixed-volume class',
 'F3-old': rb'\tfrac1a\neq0',
 'F4-old': rb'\(\rho_V(\lambda)=O(\lambda^2)\) wherever',
 'F5-old1': rb'for \(n=2,3,4\), every block with \(r<s\)',
 'F5-old2': rb'The profiles were \(g\) of finite support',
 'F5-old3': rb'the response does not change when',
 'F5-old4': rb'requires. For \(g=x+1\)',
}
def wording(p):
    q = normsp(p)
    return ([k for k, v in F_NEW.items() if normsp(v) not in q] +
            [k for k, v in F_OLD.items() if normsp(v) in q])
assert wording(payload) == [], wording(payload)
for k, v in F_NEW.items():
    assert k in wording(normsp(payload).replace(normsp(v), b'XX')), k
print('CTRL review-wording FIRED on deletion of each of the %d F1-F5 phrases' % len(F_NEW))
for k, v in F_OLD.items():
    assert k in wording(payload + b' ' + v), k
print('CTRL review-wording FIRED on re-injection of each of the %d replaced r1 phrases' % len(F_OLD))
assert pk.sha1(src) != '4d2a03ea8f1188461ef699380e57aabe76694d17'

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
open(DIR + 'payload_r2_crlf.tex', 'wb').write(payload)
open(DIR + 'appH-spliced-r2.tex', 'wb').write(post)
pk.splice_report(pre, payload, post, ANCHOR)
print('payload starts at POST L%d; anchor moves to POST L%d' % (pk.line_of(post, i), pk.line_of(post, post.index(ANCHOR))))
print('GENERATOR DONE')
