#!/usr/bin/env python3
"""Package 298 r2 payload generator.  Run from the repository root:
    python proposals/298-a-pomega-slice-momenta-state/make_payload_r2.py
Builds payload_src_appH_r2.tex from the r1 source by an explicit list of exactly-once replacements (F1-F5 verbatim
from review-math-r1, F6 notation), writes diff_r1_r2.txt, re-pins the live appH PRE, checks the full Missing-step
anchor of Problem A (exactly once) and its context, runs the payload_kit guards with every positive control plus
backslash-survival, status-token, number-provenance and verify-output guards (each with a positive control),
splices with the canonical replace(anchor, payload+anchor, 1) and writes the spliced copy into this folder only.
"""
import difflib
import hashlib
import os
import re
import sys
sys.path.insert(0, 'scripts')
import payload_kit as pk  # noqa: E402

HERE = 'proposals/298-a-pomega-slice-momenta-state'
APPH = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1, PRE_LEN = '3bc5e5b6051d0c31bf5d5f2076e27388fffc354c', 1690206
ANCHOR = (b'\\paragraph{Missing step.}\r\n'
          b'Either route of the Problem~A item of Section~\\ref{sec:ch17-done}:')
R1_SRC_SHA1 = None  # printed below; r1 source is the hash-pinned input of the edit list


def h(b):
    return hashlib.sha1(b).hexdigest()


# ---------------------------------------------------------------- edit list (finding, old, new), each exactly once
EDITS = [
    ('F1',
     rb'Take \(q_1=0\), and let \(\Xi\) be real, antisymmetric and bounded with \([\Xi,1_R(J)]=T_w\)',
     rb'Take \(q_1=0\), and let \(\Xi\) be real, antisymmetric, bounded and acting at fixed \(x^2\), with \([\Xi,1_R(J)]=T_w\)'),
    ('F2',
     rb'the replica traces of the vacuum of the constant block for the image of \(R\) are the cover integrals branched along the displaced edge, equal to those along \(\partial R\) with the data pulled back by the flow.',
     rb'the replica traces of the vacuum of the constant block for the image of \(R\) are taken to be the cover integrals branched along the displaced edge, which equal those along \(\partial R\) with the data pulled back by the flow.'),
    ('F3',
     rb'and \(V=2\bar hb\).',
     rb'and \(V=2\bar hb\); for \(q_2\neq0\) the weight of this \(\Xi_h\) equals \(\kappa\) only on the pairs whose midpoint lies on \(\Pi\).'),
    ('F4',
     rb'along the flow part, exact symmetry statements under the differentiability of the replica data, with symbolic checks of the area and of the parity under \(P\).',
     rb'along the flow part, exact symmetry statements under the differentiability of the replica data, with the change of the \(\LUV^2\) term along the flow taken from Section~\ref{sec:status-B} under its hypotheses, and symbolic checks of the area and of the parity under \(P\).'),
    ('F5',
     rb'\(T_\kappa\) maps a vector supported on the hyperplane \(x^2=t\) to vectors supported on \(x^2=t\pm b_2\)',
     rb'\(T_\kappa\) maps a distribution supported on the hyperplane \(x^2=t\) to distributions supported on \(x^2=t\pm b_2\)'),
    ('F6a',
     rb'\(\Xi_v=\mathcal M_vS_b-S_{-b}\mathcal M_v\) for a function \(v\), and \(r(y)=',
     rb'\(\Xi_u=\mathcal M_uS_b-S_{-b}\mathcal M_u\) for a function \(u\), and \(r_b(y)='),
    ('F6b', rb'[J^X_2,P_\omega]\Big|_{\epsilon=0}=\Xi_v,', rb'[J^X_2,P_\omega]\Big|_{\epsilon=0}=\Xi_u,'),
    ('F6c', rb'  v(y)=\tfrac12', rb'  u(y)=\tfrac12'),
    ('F6d', rb'\bigl(\zeta^2-b_2\,r(y)\bigr)', rb'\bigl(\zeta^2-b_2\,r_b(y)\bigr)'),
    ('F6e', rb'only if \(\zeta^2=b_2r\) on the crossing pairs', rb'only if \(\zeta^2=b_2r_b\) on the crossing pairs'),
    ('F6f', rb'paragraph \(r=(\zeta\cdot n)/(b\cdot n)\) on', rb'paragraph \(r_b=(\zeta\cdot n)/(b\cdot n)\) on'),
]

