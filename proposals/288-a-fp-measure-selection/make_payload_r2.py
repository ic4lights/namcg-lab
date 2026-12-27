#!/usr/bin/env python3
"""Package 288 r2 payload generator. Run from the repository root:
    python proposals/288-a-fp-measure-selection/make_payload_r2.py
Pins review-r1.md (sha1) and payload_src_r1.tex, parses the review's corrected snippets 1-11 from the pinned review,
applies each verbatim modulo whitespace (each original exactly once), asserts that nothing else changed, writes
payload_src_r2.tex, then pins PRE, converts to CRLF, runs the kit guards (with positive controls), a
backslash-survival guard, a label-vocabulary guard and a \\LUV / sec:status-B resolution guard (each with its own
positive control), splices before Problem A's Missing-step paragraph and writes the spliced copy here.
"""
import hashlib
import os
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

HERE = 'proposals/288-a-fp-measure-selection'
REVIEW = os.path.join(HERE, 'review-r1.md')
REVIEW_SHA1 = 'd279f521df97cc6341a83479f18d7032bb5fce6a'
SRC1 = os.path.join(HERE, 'payload_src_r1.tex')
SRC1_SHA1 = 'c7cb533c'  # prefix recorded in proposal-r1.md
PRE_PATH = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = '8144b31ba4c0dbfc18103e0104f262da6f98c735'
PRE_LEN = 1615154
ANCHOR = (b'\\paragraph{Missing step.}\r\n'
          b'An error-controlled identification of the algebraic inclusion generated')
PREV_CLOSER = b'depend on \\(h\\), and close nothing in Problem~A.\r\n\r\n'
CLOSER = b'depend on \\(h\\), and close nothing in Problem~A.\r\n\r\n'


def h(b):
    return hashlib.sha1(b).hexdigest()


# ---- 1. pinned inputs ----
rev = open(REVIEW, 'rb').read()
assert h(rev) == REVIEW_SHA1, 'review-r1.md moved: ' + h(rev)
src1 = open(SRC1, 'rb').read()
assert h(src1).startswith(SRC1_SHA1), 'payload_src_r1.tex moved: ' + h(src1)
assert b'\r' not in src1
print('review-r1.md sha1 %s (pinned); payload_src_r1.tex sha1 %s' % (h(rev), h(src1)))

# ---- 2. parse snippets 1-11 from the pinned review ----
rtxt = rev.decode('utf-8')
sec = rtxt.split('## Corrected snippet', 1)[1].split('**Ledger wording', 1)[0]
items = re.split(r'\n(?=\d{1,2}\. Replace )', '\n' + sec)
items = [it for it in items if re.match(r'\d{1,2}\. Replace ', it)]
assert len(items) == 11, len(items)
pairs = []  # (snippet no, original, replacement)
for it in items:
    n = int(it.split('.', 1)[0])
    segs = re.findall(r'`([^`]*)`', it)
    if n == 3:
        assert len(segs) == 3
        pairs.append((n, segs[0], segs[1] + '\n' + segs[2]))  # two sentences, separate source lines
    elif n in (10, 11):
        assert len(segs) == 4
        pairs.append((n, segs[0], segs[1]))
        pairs.append((n, segs[2], segs[3]))
    else:
        assert len(segs) == 2, (n, segs)
        pairs.append((n, segs[0], segs[1]))
assert [p[0] for p in pairs] == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 11, 11]
print('parsed %d replacements from snippets 1-11' % len(pairs))


def ws_pat(s):
    toks = s.split()
    return re.compile(r'\s+'.join(re.escape(t) for t in toks))


def norm(s):
    return ' '.join(s.split())


# ---- 3. apply, each original exactly once in r1 and in the running text ----
s1 = src1.decode('ascii')
cur = s1
for n, old, new in pairs:
    pat = ws_pat(old)
    assert len(pat.findall(s1)) == 1, ('original not once in r1', n, old)
    assert len(pat.findall(cur)) == 1, ('original not once in running text', n, old)
    cur = pat.sub(lambda m: new, cur, count=1)
s2 = cur
print('applied: each original exactly once (r1 and running text)')

# ---- 4. nothing else changed: reverse substitution restores r1 modulo whitespace ----
back = s2
for n, old, new in reversed(pairs):
    pat = ws_pat(new)
    assert len(pat.findall(back)) == 1, ('replacement not once in r2', n)
    back = pat.sub(lambda m: old, back, count=1)
assert norm(back) == norm(s1)
for n, old, new in pairs:
    assert len(ws_pat(new).findall(s2)) == 1
print('nothing-else-changed: reverse substitution restores r1 modulo whitespace')
# positive control: an extra edit must be detected
ctl = s2.replace('positive on the Euclidean section', 'positive on the Euclidean slice', 1)
bk = ctl
for n, old, new in reversed(pairs):
    bk = ws_pat(new).sub(lambda m: old, bk, count=1)
