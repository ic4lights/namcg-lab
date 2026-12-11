# -*- coding: utf-8 -*-
"""Generator for proposal 191 round 1 (insert-only paragraph before "Missing step.").

Copy-and-edit of make190_r1.py.  Pins the PRE bytes of
chapters/appH-microscopic-proofs.tex (sha1 a003755ca56f31bee5e49fb0fc8678d1def67197,
1,162,614 B -- the item-190 POST), loads the r1 payload source, runs the shared
hygiene guards with their positive controls, splices the payload before the unique
two-line "Missing step." anchor, and writes the spliced file and the splice report
into this proposal folder.  Nothing outside this folder is written.

The payload is a NEW paragraph recording the bounded negative on the physical
selection of the rank-4 complex structure (item 191): the recorded matrix data
(the quadratic form S_2, the Hessian, the charge, the prescription and the trace)
acts on the H factor of H (x) K while the candidate family Y(1 x V)Y* acts on the
K factor, so no functional of the recorded data separates the members; the
modular comparison is likewise member-blind; and a matrix-integral weight is not
definable because the transferred trace diverges.  It edits no existing sentence
and restates appH L1374 (the recorded invariance of S_2) as a citation, not as a
re-derivation.

Guards (each with an injected control proving it fires; DEAD must be 0):
  * kit selftest first;
  * PRE pin (sha1 + length) asserted before the splice;
  * escape-survival backslash-multiset check on the new payload bytes (item 144);
  * kit payload guards + positive controls;
  * content pins present exactly once, with mutation controls;
  * negative pins: no closure language, no minted macro, no new label, no cite;
  * canonical splice with POST = PRE + payload byte accounting;
  * anchor uniqueness before and after the splice;
  * blank-line-join control;
  * idempotence;
  * output content pin: the written spliced file matches the computed POST;
  * both payload forms recorded (LF source pin and CRLF-normalised INS pin).
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

# the kit self-test runs before any guard is relied on (dispatch requirement)
pk.selftest()


REL = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = 'a003755ca56f31bee5e49fb0fc8678d1def67197'
PRE_LEN = 1162614

# unique two-line anchor: the single-line heading occurs 9 times, this occurs once
ANCHOR = ('\\paragraph{Missing step.}\r\n'
          'An error-controlled identification of the algebraic inclusion generated'
          ).encode('utf-8')

pre = pk.read(REL, sha1=PRE_SHA1, length=PRE_LEN)
print('PRE    sha1 %s  %d B' % (pk.sha1(pre), len(pre)))

raw = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
payload = pk.to_crlf_payload(raw)
print('PAYLOAD source %d B -> CRLF %d B' % (len(raw), len(payload)))

# backslash-survival guard (item 144 lesson), with an injected positive control
diff = pk.escape_survival(raw, payload)
assert not diff, 'backslash commands changed between source and payload: %r' % diff
print('GUARD  escape survival: identical command multiset')
bad = payload.replace(b'\\paragraph', b'paragraph', 1)
assert pk.escape_survival(raw, bad), 'escape-survival guard is vacuous'
print('CTRL   escape-survival guard fires on a removed backslash')


# ---- content pins, each with an injected control proving it has teeth -------
def pin(payload_bytes, needle, label):
    """Assert needle occurs exactly once; return a mutation that removes it."""
    n = payload_bytes.count(needle)
    assert n == 1, 'content pin %r occurs %d times (must be exactly once)' % (label, n)
    return payload_bytes.replace(needle, b'', 1)


PINS = [
    (b'The recorded matrix data supplies no selection weight for the complex structure.',
     'heading'),
    (b'leave \\(S_2\\) invariant', 'recorded-invariance-citation'),
    (b'The two act on different factors of', 'tensor-separation'),
    (b'so it selects none.', 'comparison-blindness'),
    (b'which diverges as', 'definability-obstruction'),
    (b'it does not cover the complex structure', 'measure-class-distinction'),
    (b'remains the stated symmetry input and not a derived datum', 'conclusion'),
    (b'and close nothing in Problem~A.', 'closer'),
]
for needle, label in PINS:
    mut = pin(payload, needle, label)
    assert mut != payload and mut.count(needle) == 0, 'pin %s mutation failed' % label
print('GUARD  content pins present exactly once: ' + ', '.join(lbl for _, lbl in PINS))
# control: removing ANY pinned sentence makes its presence guard fire (demonstrated
# above by the mutation loop); one explicit control for the closer:
mut_closer = payload.replace(b'and close nothing in Problem~A.', b'', 1)
assert mut_closer != payload and mut_closer.count(b'and close nothing in Problem~A.') == 0
print('CTRL   closer-presence pin fires when the closer is removed')

# negative pins: no closure language, no minted macro, no labels, no cites
assert payload.count(b'is now closed') == 0
assert payload.count(b'removes the input') == 0
assert b'\\label{' not in payload
assert b'\\cite' not in payload
print('GUARD  negative pins: no closure language, no minted macro, no labels, no cites')

cfg = pk.GuardConfig(
    closer=b'and close nothing in Problem~A.\r\n\r\n',
    closer_token=b'and close nothing in Problem~A',
    labels=pk.chapter_labels())
bad_guards = pk.guards(payload, cfg)
assert not bad_guards, 'payload guards failed: %r' % bad_guards
print('GUARD  kit payload guards: all pass (%d labels checked)'
      % len(cfg.labels))

# control: a payload with a bad label must fail the guard
bad_pay = payload.replace(b'Definition~\\ref{def:rhoD}',
                          b'Definition~\\ref{def:no-such-label}', 1)
assert bad_pay != payload
assert 'label:def:no-such-label' in pk.guards(bad_pay, cfg), 'label guard is vacuous'
print('CTRL   label guard fires on an undefined reference')

# anchor-uniqueness control: a duplicated anchor must fail the splice assertion
try:
    pk.splice_before(pre + ANCHOR, ANCHOR, payload)
    raise RuntimeError('anchor-uniqueness control did not fire')
except AssertionError:
    print('CTRL   anchor-uniqueness control fires on a duplicated anchor')

# blank-line-join control: removing the blank line before the anchor must fail
i = pre.index(ANCHOR)
badpre = pre[:i - 2] + pre[i:]
assert badpre.count(ANCHOR) == 1
try:
    pk.splice_before(badpre, ANCHOR, payload)
    raise RuntimeError('blank-line-join control did not fire')
except AssertionError:
    print('CTRL   blank-line-join control fires when the anchor loses its blank line')

# idempotence: the payload must not already be present in PRE, and splicing it a
# second time into the result must fail the already-present assertion
assert pre.count(payload) == 0, 'payload already present in PRE (not idempotent)'
post = pk.splice_before(pre, ANCHOR, payload)
assert len(post) - len(pre) == len(payload), 'splice byte accounting failed'
print('POST   sha1 %s  %d B  (PRE + %d B)' % (pk.sha1(post), len(post), len(post) - len(pre)))
assert post.count(ANCHOR) == 1, 'anchor no longer unique after splice'
print('GUARD  anchor unique after splice')
try:
    pk.splice_before(post, ANCHOR, payload)
    raise RuntimeError('idempotence control did not fire')
except AssertionError:
    print('CTRL   idempotence control fires when the payload is spliced a second time')

out = os.path.join(HERE, 'appH-spliced-r1.tex')
with open(out, 'wb') as fh:
    fh.write(post)

# output content pin: the written file matches the computed bytes
got = open(out, 'rb').read()
assert pk.sha1(got) == pk.sha1(post), 'written spliced file differs from computed POST'
assert got.count(payload) == 1 and got.count(ANCHOR) == 1
print('GUARD  written spliced file matches POST and contains payload + anchor once')

lines = pk.splice_report(pre, payload, post, ANCHOR)
# item-187 lesson: record which bytes on disk are the LF source and which are the
# CRLF-normalised insertion actually spliced, with both sha1s.
src = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
assert b'\r' not in src, 'payload source is not pure LF'
n_lines = src.count(b'\n') + (0 if src.endswith(b'\n') else 1)
lines.append('payload_src_r1.tex on disk is the LF source: sha1 %s, %d B, %d lines, CRLF 0'
             % (pk.sha1(src), len(src), n_lines))
lines.append('the CRLF-normalised insertion block spliced as INS: sha1 %s, %d B, CRLF %d'
             % (pk.sha1(payload), len(payload), payload.count(b'\r\n')))
lines.append('byte delta POST-PRE = %d = len(INS) = %d (payload ends CRLF CRLF; the anchor blank line is consumed)'
             % (len(post) - len(pre), len(payload)))
lines.append('anchor moved from PRE line %d to POST line %d; payload occupies POST lines %d-%d'
             % (pk.line_of(pre, pre.index(ANCHOR)),
                pk.line_of(post, post.index(ANCHOR)),
                pk.line_of(pre, pre.index(ANCHOR)),
                pk.line_of(pre, pre.index(ANCHOR)) + payload.count(b'\n') - 1))
with open(os.path.join(HERE, 'splice-r1.txt'), 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('\n'.join(lines) + '\n')

print('report -> splice-r1.txt')
print('spliced -> appH-spliced-r1.tex')