src1 = open(os.path.join(HERE, 'payload_src_appH_r1.tex'), 'rb').read()
print('r1 source %s %d B' % (h(src1), len(src1)))
src = src1
for tag, old, new in EDITS:
    n = src.count(old)
    assert n == 1, (tag, n)
    src = src.replace(old, new, 1)
    print('EDIT %-4s applied exactly once (%+d B)' % (tag, len(new) - len(old)))
fired = (src1 + EDITS[0][1]).count(EDITS[0][1]) == 1
print('CTRL-%s edit-uniqueness' % ('DEAD' if fired else 'FIRED'))
assert not fired
for tag, old, new in EDITS:
    assert old not in src or old in new, tag
assert b'\\Xi_v' not in src and b'r(y)' not in src and b'a vector supported' not in src
open(os.path.join(HERE, 'payload_src_appH_r2.tex'), 'wb').write(src)
print('r2 source %s %d B' % (h(src), len(src)))

# ---------------------------------------------------------------- diff r1 -> r2 (sentence-split for readability)
def sents(b):
    return [x + '\n' for x in re.split(r'(?<=[.:;])\s+|\n', b.decode('ascii')) if x]


with open(os.path.join(HERE, 'diff_r1_r2.txt'), 'w', newline='\n') as f:
    f.write('diff of payload source r1 -> r2 (package 298), split at sentence boundaries\n')
    f.write('r1 %s %d B ; r2 %s %d B\n\n' % (h(src1), len(src1), h(src), len(src)))
    f.write('edits (each applied exactly once):\n')
    for tag, old, new in EDITS:
        f.write('[%s]\n  - %s\n  + %s\n' % (tag, old.decode(), new.decode()))
    f.write('\nunified diff (sentence units):\n')
    f.writelines(difflib.unified_diff(sents(src1), sents(src), 'payload_src_appH_r1.tex', 'payload_src_appH_r2.tex', n=0))
print('diff_r1_r2.txt written')

# ---------------------------------------------------------------- PRE, anchor, context
pre = pk.read(APPH, sha1=PRE_SHA1, length=PRE_LEN)
print('PRE %s %d B' % (h(pre), len(pre)))
assert pre.count(ANCHOR) == 1, pre.count(ANCHOR)
print('anchor: full Missing-step anchor occurs exactly once (short form occurs %d times)'
      % pre.count(b'\\paragraph{Missing step.}'))
fired = (pre + ANCHOR).count(ANCHOR) != 1
print('CTRL-%s anchor-uniqueness' % ('FIRED' if fired else 'DEAD'))
assert fired
i = pre.index(ANCHOR)


def context_ok(data, j):
    prev = data[:j].rstrip(b'\r\n')
    return (prev.endswith(b'derive the proper-time limits or the dictionary assumption, and close nothing in Problem~A.')
            and b'\\paragraph{The response of the replica data of the Jordan cut to a weight on crossing pairs: '
                b'the frozen cone in place of the kernel assumption' in data[j - 14000:j])


assert context_ok(pre, i)
print('anchor context: preceded directly by the item-211 paragraph closer')
fired = not context_ok(pre.replace(b'the frozen cone in place of', b'the frozen cone instead of', 1), i)
print('CTRL-%s anchor-context' % ('FIRED' if fired else 'DEAD'))
assert fired

# ---------------------------------------------------------------- payload guards
assert b'\r' not in src
payload = pk.to_crlf_payload(src)
TOKENS = {b'\\ref': 4, b'\\eqref': 0, b'\\cite': 0, b'\\Xi': 16, b'\\LUV': 2, b'\\kappa': 9, b'\\Sigma': 4}
cfg = pk.GuardConfig(closer=b'close nothing in Problem~A.\r\n\r\n',
                     closer_token=b'close nothing in Problem~A',
                     cite_keys=set(),
                     token_counts=TOKENS)
