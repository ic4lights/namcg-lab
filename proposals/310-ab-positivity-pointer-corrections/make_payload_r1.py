#!/usr/bin/env python3
"""Package 310 r1: two pointer-only in-line edits of chapters/appH-microscopic-proofs.tex.
E1 (review 306-r1 F3): append a pointer to the Problem B scope sentence of the paragraph on the conjugate of the
    half-space state ("... it is not inherited from a reflection of the matrix integral, by the statement on the
    matrix algebra").
E2 (consistency): one sentence after the item-218 pointer in the free/Poisson lemma of Problem A.
Run from the repository root:  python proposals/310-ab-positivity-pointer-corrections/make_payload_r1.py
Writes only inside proposals/310-ab-positivity-pointer-corrections/."""
import os, re, sys
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/310-ab-positivity-pointer-corrections'
PRE_SHA1, PRE_LEN = 'cce7586ee4d57aabb47937097453e931017d7786', 1763474
pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
print('PRE re-hash: OK (%s / %d)' % (PRE_SHA1, PRE_LEN))

E1_OLD = (rb'and it is not inherited from a reflection of the matrix integral, by the statement on the matrix algebra.'
          rb' The statement on the matrix algebra is for maps acting affinely')
E1_ADD = (rb', except at the constant block, where for a scalar component the paragraph on a reflection of the'
          rb' Gaussian fluctuation measure in Section~\ref{sec:status-A} gives the positivity of the whole Gaussian'
          rb' measure under a reflection of the fluctuations built from the matrices; for maps that are not algebra'
          rb' maps, that paragraph records that no affine map of the chart that leaves the Gaussian part of the weight'
          rb' invariant, also when composed with conjugation and an orthogonal map of the component index, is both a'
          rb' reflection positive pairing of a half-space and a symmetry of the quartic term')
E1_NEW = E1_OLD.replace(rb'matrix algebra. The statement', rb'matrix algebra' + E1_ADD + rb'. The statement', 1)
assert E1_NEW != E1_OLD and len(E1_NEW) == len(E1_OLD) + len(E1_ADD)

E2_OLD = (b'Killing flow; the diamond antecedent of the lemma on \\(H_D\\) therefore\r\n'
          b'fails in that class.\r\nMutual information follows')
E2_ADD = (b'In the same class, the reconstruction of the free field from the\r\n'
          b'Euclidean Gaussian measure, one of those inputs, follows from the\r\n'
          b'matrix measure through a reflection of the fluctuations built from the\r\n'
          b'coordinate matrices, as recorded in the paragraph on a reflection of\r\n'
          b'the Gaussian fluctuation measure below; the equality of the time-zero\r\n'
          b'and wedge algebras remains an input.\r\n')
E2_NEW = E2_OLD.replace(b'Mutual information follows', E2_ADD + b'Mutual information follows', 1)
assert len(E2_NEW) == len(E2_OLD) + len(E2_ADD)

# item-219 paragraph must exist exactly once, in sec:status-A, and before sec:status-B
T219 = b'\\paragraph{A reflection of the Gaussian fluctuation measure built from the coordinate matrices at the constant block'
iA, iB = pre.index(b'\\label{sec:status-A}'), pre.index(b'\\label{sec:status-B}')
assert pre.count(T219) == 1 and iA < pre.index(T219) < iB
print('item-219 paragraph: unique, inside sec:status-A: OK')
assert pre.index(E2_OLD) < pre.index(T219), 'E2 says "below"'
assert iB < pre.index(E1_OLD), 'E1 lies in sec:status-B'
print('E2 precedes item-219 paragraph ("below"): OK; E1 lies in sec:status-B: OK')

post = pre
for name, old, new in (('E1', E1_OLD, E1_NEW), ('E2', E2_OLD, E2_NEW)):
    print('%s old occurrences in current text: %d' % (name, post.count(old)))
    post = pk.replace_once(post, old, new)
    print('%s replaced exactly once (+%d B)' % (name, len(new) - len(old)))
