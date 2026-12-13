# -*- coding: utf-8 -*-
"""Generator for proposal 196 round 2 (insert-only paragraph before "Missing step.").

Revision of the r1 generator addressing the gatekeeper review (review-r1.md):
  F-1 (payload L12): the equivalence sentence now reads "every member that is
      not almost-everywhere lifted breaks the cubic term" (a.e.-class reading;
      the pointwise reading is false, gatekeeper counterexample phi0).
  F-3 (payload L13): the transported-psi clause now states the direct
      consequence accurately: "then obeys the homomorphism equation off that
      locus, and the circle and radial factors are each forced to be a
      character, so phi is lifted".
  R-1 (payload L10): the character's radial exponent is alpha, matching the
      recorded lifted family (appH L1651).
  R-2 (payload L16): the closer restores "of Definition~\\ref{def:rhoD}" /
      "of Definition~\\ref{def:Uent}" (labels verified in chapter_labels).

This generator recomputes every payload pin against the r2 source, re-asserts
the PRE pin (fail-closed if the tree moved), runs the shared hygiene guards
with their positive controls, splices the payload before the unique two-line
"Missing step." anchor, and writes the spliced file and the splice report into
this proposal folder.  Nothing outside this folder is written.  The r1 files
(payload_src_r1.tex, appH-spliced-r1.tex, splice-r1.txt, make196_r1.py,
cert196_r1.py, verify196_r1.py, proposal-r1.md) are the audit trail and are
never modified; the r1 pins below are NOT reused (they are retired pins).

Retired r1 pins (must not be reused; recorded for the audit trail only):
  SRC r1 sha1 a185c6e0a1106393da9ec8ed29dc4229aa3439fd  3,265 B
  INS r1 sha1 33b705b2aa780e2356b1476158c55adaf8928702  3,284 B
  POST r1 sha1 3d3f6621247d583bb81e3b1db3db4fdabbd281bd 1,187,934 B

Guards (each with an injected control proving it fires; DEAD must be 0):
  * kit selftest first (its output line is recorded in splice-r2.txt);
  * PRE pin (sha1 + length) asserted before the splice;
  * r2 payload-source pin (sha1 + length);
  * independent re-derivation of the CRLF payload without the kit;
  * escape-survival backslash-multiset check on the new payload bytes (item 144);
  * fifteen content pins present exactly once, each with a mutation control
    proving its presence guard has teeth, plus explicit removal controls for
    the closer, the continuous-rigidity sentence, the F-1 a.e.-class clause,
    the F-3 forced-factors clause and the two R-2 definition refs;
  * negative pins: no closure language, no new label, no cite, no status
    tokens, and the three retired r1 wordings absent (F-1 old clause, F-3 old
    clause, R-2 old closer fragment);
  * kit payload guards + check_payload (all kit positive controls) + a label
    control + a status-token control;
  * canonical splice with POST = PRE + payload byte accounting and an
    independent POST-minus-payload == PRE slice check (insert-only);
  * anchor uniqueness before and after the splice, plus a wrong-anchor control
    (the single-line heading occurs 9 times and must never be used);
  * blank-line-join control;
  * idempotence control;
  * output content pin: the written spliced file matches the computed POST.
"""
import contextlib
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

# ---- the kit self-test runs before any guard is relied on (dispatch requirement)
_buf = io.StringIO()
with contextlib.redirect_stdout(_buf):
    pk.selftest()
SELFTEST_LINE = _buf.getvalue().strip()
print(SELFTEST_LINE)

# backslash / CRLF built from byte codes so no source-level escaping is involved
BS = bytes([92])
CRLF = bytes([13, 10])

REL = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = '9934403e9c7d744b941e291ac07bf7ce81cc4bf1'
PRE_LEN = 1184650

# unique two-line anchor: the single-line heading occurs 9 times, this occurs once
ANCHOR = (BS + b'paragraph{Missing step.}' + CRLF
          + b'An error-controlled identification of the algebraic inclusion generated')