pk.check_payload(payload, cfg)

d = pk.escape_survival(src, payload)
print('backslash-survival: ' + ('CLEAN' if not d else repr(d)))
assert not d
fired = bool(pk.escape_survival(src, payload.replace(b'\\partial R', b'partial R', 1)))
print('CTRL-%s backslash-survival' % ('FIRED' if fired else 'DEAD'))
assert fired
nb1, nb2 = src1.count(b'\\'), payload.count(b'\\')
nb_new = sum(new.count(b'\\') - old.count(b'\\') for _, old, new in EDITS)
print('backslash count: r1 %d + edits %d = %d ; payload %d' % (nb1, nb_new, nb1 + nb_new, nb2))
assert nb1 + nb_new == nb2


def label_tokens(p):
    return [t for t in (b'Status:', b'CRITICAL PATH', b'PROGRAMME CONDITIONAL', b'Chapter~1', b'Chapter~2',
                        b'Chapter 1', b'Appendix~H', b'DERIVED', b'breakthrough', b'milestone', b'solved',
                        b'closes Problem') if t in p]


assert not label_tokens(payload)
print('status/hard-number tokens: CLEAN')
fired = bool(label_tokens(payload.replace(b'close nothing', b'CRITICAL PATH close nothing', 1)))
print('CTRL-%s status-tokens' % ('FIRED' if fired else 'DEAD'))
assert fired

ALLOWED = {b'0', b'1', b'2', b'3', b'4', b'12'}


def numbers(p):
    t = re.sub(rb'\\(?:cite|ref|eqref)\{[^}]*\}', b'', p)
    t = re.sub(rb'\\[a-zA-Z]+', b'', t)
    return set(re.findall(rb'(?<![A-Za-z_^])\d+(?:\.\d+)?', t))


extra = numbers(payload) - ALLOWED
print('numbers in payload: %s ; unlisted: %s' % (sorted(numbers(payload)), sorted(extra)))
assert not extra
fired = bool(numbers(payload.replace(b'of order \\(\\lvert b\\rvert^3\\)', b'of order \\(0.7\\lvert b\\rvert^3\\)', 1))
             - ALLOWED)
print('CTRL-%s number-provenance' % ('FIRED' if fired else 'DEAD'))
assert fired

for fn, need in (('verify_298.out', b'SUMMARY: 46 PASS, 0 FAIL'),
                 ('verify_298_offdef.out', b'SUMMARY: 79 PASS, 0 FAIL (off-default included)')):
    out = open(os.path.join(HERE, fn), 'rb').read()
    assert need in out and b'\nFAIL' not in out, fn
    print('%s: %s' % (fn, need.decode()))
fired = b'SUMMARY: 46 PASS, 0 FAIL' in open(os.path.join(HERE, 'verify_298_offdef.out'), 'rb').read()
print('CTRL-%s verify-summary-pin (default pin must not match the off-default file)' % ('DEAD' if fired else 'FIRED'))
assert not fired

# ---------------------------------------------------------------- splice
post = pk.splice_before(pre, ANCHOR, payload)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
assert post[i - 4:i] == b'\r\n\r\n' and post[i + len(payload) - 4:i + len(payload)] == b'\r\n\r\n'
assert len(post) == len(pre) + len(payload)
assert post == pre.replace(ANCHOR, payload + ANCHOR, 1)
open(os.path.join(HERE, 'payload_appH_r2.crlf.tex'), 'wb').write(payload)
open(os.path.join(HERE, 'appH-microscopic-proofs-spliced-r2.tex'), 'wb').write(post)
print(pk.splice_report(pre, payload, post, ANCHOR))
print('INS %s %d B' % (h(payload), len(payload)))
print('POST %s %d B (= PRE + INS, recomputed by slicing and by canonical replace)' % (h(post), len(post)))
print('splice at PRE byte %d, line %d' % (i, pre[:i].count(b'\n') + 1))