fired = norm(bk) != norm(s1)
print('CTRL-%s nothing-else-changed' % ('FIRED' if fired else 'DEAD'))
assert fired
# snippet 3: two sentences on separate source lines
i3 = s2.index('and the identity does not apply to it.')
assert s2[i3 + len('and the identity does not apply to it.')] == '\n'
assert s2[i3:].split('\n', 2)[1].startswith('With one proper-time cut-off per operator')
print('snippet 3: two sentences on separate source lines')
assert s2.endswith('\n') and '\r' not in s2
src2 = s2.encode('ascii')
open(os.path.join(HERE, 'payload_src_r2.tex'), 'wb').write(src2)
print('payload_src_r2.tex sha1 %s  %d B' % (h(src2), len(src2)))

# ---- 5. PRE pin and anchor ----
pre = pk.read(PRE_PATH, sha1=PRE_SHA1, length=PRE_LEN)
assert pre.count(ANCHOR) == 1
i = pre.index(ANCHOR)
assert pre[i - len(PREV_CLOSER):i] == PREV_CLOSER, 'anchor must directly follow the item-200 paragraph closer'
assert pre.rfind(b'\\paragraph{The weights of the Darboux-tuple selection from the action', 0, i) > 0
print('anchor unique; directly follows the closer of the weights-from-the-action paragraph')

# ---- 6. kit guards ----
payload = pk.to_crlf_payload(src2)
cfg = pk.GuardConfig(closer=CLOSER, closer_token=b'close nothing in Problem~A', cite_keys=set())
pk.check_payload(payload, cfg)

diff = pk.escape_survival(src2, payload)
print('backslash-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
ctrl = payload.replace(b'\\theta', b'\theta', 1)
fired = bool(pk.escape_survival(src2, ctrl))
print('CTRL-%s backslash-survival' % ('FIRED' if fired else 'DEAD'))
assert fired
TOKS = (b'\\theta_0', b'\\eta', b'\\xi', b'\\epsilon', b'\\mathsf a', b'\\mathrm{ad}', b'\\Lambda',
        b'\\Delta_K', b'\\ell_A', b'\\alpha', b'\\beta', b'\\nu', b'\\LUV', b'\\ref{sec:status-B}')
for tok in TOKS:
    assert payload.count(tok) == src2.count(tok) > 0, tok
print('token counts src == payload for %d escape-prone tokens' % len(TOKS))

LABELS = rb'\b(CLOSED|DERIVED|CRITICAL PATH|PROGRAMME CONDITIONAL|OPTIONAL)\b'
bad = re.search(LABELS, payload)
print('label-vocabulary: ' + ('CLEAN' if not bad else repr(bad.group(0))))
assert not bad
fired = bool(re.search(LABELS, pk._inject(payload, b' DERIVED ')))
print('CTRL-%s label-vocabulary' % ('FIRED' if fired else 'DEAD'))
assert fired

# ---- 7. \LUV and sec:status-B resolve ----
main_tex = open('namcg-book7.tex', 'rb').read()
labels = pk.chapter_labels()


def resolve(p):
    macros = set(re.findall(rb'\\(LUV\w*)', p))
    refs = set(re.findall(rb'\\ref\{([^}]*)\}', p))
    bad = [m for m in macros if main_tex.count(b'\\newcommand{\\' + m + b'}') != 1]
    bad += [r for r in refs if r not in labels]
    return bad


assert main_tex.count(b'\\newcommand{\\LUV}{') == 1
assert b'sec:status-B' in labels
chap_defs = sum(open(os.path.join(dp, f), 'rb').read().count(b'\\label{sec:status-B}')
                for dp, _, fs in os.walk('chapters') for f in fs if f.endswith('.tex'))
assert chap_defs == 1
r = resolve(payload)
print('LUV/sec:status-B resolution: ' + ('CLEAN (\\LUV defined once; sec:status-B defined once)' if not r else repr(r)))
assert not r
fired = bool(resolve(pk._inject(payload, b' \\(\\LUVx\\) \\ref{sec:status-Bx} ')))
print('CTRL-%s LUV/sec:status-B resolution' % ('FIRED' if fired else 'DEAD'))
assert fired

# ---- 8. splice ----
post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
assert len(post) == len(pre) + len(payload)
indep = pre.replace(ANCHOR, payload + ANCHOR)
assert indep == post
print('POST slice check: OK; independent replace(anchor, INS+anchor) == POST')
open(os.path.join(HERE, 'appH-microscopic-proofs-spliced-r2.tex'), 'wb').write(post)
open(os.path.join(HERE, 'payload_r2.crlf.tex'), 'wb').write(payload)
print('wrote spliced copy and CRLF payload')
