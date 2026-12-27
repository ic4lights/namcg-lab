#!/usr/bin/env python3
"""Package 287 r3 payload generator. Run from the repository root:
    python proposals/287-b-kref-normal-boundary/make_payload_r3.py
Pins PRE (appH). CRLF conversion, kit guards with positive controls, backslash-survival and single-status-phrase
guards (each with its own positive control), a guard that the payload does not use the phrase 'preceding paragraph'
for anything but the item-199 paragraph it follows (checked by position), splice before the 'Replica insertion
identity' paragraph, i.e. directly after the paragraph 'Boundary terms of the reference modular Hamiltonian and the
vacua of neighbouring backgrounds', spliced copy and CRLF payload in this folder.
r2: pins review-r1.md (sha1) and payload_src_r1.tex, asserts that each gatekeeper snippet A-D (new text) occurs in
payload_src_r2.tex exactly once modulo whitespace and its old text not at all, and that r2 equals r1 with exactly the
replacements A-D and the optional Q1 wording, modulo whitespace; each assert has its own positive control.
r3: additionally pins review-r2.md (sha1) and payload_src_r2.tex, and asserts that r3 equals r2 with exactly snippet E
of review-r2.md applied once, modulo whitespace, that the old text of E is gone, and that every paragraph other than
paragraph 4 is byte-identical to r2; each assert has its own positive control. All r2 guards and controls are kept.
"""
import os
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk
sys.path.insert(0, 'proposals/287-b-kref-normal-boundary')
import build_src_r2 as bs
import build_src_r3 as bs3

HERE = 'proposals/287-b-kref-normal-boundary'
PRE_PATH = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = '3aa45e0ba8ae645d9308567a0eee02d87d2afe94'
PRE_LEN = 1607401
ANCHOR = b'\\paragraph{Replica insertion identity (conditional; not closure).}\r\n'
PREV_TITLE = (b'\\paragraph{Boundary terms of the reference modular Hamiltonian and the vacua of neighbouring '
              b'backgrounds (derivation within the class; bounded obstruction; not closure).}\r\n')
CLOSER = b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n'

pre = pk.read(PRE_PATH, sha1=PRE_SHA1, length=PRE_LEN)
assert pre.count(ANCHOR) == 1, 'anchor not unique'
assert pre.count(PREV_TITLE) == 1, 'item-199 paragraph title not unique'
i_anchor = pre.index(ANCHOR)
i_prev = pre.index(PREV_TITLE)
between = pre[i_prev:i_anchor]
assert between.count(b'\\paragraph{') == 1, 'a paragraph sits between the item-199 paragraph and the anchor'
print('anchor follows the item-199 paragraph directly: OK')

src_b = open(os.path.join(HERE, 'payload_src_r3.tex'), 'rb').read()

# ---- r2: snippet guards (review-r1.md pinned inside bs.snippets) ----
REVIEW_SHA1 = 'f88babab47694b121edd6864856e55d613a59d18'
assert bs.REVIEW_SHA1 == REVIEW_SHA1
print('review-r1.md pinned: %s' % pk.sha1(open(os.path.join(HERE, 'review-r1.md'), 'rb').read()))
norm = lambda s: ' '.join(s.split())
sn = bs.snippets()
src1 = bs.pinned(os.path.join(HERE, 'payload_src_r1.tex'), bs.SRC1_SHA1, bs.SRC1_LEN).decode('ascii')
src2 = src_b.decode('ascii')
REPS = [sn['A'], sn['B'], sn['C'], sn['D'], (bs.Q1_OLD, bs.Q1_NEW)]
E_OLD, E_NEW = bs3.snippet_e()


def snippet_ok(text):
    t = norm(text)
    return all(t.count(norm(new)) == 1 and norm(old) not in t for old, new in REPS)


def only_reps(text):
    e = norm(src1)
    for old, new in REPS + [(E_OLD, E_NEW)]:
        if e.count(norm(old)) != 1:
            return False
        e = e.replace(norm(old), norm(new))
    return norm(text) == e


for k in 'ABCD':
    print('snippet %s verbatim mod whitespace: %s' % (k, norm(src2).count(norm(sn[k][1])) == 1
                                                     and norm(sn[k][0]) not in norm(src2)))
print('optional Q1 wording applied: %s' % (norm(src2).count(norm(bs.Q1_NEW)) == 1))
assert snippet_ok(src2)
print('r3 = r1 + {A,B,C,D,Q1,E} mod whitespace: %s' % only_reps(src2))
assert only_reps(src2)
ctrl = src2.replace('transformations of', 'rotations of', 1)
fired = not snippet_ok(ctrl)
print('CTRL-%s snippet-verbatim' % ('FIRED' if fired else 'DEAD'))
assert fired
ctrl = src2.replace('four matrix coordinates', 'five matrix coordinates', 1)
fired = snippet_ok(ctrl) and not only_reps(ctrl)
print('CTRL-%s nothing-else-changed' % ('FIRED' if fired else 'DEAD'))
assert fired