assert len(post) == PRE_LEN + len(E1_ADD) + len(E2_ADD)

# independent POST by slicing
i1, i2 = pre.index(E1_OLD), pre.index(E2_OLD)
k1 = i1 + E1_OLD.index(b'. The statement')
k2 = i2 + E2_OLD.index(b'Mutual information follows')
assert k2 < k1
alt = pre[:k2] + E2_ADD + pre[k2:k1] + E1_ADD + pre[k1:]
print('POST recomputed by slicing equal: %s' % (alt == post)); assert alt == post

# guards on the full new lines (each edit extended to line boundaries, CRLF-terminated)
def full_lines(data, frag):
    i = data.index(frag); s = data.rfind(b'\r\n', 0, i) + 2; e = data.index(b'\r\n', i + len(frag)) + 2
    return data[s:e]
CITES = {b'OsterwalderSchrader1973', b'OsterwalderSchrader1975', b'BisognanoWichmann1976', b'HislopLongo1982'}
bib = open('bib/namcg.bib', 'rb').read()
for k in CITES:
    assert re.search(rb'@\w+\{' + k + rb',', bib), k
for name, frag in (('E1', E1_ADD), ('E2', E2_ADD)):
    block = full_lines(post, frag) if name == 'E1' else E2_ADD
    cfg = pk.GuardConfig(start=None, closer=None, closer_token=None, cite_keys=CITES,
                         allow_inline_split=False)
    print('--- kit guards on %s new text (%d B)' % (name, len(block)))
    pk.check_payload(block, cfg)
    diff = pk.escape_survival(frag, block if name == 'E2' else frag)
    print('%s escape-survival: %s' % (name, 'CLEAN' if not diff else diff)); assert not diff

# backslash survival: every backslash-command of the PRE survives, and the new ones are exactly as intended
from collections import Counter
rx = rb'\\[A-Za-z]+'
d = Counter(re.findall(rx, post)); d.subtract(Counter(re.findall(rx, pre)))
d = {k: v for k, v in d.items() if v}
EXPECT = {b'\\ref': 1}
print('backslash-command delta PRE->POST: %s' % {k.decode(): v for k, v in d.items()})
assert d == EXPECT
for k, v in EXPECT.items():
    assert E1_ADD.count(k) + E2_ADD.count(k) == v
eaten = post.replace(b'Section~\\ref{sec:status-A} gives', b'Section~\x0def{sec:status-A} gives', 1)
dd = Counter(re.findall(rx, eaten)); dd.subtract(Counter(re.findall(rx, pre)))
fired = {k: v for k, v in dd.items() if v} != EXPECT
print('CTRL-%s backslash-survival (\\ref eaten to CR)' % ('FIRED' if fired else 'DEAD')); assert fired
for k in (rb'\ref{sec:status-A}',):
    assert post.count(k) == pre.count(k) + 1
print('labels referenced: sec:status-A present: %s' % (b'sec:status-A' in pk.chapter_labels()))

# CRLF: whole POST line endings
def crlf_ok(b):
    return not re.search(rb'(?<!\r)\n', b) and not re.search(rb'\r(?!\n)', b)
assert crlf_ok(pre) and crlf_ok(post)
print('CRLF: PRE and POST have no bare LF / bare CR; CRLF count PRE %d POST %d (+%d)' % (
    pre.count(b'\r\n'), post.count(b'\r\n'), post.count(b'\r\n') - pre.count(b'\r\n')))
assert post.count(b'\r\n') - pre.count(b'\r\n') == E2_ADD.count(b'\r\n') == 6
assert not crlf_ok(post.replace(b'\r\n', b'\n', 1)); print('CTRL-FIRED CRLF (one bare LF injected)')

# no Status/Priority/Completion line changes; no label wording in the new text
LAB = rb'(?m)^.*(?:Status:|Priority:|Completion:|CRITICAL PATH|PROGRAMME CONDITIONAL|OPEN\b).*$'
def label_lines(b):
    return re.findall(LAB, b)
