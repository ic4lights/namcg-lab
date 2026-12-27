#!/usr/bin/env python3
"""Package 289 r2 payload generator. Run from the repository root:
    python proposals/289-a-replica-h-dependence/make_payload_r2.py
Pins review-r1.md and payload_src_r1.tex by sha1, applies the review-r1 corrected snippet to payload_src_r1.tex
(whitespace-insensitive match, exactly once), asserts that this is the only change, writes payload_src_r2.tex (LF).
Pins PRE (appH), loads payload_src_r2.tex (LF), converts to CRLF, runs the kit guards with positive controls,
a backslash-survival guard, a label-vocabulary guard and a ref-resolution guard (each with its own positive
control), splices immediately before Problem A's Missing-step paragraph (directly after the item-202 closer)
and writes the CRLF payload and the spliced copy into this folder.
"""
import hashlib
import os
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

HERE = 'proposals/289-a-replica-h-dependence'
SRC1 = os.path.join(HERE, 'payload_src_r1.tex')
SRC1_SHA1 = '26a8475f39fb9656e05d904d21a77fcf088ab743'
SRC = os.path.join(HERE, 'payload_src_r2.tex')
REVIEW = os.path.join(HERE, 'review-r1.md')
REVIEW_SHA1 = '1e8223ec32394ddbb46cc14ddd49489658c3441b'
PRE_PATH = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = '3552ebc1bc3d6b6e88642783537b4ff11c4de7d0'
PRE_LEN = 1624534
ANCHOR = (b'\\paragraph{Missing step.}\r\n'
          b'An error-controlled identification of the algebraic inclusion generated')
PREV_CLOSER = (b'decide whether replica traces or entropies of the cut depend on \\(h\\), '
               b'and close nothing in Problem~A.\r\n\r\n')
CLOSER = b'derive the dictionary assumption, and close nothing in Problem~A.\r\n\r\n'


def h(b):
    return hashlib.sha1(b).hexdigest()


# ---- review pin and the corrected snippet (the only payload change) ----
rev = open(REVIEW, 'rb').read()
assert h(rev) == REVIEW_SHA1, 'review-r1.md hash drift'
print('review-r1.md sha1 %s  %d B (pinned)' % (h(rev), len(rev)))
OLD = (b'it is smaller than the displacement by a factor of order \\(\\lvert\\theta_0\\rvert/\\ell^2\\), '
       b'the order of the higher-derivative corrections in \\(\\Theta\\) of Equation~\\eqref{eq:dictionary}.')
NEW = (b'it is smaller than the displacement by a factor of order \\(\\lvert\\theta_0\\rvert/\\ell^2\\), '
       b'the relative order of the first correction to the Moyal commutator of '
       b'Remark~\\ref{rem:ch3-moyal-check} at the same wave numbers.')


def ws(b):
    return b' '.join(b.split())


rflat = ws(rev)
assert rflat.count(ws(OLD)) == 1 and rflat.count(ws(NEW)) == 1, 'snippet text must be the review snippet verbatim'
src1 = open(SRC1, 'rb').read()
assert h(src1) == SRC1_SHA1
pat = re.compile(rb'\s+'.join(re.escape(t) for t in OLD.split()))
hits = pat.findall(src1)
assert len(hits) == 1, len(hits)
src = pat.sub(lambda m: NEW, src1)
# only change: the snippet
k = src1.index(hits[0])
assert src[:k] == src1[:k] and src[k + len(NEW):] == src1[k + len(hits[0]):]
assert len(src) - len(src1) == len(NEW) - len(hits[0])
assert src.count(b'eq:dictionary') == 0 and src.count(b'rem:ch3-moyal-check') == 1
print('snippet applied exactly once (whitespace-insensitive); prefix/suffix byte-identical; delta %+d B'
      % (len(src) - len(src1)))
ctrl_src = src1.replace(b'the order of the higher', b'the  order of  the higher', 1)
assert len(pat.findall(ctrl_src)) == 1
ctrl_src2 = src1 + b'\n' + hits[0] + b'\n'
fired = len(pat.findall(ctrl_src2)) != 1
print('CTRL-%s snippet-once (duplicate occurrence injected); whitespace-variant still matched' %
      ('FIRED' if fired else 'DEAD'))
assert fired
open(SRC, 'wb').write(src)
assert b'\r' not in src and src.endswith(b'\n') and not src.endswith(b'\n\n')
print('payload_src_r2.tex sha1 %s  %d B' % (h(src), len(src)))