# ---- r3: snippet E guards (review-r2.md pinned) ----
REVIEW2_SHA1 = '03a3d6fbd2f7815e172c82e3e9f19e5a88cd0014'
assert bs3.REVIEW2_SHA1 == REVIEW2_SHA1
print('review-r2.md pinned: %s' % pk.sha1(open(os.path.join(HERE, 'review-r2.md'), 'rb').read()))
srcr2 = bs.pinned(os.path.join(HERE, 'payload_src_r2.tex'), bs3.SRC2_SHA1, bs3.SRC2_LEN).decode('ascii')


def e_only(text):
    a = norm(srcr2)
    if a.count(norm(E_OLD)) != 1:
        return False
    t = norm(text)
    return t == a.replace(norm(E_OLD), norm(E_NEW)) and t.count(norm(E_NEW)) == 1 and norm(E_OLD) not in t


def others_identical(text):
    b2, b3 = srcr2.split('\n\n'), text.split('\n\n')
    return len(b2) == len(b3) and all(x == y for i, (x, y) in enumerate(zip(b2, b3)) if i != bs3.PARA)


print('r3 = r2 + snippet E (exactly once) mod whitespace: %s' % e_only(src2))
assert e_only(src2)
print('paragraphs other than paragraph 4 byte-identical to r2: %s' % others_identical(src2))
assert others_identical(src2)
ctrl = src2.replace('transformations of \\(\\mathrm O(4)\\)', 'rotations', 1)
assert ctrl != src2
fired = not e_only(ctrl)
print('CTRL-%s snippet-E-applied' % ('FIRED' if fired else 'DEAD'))
assert fired
ctrl = src2.replace('pointwise in the value', 'pointwise at the value', 1)
assert ctrl != src2
fired = not e_only(ctrl)
print('CTRL-%s r3-only-E' % ('FIRED' if fired else 'DEAD'))
assert fired
ctrl = src2.replace('\\emph{Normal-dependent densities.} An', '\\emph{Normal-dependent densities.}\nAn', 1)
assert ctrl != src2 and e_only(ctrl)
fired = not others_identical(ctrl)
print('CTRL-%s rewrap-paragraph-4-only' % ('FIRED' if fired else 'DEAD'))
assert fired
payload = pk.to_crlf_payload(src_b)
if not payload.endswith(b'\r\n\r\n'):
    payload = payload + b'\r\n'
# Snippet C (verbatim from review-r1.md) carries one inline formula of 92 bytes, above the kit default of 90.
# The snippet is kept verbatim; the limit is raised to exactly 92 for this payload (the kit's long-inline control is
# built from cfg.max_inline and still fires), and the compile certificate's Overfull \hbox scan (> 2pt) is the
# binding right-margin test.
LONGEST = max(len(m) for m in re.findall(rb'\\\((.*?)\\\)', src_b, re.S))
print('longest inline math body: %d bytes' % LONGEST)
assert LONGEST == 92
cfg = pk.GuardConfig(closer=CLOSER, closer_token=b'Problem~B remains open', max_inline=92)
pk.check_payload(payload, cfg)

diff = pk.escape_survival(src_b, payload)
print('backslash-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
ctrl = payload.replace(b'\\rho', b'\rho', 1)
assert ctrl != payload
fired = bool(pk.escape_survival(src_b, ctrl))
print('CTRL-%s backslash-survival' % ('FIRED' if fired else 'DEAD'))
assert fired

STATUS = rb'\b(CLOSED|DERIVED|CRITICAL PATH|OPTIONAL|PROGRAMME CONDITIONAL)\b'
hits = re.findall(STATUS, payload)
print('status-vocabulary: %s' % hits)
assert hits == [b'PROGRAMME CONDITIONAL'] and payload.endswith(CLOSER)
ctrl = pk._inject(payload, b' DERIVED ')
fired = re.findall(STATUS, ctrl) != [b'PROGRAMME CONDITIONAL']
print('CTRL-%s status-vocabulary' % ('FIRED' if fired else 'DEAD'))
assert fired

# 'preceding two/three paragraphs' would miscount after the splice: only 'the preceding paragraph' is allowed
PREC = rb'preceding\s+(two|three|four)\s+paragraphs'
print('preceding-count guard: %s' % (re.findall(PREC, payload) or 'CLEAN'))
assert not re.search(PREC, payload)
ctrl = pk._inject(payload, b' the preceding two paragraphs ')
fired = bool(re.search(PREC, ctrl))
print('CTRL-%s preceding-count' % ('FIRED' if fired else 'DEAD'))
assert fired

# the paragraph after the splice must not refer back with 'preceding paragraph' (it would now point at the payload)
after = pre[i_anchor:i_anchor + 6000]
nxt = after.find(b'\\paragraph{', 10)
first_after = after[:nxt if nxt > 0 else len(after)]
print('next paragraph refers to "preceding paragraph": %s' % (b'preceding paragraph' in first_after))
assert b'preceding paragraph' not in first_after

post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)
i = pre.index(ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
assert pre[i - 4:i] == b'\r\n\r\n'
print('POST slice check: OK')
open(os.path.join(HERE, 'appH-microscopic-proofs-spliced-r3.tex'), 'wb').write(post)
open(os.path.join(HERE, 'payload_r3.crlf.tex'), 'wb').write(payload)
print('wrote spliced copy and CRLF payload')
