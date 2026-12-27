#!/usr/bin/env python3
"""Package 291 r2 payload generator. Run from the repository root:
    python proposals/291-a-jm-remainder-area/make_payload_r2.py
Pins PRE (appH), the r1 source and review-r1.md; derives payload_src_r2.tex by applying the four corrected
snippets of review-r1.md (m3, m2, m1, M1), each original found exactly once (whitespace-insensitive), asserts
nothing else changed, loads payload_src_r2.tex (LF), converts to CRLF, runs the kit guards with positive controls,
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
SRC1 = os.path.join(HERE, 'payload_src_r1.tex')
SRC1_SHA1 = 'eaa6e2af6f3e0e26f908c03c899afc221b63b2db'
REVIEW = os.path.join(HERE, 'review-r1.md')
REVIEW_SHA1 = 'f3c646d80c40af1427613c016a4bd3470416cb7f'
SRC = os.path.join(HERE, 'payload_src_r2.tex')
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



def ws(b):
    return re.sub(rb'\s+', b' ', b).strip()


src1 = open(SRC1, 'rb').read()
assert h(src1) == SRC1_SHA1, 'r1 source pin'
rev = open(REVIEW, 'rb').read()
assert h(rev) == REVIEW_SHA1, 'review-r1.md pin'
sec = rev.split(b'## Corrected snippet', 1)[1]
blocks = re.findall(rb'```\r?\n(.*?)\r?\n```', sec, re.S)
tags = re.findall(rb'\*\*\((m3|m2|m1|M1)\)\*\*', sec)
assert tags == [b'm3', b'm2', b'm1', b'M1'] and len(blocks) == 8, (tags, len(blocks))
pairs = [(blocks[2 * k].replace(b'\r', b''), blocks[2 * k + 1].replace(b'\r', b'')) for k in range(4)]
def pat(b):
    return re.compile(rb'\s+'.join(re.escape(t) for t in b.split()))


spans = []
for old, _ in pairs:
    ms = list(pat(old).finditer(src1))
    assert len(ms) == 1
    spans.append(ms[0].span())
r2 = src1
for t, (old, new) in zip(tags, pairs):
    ms = list(pat(old).finditer(r2))
    assert len(ms) == 1 and r2.count(new) == 0, t
    assert ws(src1).count(ws(old)) == 1, t
    r2 = r2[:ms[0].start()] + new + r2[ms[0].end():]
    print('snippet %s: original found exactly once (whitespace-insensitive), replaced verbatim' % t.decode())
# nothing else changed: (a) reversing every replacement recovers r1 byte-for-byte;
# (b) every differing byte region of r1 vs r2 lies inside one original's span
back = r2
for old, new in reversed(pairs):
    assert back.count(new) == 1
    back = back.replace(new, old, 1)
assert back == src1
import difflib
sm = difflib.SequenceMatcher(None, src1, r2, autojunk=False)
ops = [o for o in sm.get_opcodes() if o[0] != 'equal']
for tag_, i1, i2, j1, j2 in ops:
    # an insertion right after the newline that ends an original is the same edit (difflib alignment choice)
    ok = any(lo <= i1 and i2 <= hi for lo, hi in spans) or (
        tag_ == 'insert' and any(i1 == hi + 1 and src1[hi:hi + 1] == b'\n' and r2[j2 - 1:j2] == b'\n'
                                 for lo, hi in spans))
    assert ok, (tag_, i1, i2)
print('nothing else changed: reverse(r2) == r1; %d byte-diff regions, all inside the 4 snippet originals' % len(ops))
# control: an extra stray edit must be detected by the reverse check
stray = r2.replace(b'at the accuracy', b'at the  accuracy', 1)
bk = stray
for old, new in reversed(pairs):
    bk = bk.replace(new, old, 1) if bk.count(new) == 1 else bk
print('CTRL-%s nothing-else-changed (stray edit injected)' % ('FIRED' if bk != src1 else 'DEAD'))
assert bk != src1
assert b'at this order the dressed cut does not remove the weights' in r2
open(SRC, 'wb').write(r2)

src = open(SRC, 'rb').read()
assert b'\r' not in src and src.endswith(b'\n') and not src.endswith(b'\n\n')
print('payload_src_r2.tex sha1 %s  %d B' % (h(src), len(src)))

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
open(os.path.join(HERE, 'appH-microscopic-proofs-spliced-r2.tex'), 'wb').write(post)
open(os.path.join(HERE, 'payload_r2.crlf.tex'), 'wb').write(payload)
print('PAYLOAD sha1 %s  %d B' % (h(payload), len(payload)))
print('POST sha1 %s  %d B' % (h(post), len(post)))
print('wrote spliced copy and CRLF payload')
