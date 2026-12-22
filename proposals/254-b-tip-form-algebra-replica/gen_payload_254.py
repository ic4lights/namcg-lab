#!/usr/bin/env python3
"""Item 254 generator, round 1: one insertion into chapters/appH-microscopic-proofs.tex.

  E1 (insertion) payload_src_r1.tex (LF source -> CRLF) spliced immediately before the unique anchor line
                 \\paragraph{The interface-deformed cone operator (model classification; not closure).}
                 i.e. directly after the item-253 paragraph (the response with the tip carried by a displacement).

POST is recomputed independently by slicing. Writes appH-spliced-r1.tex and payload_r1_crlf.tex into the proposal
folder only. Run from the repository root:

    python proposals/254-b-tip-form-algebra-replica/gen_payload_254.py
"""
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

DIR = 'proposals/254-b-tip-form-algebra-replica/'
PRE_SHA1 = '7aaf68cbafba727cf8f28688b60cfb18a9e159e7'
PRE_LEN = 1415604
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
PREV = b'\\paragraph{The response with the tip carried by a displacement of the background, and its vanishing'

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
print('PRE   sha1 %s  %d B' % (pk.sha1(pre), len(pre)))
assert pre.count(ANCHOR) == 1 and pre.count(PREV) == 1
i_prev, i_anc = pre.index(PREV), pre.index(ANCHOR)
assert i_prev < i_anc and pre[i_prev:i_anc].count(b'\\paragraph{') == 1, 'anchor must directly follow the item-253 paragraph'
print('anchor unique at PRE L%d; directly preceded by the item-253 paragraph (PRE L%d)' %
      (pk.line_of(pre, i_anc), pk.line_of(pre, i_prev)))
labels = pk.chapter_labels()

src = open(DIR + 'payload_src_r1.tex', 'rb').read()
assert b'\r' not in src, 'payload source must be LF'
payload = pk.to_crlf_payload(src)
cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', labels=labels)
print('[E1] kit guards')
pk.check_payload(payload, cfg)

# ---------------------------------------------------------------- extra guards, each with a positive control
NEED = [b'\\operatorname{Tr}', b'\\rho_D^n', b'\\Theta', b'\\bigoplus', b'\\otimes', b'\\mathbb I', b'\\tfrac12',
        b'\\Delta_n', b'\\partial_c', b'\\theta', b'\\rangle', b'\\langle', b'\\sqrt{2\\theta c}', b'\\epsilon_p',
        b'\\operatorname{Re}', b'\\mu_p', b'\\neq0', b'\\ln K', b'\\lvert\\ell\\rvert', b'\\ref{ass:EE}',
        b"R\\'enyi", b'\\mathrm{tot}', b'\\to\\infty', b'\\pm\\mathrm ia^2', b'\\dagger', b'\\mapsto', b'\\alpha\\mathbb I', b'e^{\\mathrm i\\beta}', b'\\bigl', b'\\bigr']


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

# scope: no claim that the tip IS transported for the cover, no closure, no metric input
FORBID = [rb'is of the transported form', rb'stationarity (?:is|holds)', rb'emergent metric', rb'Jacobson',
          rb'derives? Assumption']
def forb(p):
    q = b' '.join(p.split())
    return [f for f in FORBID if re.search(f, q)]
assert forb(payload) == [], forb(payload)
assert forb(payload + b' the tip is of the transported form') != []
print('CTRL scope-forbidden FIRED on injected "is of the transported form"')

# every number quoted in the payload is pinned (checked against verify254_output.txt by check_quoted_254.py)
nums = sorted(set(re.findall(rb'-?\d+\.\d+', payload)))
print('quoted decimals in payload:', b' '.join(nums).decode())
assert nums == sorted([b'0.004', b'-0.0157', b'-0.0636', b'-0.0156', b'-0.0625', b'-0.297', b'-0.701', b'-1.292']), nums

post = pk.splice_before(pre, ANCHOR, payload)
i = pre.index(ANCHOR)
post2 = pre[:i] + payload + pre[i:]
assert post == post2 and len(post) == len(pre) + len(payload)
open(DIR + 'payload_r1_crlf.tex', 'wb').write(payload)
open(DIR + 'appH-spliced-r1.tex', 'wb').write(post)
print(pk.splice_report(pre, payload, post, ANCHOR))
print('INS   sha1 %s  %d B  %d CRLF' % (pk.sha1(payload), len(payload), payload.count(b'\r\n')))
print('POST  sha1 %s  %d B' % (pk.sha1(post), len(post)))
print('payload starts at POST L%d; anchor moves to POST L%d' % (pk.line_of(post, i), pk.line_of(post, post.index(ANCHOR))))
