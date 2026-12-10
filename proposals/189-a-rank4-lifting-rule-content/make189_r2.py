# -*- coding: utf-8 -*-
"""Generator for proposal 189 round 2 (minimal F1 correction to the r1 payload).

Copy-and-edit of make189_r1.py. Applies the gatekeeper finding F1 (review-r1.md,
Corrected snippet): the keep-list sentence on line 2 of the payload now attributes
the prescription and the transfer identity to the paragraph on the charge K_0 via
the possessive "its prescription and its transfer identity" instead of the
misattributing "the prescription of the paragraph on quadratic fluctuations, the
transfer identity of that paragraph". No new physics, no new assumptions; every
other byte of the payload is unchanged.

Pins the PRE bytes of chapters/appH-microscopic-proofs.tex (sha1
67f191573f057d2c1afaaee581f2d1b93070e0b6, 1,154,566 B), loads the r2 payload
source, runs the shared hygiene guards with their positive controls, splices the
payload before the unique two-line "Missing step." anchor, and writes the spliced
file and the splice report into this proposal folder.

Guards (as in item 189 r1, plus the F1 content pins):
  * PRE pin (sha1 + length) asserted before the splice;
  * escape-survival backslash-multiset check on the new payload bytes, with an
    injected control proving it fires (item 144 lesson);
  * kit payload guards + positive controls (every CTRL-* must FIRE, 0 DEAD);
  * F1 content pins: the corrected sentence is present exactly once (control:
    removing it makes the guard fire) and the old misattributing fragment is
    absent (control: injecting it makes the guard fire);
  * canonical splice with POST = PRE + payload byte accounting;
  * anchor uniqueness before and after the splice, with an injected control
    proving the uniqueness assertion fires on a duplicated anchor;
  * blank-line-join control proving the join assertion fires when the anchor
    loses its preceding blank line;
  * idempotence: the payload is not already present in PRE, and a second splice
    of the same payload into the result must fail the already-present assertion;
  * content pins: the determination headline, the off-form bound, the structural
    sentence, the selection sentence and the closer are present exactly once;
    no closure language, no new macro minted (no \\mathrm{End}, no \\label);
  * output content pin: the written spliced file matches the computed POST;
  * supersession accounting: splice-r2.txt records BOTH payload forms (the LF
    source pin and the CRLF-normalised INS pin) and BOTH the old r1 and the new
    r2 hashes (r1 INS/POST/LF pins alongside the r2 pins).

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
PRE_SHA1 = '67f191573f057d2c1afaaee581f2d1b93070e0b6'
PRE_LEN = 1154566

# unique two-line anchor: the single-line heading occurs 9 times, this occurs once
ANCHOR = ('\\paragraph{Missing step.}\r\n'
          'An error-controlled identification of the algebraic inclusion generated'
          ).encode('utf-8')

pre = pk.read(REL, sha1=PRE_SHA1, length=PRE_LEN)
print('PRE    sha1 %s  %d B' % (pk.sha1(pre), len(pre)))

raw = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()
payload = pk.to_crlf_payload(raw)
print('PAYLOAD source %d B -> CRLF %d B' % (len(raw), len(payload)))

# backslash-survival guard (item 144 lesson), with an injected positive control
diff = pk.escape_survival(raw, payload)
assert not diff, 'backslash commands changed between source and payload: %r' % diff
print('GUARD  escape survival: identical command multiset')
bad = payload.replace(b'\\paragraph', b'paragraph', 1)
assert pk.escape_survival(raw, bad), 'escape-survival guard is vacuous'
print('CTRL   escape-survival guard fires on a removed backslash')

# ---- F1 content pins (review-r1.md Corrected snippet) ----
CORRECTED = (b'point, its prescription and its transfer identity, '
             b'and the lifting rule and the surviving datum of the paragraph on the modular comparison.')
OLD_FRAG = (b'the prescription of the paragraph on quadratic fluctuations, '
            b'the transfer identity of that paragraph')
assert payload.count(CORRECTED) == 1, 'F1 corrected sentence not present exactly once'
assert payload.count(OLD_FRAG) == 0, 'F1 old misattributing fragment still present'
print('GUARD  F1 corrected sentence present exactly once; old fragment absent')
# positive control A: removing the corrected sentence must make the presence guard fire
mutA = payload.replace(CORRECTED, b'point, and the lifting rule', 1)
assert mutA != payload and mutA.count(CORRECTED) == 0 and mutA.count(OLD_FRAG) == 0
print('CTRL   F1 presence guard fires when the corrected sentence is removed')
# positive control B: injecting the old fragment must make the absence guard fire
mutB = payload.replace(CORRECTED, OLD_FRAG + b', and the lifting rule', 1)
assert mutB != payload and mutB.count(OLD_FRAG) == 1
print('CTRL   F1 absence guard fires when the old fragment is injected')

# content pins: headline, determined content, off-form bound, structural sentence,
# selection sentence and closer, each exactly once
assert payload.count(b'The content of the lifting rule on the transfer form.') == 1
assert payload.count(rb'K_0\bigl[A\otimes1_{\mathfrak K_>}\bigr]=K_0[A]\otimes1_{\mathfrak K_>}') == 1
assert payload.count(b'the operator \(A\) is unique') == 1
assert payload.count(b'Off the transfer form the identity is silent') == 1
assert payload.count(b'This silence is structural') == 1
assert payload.count(b'The comparison does not force an operator into the transfer form') == 1
assert payload.count(b'and close nothing in Problem~A.') == 1
# negative pins: no closure language, no minted macro, no labels, no cites
assert payload.count(b'is now closed') == 0
assert payload.count(b'removes the input') == 0
assert b'\\mathrm{End}' not in payload
assert b'\\label{' not in payload
assert b'\\cite' not in payload
print('GUARD  content pins: headline, bound, structural and selection sentences and closer present once')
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

out = os.path.join(HERE, 'appH-spliced-r2.tex')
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
src = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()
assert b'\r' not in src, 'payload source is not pure LF'
n_lines = src.count(b'\n') + (0 if src.endswith(b'\n') else 1)
lines.append('payload_src_r2.tex on disk is the LF source: sha1 %s, %d B, %d lines, CRLF 0'
             % (pk.sha1(src), len(src), n_lines))
lines.append('the CRLF-normalised insertion block spliced as INS: sha1 %s, %d B, CRLF %d'
             % (pk.sha1(payload), len(payload), payload.count(b'\r\n')))
lines.append('byte delta POST-PRE = %d = len(INS) = %d (payload ends CRLF CRLF; the anchor blank line is consumed)'
             % (len(post) - len(pre), len(payload)))
# supersession accounting (pinned-file supersession convention): the r1 pins are
# recorded alongside the r2 pins so the byte change of the F1 correction is auditable.
lines.append('SUPERSESSION r1 -> r2 (F1 correction, review-r1.md):')
lines.append('  r1 LF source payload_src_r1.tex: sha1 2f640af3c130c065775a4cc53da782f0c7c49b4a, 4460 B, 22 lines')
lines.append('  r1 CRLF INS:                     sha1 ffa03c7171c320230139ddfba58f0396731906fe, 4485 B, CRLF 23')
lines.append('  r1 POST appH-spliced-r1.tex:     sha1 9834d0036634b6693e366047b16d2364fa102d08, 1159051 B')
lines.append('  r2 LF source payload_src_r2.tex: sha1 %s, %d B, %d lines' % (pk.sha1(src), len(src), n_lines))
lines.append('  r2 CRLF INS:                     sha1 %s, %d B, CRLF %d' % (pk.sha1(payload), len(payload), payload.count(b'\r\n')))
lines.append('  r2 POST appH-spliced-r2.tex:     sha1 %s, %d B' % (pk.sha1(post), len(post)))
lines.append('  delta: INS %d B shorter (r1 4485 B -> r2 %d B); POST %d B shorter (r1 1159051 B -> r2 %d B); '
             'line counts unchanged (the fix is within one line)'
             % (4485 - len(payload), len(payload), 1159051 - len(post), len(post)))
with open(os.path.join(HERE, 'splice-r2.txt'), 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('\n'.join(lines) + '\n')

print('report -> splice-r2.txt')
print('spliced -> appH-spliced-r2.tex')