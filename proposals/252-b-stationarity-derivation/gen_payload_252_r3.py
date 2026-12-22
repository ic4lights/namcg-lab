#!/usr/bin/env python3
"""Item 252 generator, round 3: three edits to chapters/appH-microscopic-proofs.tex.

  E1 (insertion)  payload_src_r2.tex spliced immediately before the unique anchor line of the paragraph on
                  the interface-deformed cone operator (canonical kit splice_before).
  E2 (correction) replace_once of the unique L3087 sentence pair of the Schwinger--Dyson insertion paragraph
                  (replace_old_r2.tex -> replace_new_r2.tex; kit replace_once).

  N1 (qualifier)  replace_once of the unique PRE L2254 line `Schwinger--Dyson insertion, pairing the response`+CRLF
                  (replace_old_n1_r3.tex -> replace_new_n1_r3.tex, three CRLF lines; gatekeeper review-r2 snippet).

E1 and E2 bytes are read from the round-2 files and are byte-identical to round 2 (sha1-pinned here).
POST is recomputed independently by slicing PRE at all three offsets, and all 6 edit orders are checked to commute.
Run from the repository root:

    python proposals/252-b-stationarity-derivation/gen_payload_252_r3.py
"""
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

DIR = 'proposals/252-b-stationarity-derivation/'
PRE_SHA1 = 'fc20cb3a9474460171788328fc63ee75102df0d5'
PRE_LEN = 1403744
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
print('PRE   sha1 %s  %d B' % (pk.sha1(pre), len(pre)))
labels = pk.chapter_labels()

# ------------------------------------------------------------------ E1 payload
src = open(DIR + 'payload_src_r2.tex', 'rb').read()
assert pk.sha1(src) == 'aaa025cf9cc8b395094ec3c88be7e4d87f532940', 'E1 source drifted from r2'
assert b'\r' not in src, 'payload source must be LF'
payload = pk.to_crlf_payload(src)
cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME\r\nCONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', labels=labels)
print('[E1] kit guards')
pk.check_payload(payload, cfg)

# ------------------------------------------------------------------ E2 replacement
def one_line(path):
    b = open(DIR + path, 'rb').read()
    assert b'\r' not in b and b.endswith(b'\n') and b.count(b'\n') == 1, path
    return b[:-1]

old = one_line('replace_old_r2.tex')
new = one_line('replace_new_r2.tex')
# kit guards on the replacement text (one appH-style physical line; CRLF appended only so that the
# line-ending guards and their controls have a line to act on). No \paragraph start, no closer: the
# surrounding paragraph keeps its own scope sentence.
cfg2 = pk.GuardConfig(start=None, closer=None, closer_token=None, labels=labels)
print('[E2] kit guards')
pk.check_payload(new + b'\r\n', cfg2)

# ------------------------------------------------------------------ extra guards with positive controls
# (a) backslash survival (item-144 lesson): command multiset of source == of bytes spliced, both edits
NEED1 = [b'\\operatorname{Tr}', b'\\varepsilon', b'\\tilde P_n', b'\\Pi_c', b'\\Pi_b', b'\\lambda',
         b'\\mathbb I', b'\\LUV', b'\\tfrac', b'\\partial_n^2', b'\\ref{ass:EE}', b'\\rho_D', b'\\delta S_D',
         b"R\\'enyi", b'\\Theta']
NEED2 = [b'\\operatorname{Tr}', b'\\rho_D^n', b'\\tfrac12', b'\\partial_\\varepsilon\\ln Z_1', b'\\delta S_D',
         b'B\\,G_1PG_1']


def survival(p, need):
    return [t for t in need if t not in p]


for tag, p, s_, need in (('E1', payload, src, NEED1), ('E2', new, new, NEED2)):
    assert survival(p, need) == [], (tag, survival(p, need))
    assert pk.escape_survival(s_, p) == {}, (tag, pk.escape_survival(s_, p))
    bad = p.replace(b'\\rho', b'\rho')
    assert survival(bad, need) != [] and pk.escape_survival(s_, bad) != {}, tag + ' backslash control dead'
    print('CTRL backslash-survival %s FIRED (\\rho -> CR+ho corruption detected)' % tag)

# (b) F1b: in E1 the recorded hyperplane/criterion/family is attributed to the class as written AND is
#     declared not to be a condition on delta S_D
i = payload.index(b'The hyperplane')
win = payload[i:i + 700]
REQ = [b'class as written', b'not normalised as a replica of', b'they are not conditions on \\(\\delta S_D\\)']
assert all(r in win for r in REQ), 'F1b attribution missing'
for r in REQ:
    ctrl = payload[:i] + win.replace(r, b'X') + payload[i + 700:]
    assert not all(x in ctrl[i:i + 700] for x in REQ), 'F1b control dead for %r' % r
print('CTRL F1b attribution guard FIRED (3 mutations)')

