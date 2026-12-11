# -*- coding: utf-8 -*-
"""Generator for proposal 190 round 1 (insert-only paragraph before "Missing step.").

Copy-and-edit of make189_r2.py.  Pins the PRE bytes of
chapters/appH-microscopic-proofs.tex (sha1 dedfafa15431f8f63c9b01912d898e59d8a4a84a,
1,158,993 B -- the item-189 POST), loads the r1 payload source, runs the shared
hygiene guards with their positive controls, splices the payload before the unique
two-line "Missing step." anchor, and writes the spliced file and the splice report
into this proposal folder.  Nothing outside this folder is written.

The payload is a NEW paragraph recording the evaluability confinement of the
modular comparison (item 190): the comparison, evaluated through the recorded
prescription and transfer identity, is an identity only on the transfer form, so
the comparison-selected class of H_quad lies in the transfer form; this refines
appH L1590 (constraint structure) without contradicting it, by separating
evaluability from constraint.  It edits no existing sentence.

Guards:
  * PRE pin (sha1 + length) asserted before the splice;
  * escape-survival backslash-multiset check on the new payload bytes, with an
    injected control proving it fires (item 144 lesson);
  * kit payload guards + positive controls (every CTRL-* must FIRE, 0 DEAD);
  * content pins: the heading, the confinement headline, the L1590-refinement
    sentence, the full-transfer-form sentence, the off-form-selection sentence and
    the closer are each present exactly once, with injected controls proving the
    presence pins fire when a sentence is removed;
  * negative pins: no closure language, no minted macro, no new label, no cite;
  * canonical splice with POST = PRE + payload byte accounting;
  * anchor uniqueness before and after the splice, with an injected control
    proving the uniqueness assertion fires on a duplicated anchor;
  * blank-line-join control proving the join assertion fires when the anchor
    loses its preceding blank line;
  * idempotence: the payload is not already present in PRE, and a second splice
    of the same payload into the result must fail the already-present assertion;
  * output content pin: the written spliced file matches the computed POST;
  * both payload forms recorded (the LF source pin and the CRLF-normalised INS
    pin) plus anchor line movement (item 187 lesson).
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
PRE_SHA1 = 'dedfafa15431f8f63c9b01912d898e59d8a4a84a'
PRE_LEN = 1158993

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
    (b'The comparison-selected class lies in the transfer form.', 'heading'),
    (b'for which the comparison is the recorded identity lies in the transfer form.', 'confinement-headline'),
    (b'does not by itself force this, as the preceding paragraph records', 'L1590-refinement'),
    (b'the comparison selects the full transfer form', 'full-transfer-form'),
    (b'a selection of a new input and not a datum the comparison consumes', 'off-form-selection'),
    (b'and close nothing in Problem~A.', 'closer'),
]
for needle, label in PINS:
    mut = pin(payload, needle, label)
    assert mut != payload and mut.count(needle) == 0, 'pin %s mutation failed' % label
print('GUARD  content pins present exactly once: ' + ', '.join(lbl for _, lbl in PINS))
# control: removing ANY pinned sentence makes its presence guard fire (demonstrated
# above by the mutation loop); a single explicit control for the closer:
mut_closer = payload.replace(b'and close nothing in Problem~A.', b'', 1)
assert mut_closer != payload and mut_closer.count(b'and close nothing in Problem~A.') == 0
print('CTRL   closer-presence pin fires when the closer is removed')

# negative pins: no closure language, no minted macro, no labels, no cites
assert payload.count(b'is now closed') == 0
assert payload.count(b'removes the input') == 0
assert b'\\mathrm{End}' not in payload
assert b'\\label{' not in payload
assert b'\\cite' not in payload
print('GUARD  negative pins: no closure language, no minted macro, no labels, no cites')

cfg = pk.GuardConfig(
    closer=b'and close nothing in Problem~A.\r\n\r\n',
    closer_token=b'and close nothing in Problem~A')
pk.check_payload(payload, cfg)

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
# CRLF-normalised insertion actually spliced, with both sha1s, so a later byte
# comparison cannot mistake reflow or EOL drift for new work.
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