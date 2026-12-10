# -*- coding: utf-8 -*-
"""Generator for proposal 187 round 1 (factorwise joint functional calculus, PROVEN).

Copy-and-edit of make186_r2.py (item 186, ordinal 110). Pins the PRE bytes of
chapters/appH-microscopic-proofs.tex (sha1 115134448629be2e85bfa6c69df589a1913951b2,
1,145,877 B, 5,862 lines), loads the r1 payload source, runs the shared hygiene
guards with their positive controls, splices the payload before the unique
two-line "Missing step." anchor, writes the spliced file and the splice report
into this proposal folder.

Guards kept from the item-186 generator and extended:
  * PRE pin (sha1 + length) asserted before the splice;
  * escape-survival backslash-multiset check on the new payload bytes, with an
    injected control proving it fires;
  * kit payload guards + 22 positive controls;
  * canonical splice with POST = PRE + payload byte accounting;
  * anchor uniqueness before and after the splice, with an injected control
    proving the uniqueness assertion fires on a duplicated anchor;
  * blank-line-join control proving the join assertion fires when the anchor
    loses its preceding blank line;
  * content pins: the PROOF headline sentences are present exactly once and
    the adoption phrasing is absent as a claim;
  * output content pin: the written spliced file matches the computed POST.

Nothing outside this folder is written.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

REL = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = '115134448629be2e85bfa6c69df589a1913951b2'
PRE_LEN = 1145877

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

# content pins: the proof headline is present, the adoption claim is absent
assert payload.count(b'The datum that the preceding paragraph names is not an adoption.') == 1
assert payload.count(b'is therefore derived on \\(D\\otimes\\mathfrak K\\), not adopted.') == 1
assert payload.count(b'The transfer identity of the charge paragraph then holds as stated') == 1
assert payload.count(b'does not follow from the transport as a homomorphism') == 1
assert payload.count(b'and close nothing in Problem~A.') == 1
assert payload.count(b'The second reading of the input list') == 1
print('GUARD  content pins: proof headline present once, closer present once')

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
with open(os.path.join(HERE, 'splice-r1.txt'), 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('\n'.join(lines) + '\n')
print('report -> splice-r1.txt')
print('spliced -> appH-spliced-r1.tex')