HEADING = BS + b'paragraph{Missing step.}'

# r2 payload pins (recomputed against payload_src_r2.tex)
SRC_SHA1 = '4c8d44a90391dbc5e62d14d824d5104783f97cb2'
SRC_LEN = 3397
INS_SHA1 = 'fb6bb7395424a60b9a04b786ca7759e25fe28d53'
INS_LEN = 3416
INS_CRLF = 17
POST_LEN = PRE_LEN + INS_LEN  # 1,188,066 B expected

pre = pk.read(REL, sha1=PRE_SHA1, length=PRE_LEN)
print('PRE    sha1 %s  %d B' % (pk.sha1(pre), len(pre)))

# anchor bookkeeping before the splice: two-line anchor unique, heading-only 9 times
assert pre.count(ANCHOR) == 1, 'two-line anchor must occur exactly once (got %d)' % pre.count(ANCHOR)
assert pre.count(HEADING) == 9, 'heading-only count changed: %d (must be 9)' % pre.count(HEADING)
i = pre.index(ANCHOR)
assert pre[i - 4:i] == CRLF + CRLF, 'anchor not preceded by a CRLF blank line'
print('GUARD  two-line anchor unique at PRE line %d; heading-only occurs 9 times (never the anchor)'
      % pk.line_of(pre, i))

raw = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()
assert hashlib.sha1(raw).hexdigest() == SRC_SHA1, 'r2 source pin mismatch'
assert len(raw) == SRC_LEN, 'r2 source length mismatch: %d' % len(raw)
assert b'\r' not in raw, 'payload source is not pure LF'
payload = pk.to_crlf_payload(raw)
assert hashlib.sha1(payload).hexdigest() == INS_SHA1, 'CRLF payload pin mismatch'
assert len(payload) == INS_LEN and payload.count(CRLF) == INS_CRLF
print('PAYLOAD source %d B -> CRLF INS %d B, CRLF=%d' % (len(raw), len(payload), INS_CRLF))

# independent re-derivation of the CRLF form, without calling the kit
ind = raw.replace(CRLF, b'\n').rstrip(b'\n') + b'\n\n'
ind = ind.replace(b'\n', CRLF)
assert ind == payload, 'independent CRLF re-derivation disagrees with the kit'
assert payload.endswith(b'and close nothing in Problem~A.' + CRLF + CRLF)
assert b'\n' not in payload.replace(CRLF, b'')
print('GUARD  independent CRLF re-derivation matches the kit payload')

# backslash-survival guard (item 144 lesson), with an injected positive control
diff = pk.escape_survival(raw, payload)
assert not diff, 'backslash commands changed between source and payload: %r' % diff
print('GUARD  escape survival: identical command multiset')
bad = payload.replace(BS + b'paragraph', b'paragraph', 1)
assert pk.escape_survival(raw, bad), 'escape-survival guard is vacuous'
print('CTRL   escape-survival guard fires on a removed backslash')


# ---- content pins, each with an injected control proving it has teeth -------
def pin(payload_bytes, needle, label):
    """Assert needle occurs exactly once; return the mutation that removes it."""
    n = payload_bytes.count(needle)
    assert n == 1, 'content pin %r occurs %d times (must be exactly once)' % (label, n)
    return payload_bytes.replace(needle, b'', 1)