# (c)-(e) F2/F3/F4 wording guards; each control mutates the payload back to the r1 wording and must fail
F2 = b'every proper support at the tip spanned by sites of the\r\nchain is coupled to its complement'
F3_BAD = b'the same follows from the modular flow being the rotation'
F3_OK = b'the same follows wherever the modular flow is the rotation'
F4a = b'provided the continuation in \\(n\\) of the paragraph on the replica insertion identity'
F4b = b'the continuation in \\(n\\) of the paragraph on the replica insertion\r\nidentity, and,'


def g_f2(p):
    return p.count(F2) == 1


def g_f3(p):
    return p.count(F3_OK) == 1 and p.count(F3_BAD) == 0


def g_f4(p):
    return p.count(F4a) == 1 and p.count(F4b) == 1 and b'exactly, whatever the dependence' not in p


assert g_f2(payload) and g_f3(payload) and g_f4(payload)
assert not g_f2(payload.replace(b' spanned by sites of the\r\nchain', b''))
print('CTRL F2 site-support guard FIRED')
assert not g_f3(payload.replace(F3_OK, F3_BAD))
print('CTRL F3 conditional-flow guard FIRED')
assert not g_f4(payload.replace(F4b, b'and,'))
assert not g_f4(payload.replace(b'exactly, provided', b'exactly, whatever the dependence, provided'))
print('CTRL F4 continuation-premise guard FIRED (2 mutations)')

# (f) F1a: the artefact reading is gone from POST, the qualifier is present, neighbours untouched
ART = b'a linearised block equation together with a contact term at the tip'
assert pre.count(ART) == 1

# ------------------------------------------------------------------ splices (kit) and independent POST
j = pre.index(ANCHOR)
k = pre.index(old)
assert pre.count(old) == 1 and pre.count(ANCHOR) == 1 and j < k
print('ANCHOR E1 unique at PRE line %d' % pk.line_of(pre, j))
print('OLD    E2 unique at PRE line %d (count %d)' % (pk.line_of(pre, k), pre.count(old)))

mid = pk.splice_before(pre, ANCHOR, payload)
post = pk.replace_once(mid, old, new)
post_alt = pk.splice_before(pk.replace_once(pre, old, new), ANCHOR, payload)
post_ind = pre[:j] + payload + pre[j:k] + new + pre[k + len(old):]
assert post == post_alt == post_ind, 'POST disagreement'
assert len(post) == len(pre) + len(payload) + len(new) - len(old)
def g_f1a(p):
    return p.count(ART) == 0 and p.count(new) == 1 and p.count(old) == 0


assert g_f1a(post) and not g_f1a(post.replace(new, old))
q = post.index(new)
assert post[q - 60:q].endswith(b'vanishes only on the codimension-one hyperplane ')
assert post[q + len(new):q + len(new) + 32] == b' These statements are for finite'
print('CTRL F1a artefact-removal guard FIRED')
print('POST independent slice == kit splice/replace (both orders): True')

print('INS   sha1 %s  %d B  %d CRLF' % (pk.sha1(payload), len(payload), payload.count(b'\r\n')))
print('OLD   sha1 %s  %d B' % (pk.sha1(old), len(old)))
print('NEW   sha1 %s  %d B  (delta %+d B)' % (pk.sha1(new), len(new), len(new) - len(old)))
print('POST  sha1 %s  %d B  (= PRE + INS + NEW - OLD: %s)' % (
    pk.sha1(post), len(post), len(post) == len(pre) + len(payload) + len(new) - len(old)))
print('POST E1 payload lines %d-%d, anchor moves to %d' % (
    pk.line_of(post, j), pk.line_of(post, j + len(payload)) - 1, pk.line_of(post, j + len(payload))))
print('POST E2 corrected line %d (PRE line %d)' % (pk.line_of(post, q), pk.line_of(pre, k)))
assert pk.line_of(post, q) == pk.line_of(pre, k) + payload.count(b'\r\n')


# ================================================================== round 3: N1 (third edit)
assert pk.sha1(payload) == 'bfe536d2c45b7df3f1730f864162690f22a21664', 'E1 bytes differ from r2'
assert pk.sha1(old) == '52dc2a194d54fc888c4cfc7da7fddf506bf6a9f7' and pk.sha1(new) == '2eff445623a43aa0edfd0f11389e2784b0be2db4', 'E2 bytes differ from r2'
assert pk.sha1(post) == 'b8cb58d9611f27dad9e7e7f7bd95c41a0bec1fae', 'post-E1/E2 file differs from r2 POST'
print('E1/E2 byte-identical to r2 (INS, OLD, NEW and r2 POST sha1 pinned): True')

o1 = open(DIR + 'replace_old_n1_r3.tex', 'rb').read()
n1src = open(DIR + 'replace_new_n1_r3.tex', 'rb').read()
assert b'\r' not in o1 and b'\r' not in n1src
assert o1.count(b'\n') == 1 and n1src.count(b'\n') == 3 and n1src.endswith(b'\n')
old1 = o1.replace(b'\n', b'\r\n')
new1 = n1src.replace(b'\n', b'\r\n')
assert old1 == b'Schwinger--Dyson insertion, pairing the response\r\n'
assert new1.count(b'\r\n') == 3 and new1.count(b'\n') == 3 and new1.endswith(b'\r\n')
assert new1.startswith(b'Schwinger--Dyson insertion below,') and new1.endswith(b'pairing the response\r\n')