def strip_ins(b):
    return b.replace(E1_ADD, b'', 1).replace(E2_ADD, b'', 1)
SPC = rb'(?m)^.*(?:Status:|Priority:|Completion:).*$'
assert re.findall(SPC, pre) == re.findall(SPC, post)
print('guard Status:/Priority:/Completion: lines byte-identical PRE vs POST (%d lines)' % len(re.findall(SPC, pre)))
assert strip_ins(post) == pre and label_lines(pre) == label_lines(strip_ins(post))
print('guard POST minus the two insertions == PRE; label-bearing lines unchanged (%d lines)' % len(label_lines(pre)))
ctrl = post.replace(b'Status: OPEN. Priority: CRITICAL PATH', b'Status: OPEN. Priority: HIGH', 1)
assert ctrl != post and re.findall(SPC, pre) != re.findall(SPC, ctrl); print('CTRL-FIRED status-line change')
ctrl2 = post.replace(E1_ADD, E1_ADD + b'; Problem~B is PROGRAMME CONDITIONAL', 1)
assert label_lines(pre) != label_lines(strip_ins(ctrl2)); print('CTRL-FIRED label wording added on an edited line')
NOLAB = rb'CRITICAL PATH|PROGRAMME CONDITIONAL|\bDERIVED\b|\bclosed\b|\bOPEN\b'
for frag in (E1_ADD, E2_ADD):
    assert not re.search(NOLAB, frag)
print('guard no-label-wording in new text: CLEAN')

# own scope guard on the new text
MUST = [(E1_ADD, rb'except at the constant block'), (E1_ADD, rb'for a scalar component'),
        (E1_ADD, rb'leaves the Gaussian part of the weight invariant'), (E1_ADD, rb'is both a reflection positive pairing'),
        (E2_ADD, b'the equality of the time-zero\r\nand wedge algebras remains an input'), (E2_ADD, b'In the same class')]
MUSTNOT = [b'interacting measure is reflection positive', b'derives Assumption', b'Assumption~\\ref{ass:dictionary}',
           b'symmetry of the matrix integral', b'closes', b'beyond the Gaussian order the reconstruction follows']
def scope_ok(e1, e2):
    t = {id(E1_ADD): e1, id(E2_ADD): e2}
    return all(t[id(f)].count(m) == 1 for f, m in MUST) and not any(m in e1 + e2 for m in MUSTNOT)
assert scope_ok(E1_ADD, E2_ADD); print('guard scope-content: CLEAN (%d required, %d forbidden)' % (len(MUST), len(MUSTNOT)))
for f, m in MUST:
    e1 = E1_ADD.replace(m, b'XX', 1) if f is E1_ADD else E1_ADD
    e2 = E2_ADD.replace(m, b'XX', 1) if f is E2_ADD else E2_ADD
    assert not scope_ok(e1, e2)
print('CTRL-FIRED scope-content required x%d' % len(MUST))
for m in MUSTNOT:
    assert not scope_ok(E1_ADD + m, E2_ADD)
print('CTRL-FIRED scope-content forbidden x%d' % len(MUSTNOT))

open(os.path.join(D, 'appH-microscopic-proofs-spliced-r1.tex'), 'wb').write(post)
open(os.path.join(D, 'edit_E1_add_r1.tex'), 'wb').write(E1_ADD)
open(os.path.join(D, 'edit_E2_add_r1.tex'), 'wb').write(E2_ADD)
print('E1 INS sha1 %s  %d B' % (pk.sha1(E1_ADD), len(E1_ADD)))
print('E2 INS sha1 %s  %d B' % (pk.sha1(E2_ADD), len(E2_ADD)))
print('E1 line PRE %d, E2 lines PRE %d-%d (insert after line %d)' % (
    pk.line_of(pre, i1), pk.line_of(pre, i2), pk.line_of(pre, i2) + 2, pk.line_of(pre, k2) - 1))
print('PRE   sha1 %s  %d B' % (pk.sha1(pre), len(pre)))
print('POST  sha1 %s  %d B' % (pk.sha1(post), len(post)))
