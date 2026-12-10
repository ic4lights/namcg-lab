# -*- coding: utf-8 -*-
"""Generator for proposal 188 round 1 (the modular comparison evaluates no trace).

Copy-and-edit of make187_r1.py (item 187, ordinal 111). Pins the PRE bytes of
chapters/appH-microscopic-proofs.tex (sha1 e2997accf1c81574725164dd6f560b23aa16e1f7,
1,150,344 B, 5,887 CRLF lines), loads the r1 payload source, runs the shared
hygiene guards with their positive controls, splices the payload before the
unique two-line "Missing step." anchor, and writes the spliced file and the
splice report into this proposal folder.

Guards kept from the item-187 generator:
  * PRE pin (sha1 + length) asserted before the splice;
  * escape-survival backslash-multiset check on the new payload bytes, with an
    injected control proving it fires;
  * kit payload guards + positive controls (every CTRL-* must FIRE, 0 DEAD);
  * canonical splice with POST = PRE + payload byte accounting;
  * anchor uniqueness before and after the splice, with an injected control
    proving the uniqueness assertion fires on a duplicated anchor;
  * blank-line-join control proving the join assertion fires when the anchor
    loses its preceding blank line;
  * content pins: the determination headline, the restated-input sentence and
    the closer are present exactly once;
  * output content pin: the written spliced file matches the computed POST.

Nothing outside this folder is written.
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
PRE_SHA1 = 'e2997accf1c81574725164dd6f560b23aa16e1f7'
PRE_LEN = 1150344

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

# content pins: the determination headline, the restated input and the closer
assert payload.count(b'The modular comparison evaluates no trace.') == 1
assert payload.count(b'no trace is evaluated in it or in its reduction') == 1
assert payload.count(b'the second reading of the input list is the lifting rule') == 1
assert payload.count(b'The prescription is nevertheless an input') == 1
assert payload.count(
    b'The constant of the affine class is invisible to the lifted charge') == 1
assert payload.count(b'and close nothing in Problem~A.') == 1
# the payload must not claim a removal of the input, nor a closure
assert payload.count(b'removes the input') == 0
assert payload.count(b'is now closed') == 0
print('GUARD  content pins: headline, restated input and closer present once')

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

post = pk.splice_before(pre, ANCHOR, payload)
assert len(post) - len(pre) == len(payload), 'splice byte accounting failed'
print('POST   sha1 %s  %d B  (PRE + %d B)' % (pk.sha1(post), len(post), len(post) - len(pre)))
assert post.count(ANCHOR) == 1, 'anchor no longer unique after splice'
print('GUARD  anchor unique after splice')

out = os.path.join(HERE, 'appH-spliced-r1.tex')
with open(out, 'wb') as fh:
    fh.write(post)

# output content pin: the written file matches the computed bytes
got = open(out, 'rb').read()
assert pk.sha1(got) == pk.sha1(post), 'written spliced file differs from computed POST'
assert got.count(payload) == 1 and got.count(ANCHOR) == 1
print('GUARD  written spliced file matches POST and contains payload + anchor once')

lines = pk.splice_report(pre, payload, post, ANCHOR)
# item-187 lesson: record which bytes on disk are the LF source and which are
# the CRLF-normalised insertion actually spliced, with both sha1s, so a later
# byte comparison cannot mistake reflow or EOL drift for new work.
src = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
assert b'\r' not in src, 'payload source is not pure LF'
n_lines = src.count(b'\n') + (0 if src.endswith(b'\n') else 1)
lines.append('payload_src_r1.tex on disk is the LF source: sha1 %s, %d B, %d lines, CRLF 0'
             % (pk.sha1(src), len(src), n_lines))
lines.append('the CRLF-normalised insertion block spliced as INS: sha1 %s, %d B, CRLF %d'
             % (pk.sha1(payload), len(payload), payload.count(b'\r\n')))
lines.append('byte delta POST-PRE = %d = len(INS) = %d (payload ends CRLF CRLF; the anchor blank line is consumed)'
             % (len(post) - len(pre), len(payload)))
with open(os.path.join(HERE, 'splice-r1.txt'), 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('\n'.join(lines) + '\n')

print('report -> splice-r1.txt')
print('spliced -> appH-spliced-r1.tex')