print('[N1] kit guards')
cfg3 = pk.GuardConfig(start=None, closer=None, closer_token=None, labels=labels)
pk.check_payload(new1, cfg3)

# count-1 assertion of the N1 line in PRE and in the post-E1/E2 file, with a mutation control
def n1_unique(b):
    return b.count(old1) == 1
assert n1_unique(pre) and n1_unique(post), 'N1 line not unique'
assert not n1_unique(post + old1), 'N1 uniqueness control dead (duplicate)'
assert not n1_unique(post.replace(old1, b'Schwinger--Dyson insertion; pairing the response\r\n')), 'N1 control dead (absent)'
print('CTRL N1 count-1 guard FIRED (duplicate and absent mutations)')
# the occurrence must be the L2254 one: preceded by the item-246 sentence start, followed by the response display line
k1 = pre.index(old1)
assert pre[k1 - 80:k1].endswith(b'\r\n\r\nIn the Gaussian conical-contact class of the paragraph on the\r\n')
assert pre[k1 + len(old1):].startswith(b'\\(\\partial_\\varepsilon S_D=\\operatorname{Tr}(G_1BG_1P)-\\tfrac12\\operatorname{Tr}(G_1B)\\)\r\n')
print('OLD    N1 unique at PRE line %d (count %d in PRE, %d in post-E1/E2)' % (pk.line_of(pre, k1), pre.count(old1), post.count(old1)))
assert k1 < j < k

# backslash survival for N1
NEED3 = [b'\\operatorname{Tr}', b'\\rho_D^n', b'\\(', b'\\)']
assert survival(new1, NEED3) == [] and pk.escape_survival(n1src, new1) == {}
bad = new1.replace(b'\\rho', b'\rho')
assert survival(bad, NEED3) != [] and pk.escape_survival(n1src, bad) != {}, 'N1 backslash control dead'
print('CTRL backslash-survival N1 FIRED (\\rho -> CR+ho corruption detected)')

# content guard: the qualifier and both 'below' pointers present; mutation back to the PRE line must fail
QUAL = [b'not normalised as a replica', b'insertion below,', b'conical-contact\r\nclass below)']
def g_n1(p):
    return p.count(new1) == 1 and all(p.count(qq) >= 1 for qq in QUAL) and p.count(old1) == 0
# 'below' direction: both referenced paragraphs follow the N1 line in POST
post3 = pk.replace_once(post, old1, new1)
assert g_n1(post3) and not g_n1(post3.replace(new1, old1))
q1 = post3.index(new1)
sdp = post3.index(b'\\paragraph{Schwinger--Dyson insertion, measure Jacobians')
nrm = post3.index(b'\\paragraph{Normalisation of the conical-contact class')
assert q1 < nrm < sdp, 'a "below" pointer points upward'
print('CTRL N1 qualifier guard FIRED; "below" targets at POST lines %d (normalisation) and %d (SD) after N1 line %d'
      % (pk.line_of(post3, nrm), pk.line_of(post3, sdp), pk.line_of(post3, q1)))

# independent POST by slicing PRE at three offsets, and all 6 orders of the three edits
post_ind3 = pre[:k1] + new1 + pre[k1 + len(old1):j] + payload + pre[j:k] + new + pre[k + len(old):]
import itertools
ops = {'E1': lambda b: pk.splice_before(b, ANCHOR, payload),
       'E2': lambda b: pk.replace_once(b, old, new),
       'N1': lambda b: pk.replace_once(b, old1, new1)}
outs = set()
for perm in itertools.permutations(ops):
    b = pre
    for name in perm:
        b = ops[name](b)
    outs.add(b)
assert outs == {post_ind3} and post3 == post_ind3, 'edits do not commute / POST disagreement'
assert len(post3) == len(pre) + len(payload) + len(new) - len(old) + len(new1) - len(old1)
assert post3.count(b'\r\n') == post3.count(b'\n') and b'\r' not in post3.replace(b'\r\n', b'')
print('POST independent 3-offset slice == kit edits in all 6 orders: True')
print('OLD1  sha1 %s  %d B' % (pk.sha1(old1), len(old1)))
print('NEW1  sha1 %s  %d B  %d CRLF  (delta %+d B, +2 lines)' % (pk.sha1(new1), len(new1), new1.count(b'\r\n'), len(new1) - len(old1)))
print('POST3 sha1 %s  %d B  (= PRE + INS + NEW - OLD + NEW1 - OLD1: %s)' % (
    pk.sha1(post3), len(post3), len(post3) == len(pre) + len(payload) + len(new) - len(old) + len(new1) - len(old1)))
print('POST3 N1 lines %d-%d; E1 payload lines %d-%d; E2 corrected line %d' % (
    pk.line_of(post3, q1), pk.line_of(post3, q1 + len(new1)) - 1, pk.line_of(post3, post3.index(payload)),
    pk.line_of(post3, post3.index(payload) + len(payload)) - 1, pk.line_of(post3, post3.index(new))))
open(DIR + 'appH-spliced-r3.tex', 'wb').write(post3)
print('GEN OK')
