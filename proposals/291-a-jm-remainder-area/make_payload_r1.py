#!/usr/bin/env python3
"""Package 291 r1 payload generator. Run from the repository root:
    python proposals/291-a-jm-remainder-area/make_payload_r1.py
Pins PRE (appH), loads payload_src_r1.tex (LF), converts to CRLF, runs the kit guards with positive controls,
a backslash-survival guard, an escape-prone token-count guard, a label-vocabulary guard and a ref-resolution
guard (each with its own positive control), splices immediately before Problem A's Missing-step paragraph
(directly after the closer of the paragraph on the dependence of the replica data on the weights, item 203)
and writes the CRLF payload and the spliced copy into this folder.  Writes nothing outside this folder.
"""
import hashlib
import os
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

HERE = 'proposals/291-a-jm-remainder-area'
SRC = os.path.join(HERE, 'payload_src_r1.tex')
PRE_PATH = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = '087d64171191576c2d64d48c9d5598f74f38a753'
PRE_LEN = 1632156
ANCHOR = (b'\\paragraph{Missing step.}\r\n'
          b'An error-controlled identification of the algebraic inclusion generated')
PREV_CLOSER = (b'identify the dressed regions with diamonds without Assumption~\\ref{ass:emergent-op}, '
               b'derive the dictionary assumption, and close nothing in Problem~A.\r\n\r\n')
PREV_HEAD = b'\\paragraph{Dependence of the replica data of the Darboux-tuple cut on the weights'
CLOSER = b'derive the dictionary assumption, and close nothing in Problem~A.\r\n\r\n'


def h(b):
    return hashlib.sha1(b).hexdigest()


src = open(SRC, 'rb').read()
assert b'\r' not in src and src.endswith(b'\n') and not src.endswith(b'\n\n')
print('payload_src_r1.tex sha1 %s  %d B' % (h(src), len(src)))

# ---- PRE pin and anchor ----
pre = pk.read(PRE_PATH, sha1=PRE_SHA1, length=PRE_LEN)
assert pre.count(ANCHOR) == 1
i = pre.index(ANCHOR)
assert pre[i - len(PREV_CLOSER):i] == PREV_CLOSER, 'anchor must directly follow the item-203 closer'
j = pre.rfind(PREV_HEAD, 0, i)
assert j > 0 and pre.find(b'\\paragraph{', j + 1) == i
assert pre.rfind(b'\\label{sec:status-A}', 0, i) > 0 and pre.find(b'\\label{sec:status-B}', 0, i) < 0
print('anchor unique; inside sec:status-A; directly follows the closer of the item-203 paragraph; no paragraph between')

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
TOKS = (b'\\theta_0', b'\\theta', b'\\epsilon', b'\\chi', b'\\mathcal J', b'\\mathcal M', b'\\mathcal L', b'\\partial',
        b'\\alpha', b'\\beta', b'\\delta', b'\\ell', b'\\phi', b'\\lvert', b'\\rvert', b'\\kappa', b'\\otimes',
        b'\\sin', b'\\frac', b'\\tfrac', b'\\bigl', b'\\bigr', b'\\Big', b'\\LUV', b'\\mathbb', b'\\neq', b'\\le',
        b'\\dagger', b'\\mapsto', b'\\times', b'\\sum', b'\\mathrm')
for tok in TOKS:
    assert payload.count(tok) == src.count(tok) > 0, tok
print('token counts src == payload > 0 for %d escape-prone tokens' % len(TOKS))
fired = payload.replace(b'\\rvert', b'\rvert', 1).count(b'\\rvert') != src.count(b'\\rvert')
print('CTRL-%s token-count (\\rvert -> CR+vert injected)' % ('FIRED' if fired else 'DEAD'))
assert fired

LABELS = rb'\b(CLOSED|DERIVED|CRITICAL PATH|PROGRAMME CONDITIONAL|OPTIONAL|OPEN)\b'
bad = re.search(LABELS, payload)
print('label-vocabulary: ' + ('CLEAN' if not bad else repr(bad.group(0))))
assert not bad
fired = bool(re.search(LABELS, pk._inject(payload, b' DERIVED ')))
print('CTRL-%s label-vocabulary' % ('FIRED' if fired else 'DEAD'))
assert fired

labels = pk.chapter_labels()
REFS = {b'sec:status-B', b'eq:LUV-def', b'ass:emergent-op'}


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
print('ref resolution: ' + ('CLEAN (sec:status-B, eq:LUV-def, ass:emergent-op each defined once)' if not u else repr(u)))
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
open(os.path.join(HERE, 'appH-microscopic-proofs-spliced-r1.tex'), 'wb').write(post)
open(os.path.join(HERE, 'payload_r1.crlf.tex'), 'wb').write(payload)
print('PAYLOAD sha1 %s  %d B' % (h(payload), len(payload)))
print('POST sha1 %s  %d B' % (h(post), len(post)))
print('wrote spliced copy and CRLF payload')
