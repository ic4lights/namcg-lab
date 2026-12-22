#!/usr/bin/env python3
"""Item 254 generator, round 2 (review-r1 F1-F8): one insertion into chapters/appH-microscopic-proofs.tex.

  E1 (insertion) payload_src_r2.tex (LF source -> CRLF) spliced immediately before the unique anchor line
                 \\paragraph{The interface-deformed cone operator (model classification; not closure).}
                 i.e. directly after the item-253 paragraph (the response with the tip carried by a displacement).

POST is recomputed independently by slicing. Writes appH-spliced-r2.tex and payload_r2_crlf.tex into the proposal
folder only. r1 files are not touched. Run from the repository root:

    python proposals/254-b-tip-form-algebra-replica/gen_payload_254_r2.py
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

src = open(DIR + 'payload_src_r2.tex', 'rb').read()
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
        b"R\\'enyi", b'\\mathrm{tot}', b'\\to\\infty', b'\\pm\\mathrm ia^2', b'\\dagger', b'\\mapsto', b'\\alpha\\mathbb I', b'e^{\\mathrm i\\beta}', b'\\bigl', b'\\bigr', b'\\tilde P_n', b'\\partial_n', b'\\lvert a\\rvert',
        b'\\tfrac1{24}', b'\\tfrac1{12}\\ln K', b'\\tfrac1n-n']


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
          rb'(?<!not )derives? Assumption']
def forb(p):
    q = b' '.join(p.split())
    return [f for f in FORBID if re.search(f, q)]
assert forb(payload) == [], forb(payload)
assert forb(payload + b' the tip is of the transported form') != []
print('CTRL scope-forbidden FIRED on injected "is of the transported form"')
assert forb(payload + b' and this derives Assumption~X') != []
print('CTRL scope-forbidden FIRED on injected "derives Assumption" (negated form in the scope sentence is allowed)')

# ---------------------------------------------------------------- review-r1 wording guard (S1-S8 and F8)
# phrases required by the gatekeeper snippets (with the two documented deviations:
#   N=\infty -> "infinite matrix size" because N is the number operator in this paragraph;
#   "contact term" -> "(\tfrac1n-n)\tilde P_n" because the normalisation paragraph names a contact operator)
REQUIRED = {
  'S1': [b'At infinite matrix size the matrix realisation of a replica of \\(\\operatorname{Tr}\\rho_D^n\\) recorded in this appendix is the coordinate matrix \\(w\\)',
         b'which realises \\((\\operatorname{Tr}\\rho_D^n)^n\\) for the scalar, ghost, \\(a^3\\) and \\(a^4\\) components;'],
  'S2': [b'gives the \\(n^2\\) copies of the \\(n=1\\) operator subtracted in that paragraph'],
  'S3': [b'The difference \\(A(w)-\\mathbb I_{n^2}\\otimes A(X)\\), which takes the place of \\((\\tfrac1n-n)\\tilde P_n\\) in the paragraph on the normalisation and is not supported at the tip, is therefore carried by a displacement'],
  'S4': [b'The heat trace \\(\\operatorname{Tr}e^{-tA(Y)}\\) is unchanged under',
         b'so its first variation \\(-t\\operatorname{Tr}\\bigl(e^{-tA(X)}DA(X)[v]\\bigr)\\), which is finite for \\(v\\) of finite support, vanishes'],
  'S5': [b'within these checks the transported part contributes no constant',
         b'Within these checks the exact difference converges as \\(K\\) grows'],
  'S6': [b"With the sum over \\(\\ell\\) as for the commutative cone its constant is the regular-branch value \\(-\\lvert a\\rvert(1-\\lvert a\\rvert)/2\\), the summand at \\(a=k/n\\) of the column sum of the paragraph on the R\\'enyi trace, which is not analytic at \\(a=0\\),"],
  'S7': [b'The area term is carried by the twist between sheets and is not produced at first order in the displacement of the background.'],
  'S8': [b'These statements are for infinite matrix size with \\(K\\) Fock states kept, the constant-\\(\\Theta\\) state,',
         b'the ghost weighting or the fixed-volume class, and they do not derive Assumption~\\ref{ass:EE}.'],
  'F8': [b'the coefficient of \\(\\ln K\\) is \\(-(c_s-c_r)^2/4\\) for a block with offsets \\(c_r\\) and \\(c_s\\)',
         b'carries \\(\\tfrac1{24}(\\tfrac1n-n)\\ln K\\) per column, to which \\(1-n\\partial_n\\) at \\(n=1\\) assigns \\(\\tfrac1{12}\\ln K\\) per component'],
}
REPLACED = [b'The cover of \\(\\operatorname{Tr}\\rho_D^n\\) with a matrix realisation', b'copies of the normalisation',
            b'The tip of this cover is therefore carried', b'Every function \\(\\operatorname{Tr}f(A(Y))\\)',
            b'the first variation of such a function', b'transported part of the tip contributes',
            b'whose part \\(-|a|/2\\)', b'\\(-a(1-a)/2\\)', b'beyond first order in the displacement',
            b'the fixed-volume class or Assumption']
def norm(p): return b' '.join(p.replace(b'\r\n', b'\n').split())
def wording(p):
    q = norm(p)
    miss = [(k, x) for k, xs in REQUIRED.items() for x in xs if norm(x) not in q]
    stale = [x for x in REPLACED if norm(x) in q]
    return miss, stale
miss, stale = wording(payload)
assert miss == [] and stale == [], (miss, stale)
print('review wording guard: %d required phrases present (S1-S8, F8), %d replaced phrases absent' %
      (sum(len(v) for v in REQUIRED.values()), len(REPLACED)))
assert wording(payload.replace(b'is not produced at first order', b'is produced beyond first order'))[0] != []
print('CTRL review-wording FIRED on removed S7 phrase')
assert wording(payload + b' copies of the normalisation')[1] != []
print('CTRL review-wording FIRED on re-injected replaced r1 phrase')

# every number quoted in the payload is pinned (checked against verify254_output.txt by check_quoted_254.py)
nums = sorted(set(re.findall(rb'-?\d+\.\d+', payload)))
print('quoted decimals in payload:', b' '.join(nums).decode())
assert nums == sorted([b'0.004', b'-0.0157', b'-0.0636', b'-0.0156', b'-0.0625', b'-0.297', b'-0.701', b'-1.292']), nums

post = pk.splice_before(pre, ANCHOR, payload)
i = pre.index(ANCHOR)
post2 = pre[:i] + payload + pre[i:]
assert post == post2 and len(post) == len(pre) + len(payload)
open(DIR + 'payload_r2_crlf.tex', 'wb').write(payload)
open(DIR + 'appH-spliced-r2.tex', 'wb').write(post)
print(pk.splice_report(pre, payload, post, ANCHOR))
print('INS   sha1 %s  %d B  %d CRLF' % (pk.sha1(payload), len(payload), payload.count(b'\r\n')))
print('POST  sha1 %s  %d B' % (pk.sha1(post), len(post)))
print('payload starts at POST L%d; anchor moves to POST L%d' % (pk.line_of(post, i), pk.line_of(post, post.index(ANCHOR))))