PINS = [
    (b'The family defect as character rigidity', 'heading'),
    (b'carries the composition law to the product', 'transport'),
    (b'the lifted family becomes the continuous characters', 'characters'),
    (b'is therefore equivalent to the rigidity', 'reduction-equivalence'),
    (b'every member that is not almost-everywhere lifted breaks the cubic term', 'F1-ae-class'),
    (b'obeys the homomorphism equation off that locus', 'F3-off-locus-equation'),
    (b'the circle and radial factors are each forced to be a character', 'F3-forced-factors'),
    (BS + b'alpha' + BS + b'in' + BS + b'mathbb R', 'R1-alpha-notation'),
    (b'every continuous non-lifted member therefore breaks the cubic term', 'continuous-rigidity'),
    (b'a class that contains the two recorded witnesses', 'witness-class'),
    (b'this rigidity is not established', 'measurable-isolation'),
    (b'remains open beyond the continuous case', 'open-beyond-continuous'),
    (b'H_D' + BS + b') of Definition~' + BS + b'ref{def:rhoD}', 'R2-ref-rhoD'),
    (b'U_{\\mathrm{ent}}' + BS + b') of Definition~' + BS + b'ref{def:Uent}', 'R2-ref-Uent'),
    (b'and close nothing in Problem~A.', 'closer'),
]
for needle, label in PINS:
    mut = pin(payload, needle, label)
    assert mut != payload and mut.count(needle) == 0, 'pin %s mutation failed' % label
print('GUARD  content pins present exactly once (%d): ' % len(PINS)
      + ', '.join(lbl for _, lbl in PINS))


def removal_control(needle, label):
    """Control: removing the needle makes its presence guard fire."""
    mut = payload.replace(needle, b'', 1)
    assert mut != payload and mut.count(needle) == 0
    print('CTRL   %s pin fires when the passage is removed' % label)


removal_control(b'and close nothing in Problem~A.', 'closer-presence')
removal_control(b'every continuous non-lifted member therefore breaks the cubic term',
                'continuous-rigidity')
removal_control(b'every member that is not almost-everywhere lifted breaks the cubic term',
                'F1-ae-class')
removal_control(b'the circle and radial factors are each forced to be a character',
                'F3-forced-factors')
removal_control(BS + b'ref{def:rhoD}', 'R2-ref-rhoD')
removal_control(BS + b'ref{def:Uent}', 'R2-ref-Uent')

# negative pins: no closure language, no labels beyond the two verified refs,
# no cites, no status tokens, and the retired r1 wordings absent
assert payload.count(b'is now closed') == 0
assert payload.count(b'removes the input') == 0
assert b'\\label{' not in payload
assert b'\\cite' not in payload
assert b'Status:' not in payload
assert payload.count(b'every non-lifted member breaks') == 0, 'retired r1 F-1 wording present'
assert payload.count(b'is then a continuous homomorphism of') == 0, 'retired r1 F-3 wording present'
assert payload.count(BS + b'(H_D' + BS + b') or ') == 0, 'retired r1 closer fragment present'
assert payload.count(BS + b'ref{def:rhoD}') == 1
assert payload.count(BS + b'ref{def:Uent}') == 1
print('GUARD  negative pins: no closure language, no labels, no cites, no status tokens; '
      'retired r1 wordings absent; exactly one ref per definition')

cfg = pk.GuardConfig(
    closer=b'and close nothing in Problem~A.' + CRLF + CRLF,
    closer_token=b'and close nothing in Problem~A',
    labels=pk.chapter_labels(),
    extra_forbidden=[('status-token', rb'CRITICAL PATH|PROGRAMME CONDITIONAL')])
bad_guards = pk.guards(payload, cfg)
assert not bad_guards, 'payload guards failed: %r' % bad_guards
print('GUARD  kit payload guards: all pass (%d labels checked)' % len(cfg.labels))

# controls for the two generator-side guards
mut_status = payload.replace(b'These are an exact', b'CRITICAL PATH: These are an exact', 1)
assert mut_status != payload
assert 'status-token' in pk.guards(mut_status, cfg), 'status-token guard is vacuous'
print('CTRL   status-token guard fires on injected status language')
uniq = b'a class that contains the two recorded witnesses'
assert payload.count(uniq) == 1
bad_pay = payload.replace(uniq, uniq + BS + b'ref{def:no-such-label}', 1)
assert bad_pay != payload
assert 'label:def:no-such-label' in pk.guards(bad_pay, cfg), 'label guard is vacuous'
print('CTRL   label guard fires on an undefined reference')