# ---- PRE pin and anchor ----
pre = pk.read(PRE_PATH, sha1=PRE_SHA1, length=PRE_LEN)
assert pre.count(ANCHOR) == 1
i = pre.index(ANCHOR)
assert pre[i - len(PREV_CLOSER):i] == PREV_CLOSER, 'anchor must directly follow the item-202 closer'
j = pre.rfind(b'\\paragraph{The Faddeev--Popov structure of the Darboux-tuple selection', 0, i)
assert j > 0 and pre.find(b'\\paragraph{', j + 1) == i
print('anchor unique; directly follows the closer of the Faddeev--Popov paragraph (item 202); no paragraph between')

# ---- payload: CRLF, one trailing blank line ----
payload = pk.to_crlf_payload(src)
assert payload.endswith(b'\r\n\r\n') and not payload.endswith(b'\r\n\r\n\r\n')
cfg = pk.GuardConfig(closer=CLOSER, closer_token=b'close nothing in Problem~A', cite_keys=set())
pk.check_payload(payload, cfg)

diff = pk.escape_survival(src, payload)
print('backslash-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
ctrl = payload.replace(b'\\theta', b'\theta', 1)
fired = bool(pk.escape_survival(src, ctrl))
print('CTRL-%s backslash-survival' % ('FIRED' if fired else 'DEAD'))
assert fired
TOKS = (b'\\theta_0', b'\\epsilon', b'\\chi', b'\\mathcal J', b'\\mathcal M', b'\\mathrm{Ad}', b'\\partial',
        b'\\alpha', b'\\beta', b'\\delta', b'\\Delta_K', b'\\ell', b'\\star', b'\\phi', b'\\xi', b'\\lvert')
for tok in TOKS:
    assert payload.count(tok) == src.count(tok) > 0, tok
# r2: the only \Theta of r1 sat in the replaced sentence; keep the count-equality check, drop the presence requirement
assert payload.count(b'\\Theta') == src.count(b'\\Theta') == 0
print('token counts src == payload for %d escape-prone tokens (+ \\Theta: 0 == 0 after the snippet)' % len(TOKS))

LABELS = rb'\b(CLOSED|DERIVED|CRITICAL PATH|PROGRAMME CONDITIONAL|OPTIONAL|OPEN)\b'
bad = re.search(LABELS, payload)
print('label-vocabulary: ' + ('CLEAN' if not bad else repr(bad.group(0))))
assert not bad
fired = bool(re.search(LABELS, pk._inject(payload, b' DERIVED ')))
print('CTRL-%s label-vocabulary' % ('FIRED' if fired else 'DEAD'))
assert fired

labels = pk.chapter_labels()
REFS = {b'sec:status-B', b'rem:ch3-moyal-check', b'ass:emergent-op'}


def unresolved(p):
    refs = set(re.findall(rb'\\(?:ref|eqref)\{([^}]*)\}', p))
    out = [r for r in refs if r not in labels]
    if refs != REFS:
        out.append(b'ref-set:' + b','.join(sorted(refs)))
    return out


for r in REFS:
    n = sum(open(os.path.join(dp, f), 'rb').read().count(b'\\label{' + r + b'}')
            for dp, _, fs in os.walk('chapters') for f in fs if f.endswith('.tex'))
    assert n == 1, (r, n)
u = unresolved(payload)
print('ref resolution: ' + ('CLEAN (sec:status-B, rem:ch3-moyal-check, ass:emergent-op each defined once)' if not u else repr(u)))
assert not u
fired = bool(unresolved(pk._inject(payload, b' \\ref{sec:status-Bx} ')))
print('CTRL-%s ref resolution' % ('FIRED' if fired else 'DEAD'))
assert fired

# ---- splice ----
post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
assert len(post) == len(pre) + len(payload)
assert pre.replace(ANCHOR, payload + ANCHOR) == post
print('POST slice check: OK; independent replace(anchor, INS+anchor) == POST')
open(os.path.join(HERE, 'appH-microscopic-proofs-spliced-r2.tex'), 'wb').write(post)
open(os.path.join(HERE, 'payload_r2.crlf.tex'), 'wb').write(payload)
print('PAYLOAD sha1 %s  %d B' % (h(payload), len(payload)))
print('POST sha1 %s  %d B' % (h(post), len(post)))
print('wrote spliced copy and CRLF payload')
