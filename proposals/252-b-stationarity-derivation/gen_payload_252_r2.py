#!/usr/bin/env python3
"""Item 252 generator, round 2: two edits to chapters/appH-microscopic-proofs.tex.

  E1 (insertion)  payload_src_r2.tex spliced immediately before the unique anchor line of the paragraph on
                  the interface-deformed cone operator (canonical kit splice_before).
  E2 (correction) replace_once of the unique L3087 sentence pair of the Schwinger--Dyson insertion paragraph
                  (replace_old_r2.tex -> replace_new_r2.tex; kit replace_once).

POST is recomputed independently by slicing PRE at both offsets, and the two edits are checked to commute.
Run from the repository root:

    python proposals/252-b-stationarity-derivation/gen_payload_252_r2.py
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
open(DIR + 'appH-spliced-r2.tex', 'wb').write(post)
open(DIR + 'payload_r2_crlf.tex', 'wb').write(payload)
print('GEN OK')