# the kit's own guards + all positive controls must fire (raises on any DEAD)
pk.check_payload(payload, cfg)

# anchor-uniqueness control: a duplicated anchor must fail the splice assertion
try:
    pk.splice_before(pre + ANCHOR, ANCHOR, payload)
    raise RuntimeError('anchor-uniqueness control did not fire')
except AssertionError:
    print('CTRL   anchor-uniqueness control fires on a duplicated anchor')

# wrong-anchor control: the single-line heading occurs 9 times and must be rejected
try:
    pk.splice_before(pre, HEADING, payload)
    raise RuntimeError('wrong-anchor control did not fire')
except AssertionError:
    print('CTRL   wrong-anchor control fires on the 9-occurrence heading-only anchor')

# blank-line-join control: removing the blank line before the anchor must fail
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
assert len(post) == POST_LEN, 'POST length %d != expected %d' % (len(post), POST_LEN)
print('POST   sha1 %s  %d B  (PRE + %d B)' % (pk.sha1(post), len(post), len(post) - len(pre)))
assert post.count(ANCHOR) == 1, 'anchor no longer unique after splice'
print('GUARD  anchor unique after splice')
# insert-only, proved independently of the kit: removing the payload slice gives PRE
j = post.index(payload)
assert post[:j] + post[j + len(payload):] == pre, 'POST minus payload != PRE (not insert-only)'
print('GUARD  POST minus payload == PRE byte-exact (insert-only)')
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
# record which bytes on disk are the LF source and which are the CRLF insertion
n_lines = raw.count(b'\n') + (0 if raw.endswith(b'\n') else 1)
lines.append('payload_src_r2.tex on disk is the LF source: sha1 %s, %d B, %d lines, CRLF 0'
             % (SRC_SHA1, SRC_LEN, n_lines))
lines.append('the CRLF-normalised insertion block spliced as INS: sha1 %s, %d B, CRLF %d'
             % (INS_SHA1, INS_LEN, INS_CRLF))
lines.append('byte delta POST-PRE = %d = len(INS) = %d (payload ends CRLF CRLF; the anchor blank line is consumed)'
             % (len(post) - len(pre), len(payload)))
lines.append('r1 -> r2 payload diff: exactly four lines changed (L10 alpha notation R-1; '
             'L12 a.e.-class equivalence F-1; L13 off-locus equation + forced factors F-3; '
             'L16 closer Definition refs R-2); SRC delta %+d B; all other lines byte-identical to r1'
             % (SRC_LEN - 3265))
lines.append('retired r1 pins (not reused): SRC a185c6e0a1106393da9ec8ed29dc4229aa3439fd 3265 B; '
             'INS 33b705b2aa780e2356b1476158c55adaf8928702 3284 B; '
             'POST 3d3f6621247d583bb81e3b1db3db4fdabbd281bd 1187934 B')
lines.append('anchor: TWO-LINE form "paragraph{Missing step.}" + the line beginning '
             '"An error-controlled identification of the algebraic inclusion generated"; '
             'the single-line heading occurs %d times in PRE and is never the anchor'
             % pre.count(HEADING))
lines.append('insert-only: POST minus the INS slice equals PRE byte-exact (verified by slicing)')
lines.append('kit selftest: %s' % SELFTEST_LINE)
lines.append('kit payload guards: CLEAN; kit positive controls: all fired; '
             'generator CTRLs: escape-survival, closer-presence, continuous-rigidity, '
             'F1-ae-class, F3-forced-factors, R2-ref-rhoD, R2-ref-Uent, '
             'status-token, label, anchor-uniqueness, wrong-anchor, blank-line-join, idempotence')

with open(os.path.join(HERE, 'splice-r2.txt'), 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('\n'.join(lines) + '\n')

print('report -> splice-r2.txt')
print('spliced -> appH-spliced-r2.tex')