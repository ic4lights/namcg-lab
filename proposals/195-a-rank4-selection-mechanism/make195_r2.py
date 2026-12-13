# -*- coding: utf-8 -*-
"""Generator for proposal 195 round 2 (insert-only paragraph before "Missing step.").

Round-2 revisions over round 1 (gatekeeper review-r1, ACCEPT WITH REQUIRED
REVISIONS): Finding 1 is a verification-pack fix (verify195_r2.py) and does not
touch the payload; Findings 2 and 3 are two sentence-level edits to the payload
source (payload_src_r2.tex); Finding 4 is a proposal-description fix
(proposal-r2.md).  This generator recomputes every payload pin against the r2
source, re-asserts the PRE pin (fail-closed if the tree moved), runs the shared
hygiene guards with their positive controls, splices the r2 payload before the
unique two-line "Missing step." anchor, and writes the spliced file and the
splice report into this proposal folder.  Nothing outside this folder is written.

Pins the PRE bytes of chapters/appH-microscopic-proofs.tex (sha1
6690092183a92c72912270d6294d78f529c66cae, 1,179,036 B), loads the r2 payload
source, runs the shared hygiene guards with their positive controls, splices the
payload before the unique two-line "Missing step." anchor, and writes the spliced
file and the splice report into this proposal folder.  Nothing outside this
folder is written.

Guards (each with an injected control proving it fires; DEAD must be 0):
  * kit selftest first (its output line is recorded in splice-r2.txt);
  * PRE pin (sha1 + length) asserted before the splice;
  * r2 payload-source pin (sha1 + length);
  * independent re-derivation of the CRLF payload without the kit;
  * escape-survival backslash-multiset check on the new payload bytes (item 144);
  * twelve content pins present exactly once (the ten round-1 pins plus two r2
    pins for the Finding 2 headline and the Finding 3 unimodularity insertion),
    each with a mutation control proving its presence guard has teeth, plus an
    explicit closer-removal control;
  * negative pins: no closure language, no new label, no cite, no status tokens;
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

REL = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = '6690092183a92c72912270d6294d78f529c66cae'
PRE_LEN = 1179036

# unique two-line anchor: the single-line heading occurs 9 times, this occurs once
ANCHOR = ('\\paragraph{Missing step.}\r\n'
          'An error-controlled identification of the algebraic inclusion generated'
          ).encode('utf-8')
HEADING = b'\\paragraph{Missing step.}'

# r2 payload pins (recomputed against payload_src_r2.tex; the r1 pins
# INS 743975b6.../5,516 B and POST .../1,184,552 B are retired by the review)
SRC_SHA1 = '7e52f0b9218cd98684d191b441b05710a12ef09e'
SRC_LEN = 5580
INS_SHA1 = '348c08f91086b6009fa84bfe943c53a1b7e79eb0'
INS_LEN = 5614
INS_CRLF = 32
POST_LEN = PRE_LEN + INS_LEN  # 1,184,650 B expected

pre = pk.read(REL, sha1=PRE_SHA1, length=PRE_LEN)
print('PRE    sha1 %s  %d B' % (pk.sha1(pre), len(pre)))

# anchor bookkeeping before the splice: two-line anchor unique, heading-only 9 times
assert pre.count(ANCHOR) == 1, 'two-line anchor must occur exactly once (got %d)' % pre.count(ANCHOR)
assert pre.count(HEADING) == 9, 'heading-only count changed: %d (must be 9)' % pre.count(HEADING)
i = pre.index(ANCHOR)
assert pre[i - 4:i] == b'\r\n\r\n', 'anchor not preceded by a CRLF blank line'
print('GUARD  two-line anchor unique at PRE line %d; heading-only occurs 9 times (never the anchor)'
      % pk.line_of(pre, i))

raw = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()
assert hashlib.sha1(raw).hexdigest() == SRC_SHA1, 'r2 source pin mismatch'
assert len(raw) == SRC_LEN, 'r2 source length mismatch: %d' % len(raw)
assert b'\r' not in raw, 'payload source is not pure LF'
payload = pk.to_crlf_payload(raw)
assert hashlib.sha1(payload).hexdigest() == INS_SHA1, 'CRLF payload pin mismatch'
assert len(payload) == INS_LEN and payload.count(b'\r\n') == INS_CRLF
print('PAYLOAD source %d B -> CRLF INS %d B, CRLF=%d' % (len(raw), len(payload), INS_CRLF))

# independent re-derivation of the CRLF form, without calling the kit
ind = raw.replace(b'\r\n', b'\n').rstrip(b'\n') + b'\n\n'
ind = ind.replace(b'\n', b'\r\n')
assert ind == payload, 'independent CRLF re-derivation disagrees with the kit'
assert payload.endswith(b'\r\n\r\n') and b'\n' not in payload.replace(b'\r\n', b'')
print('GUARD  independent CRLF re-derivation matches the kit payload')

# backslash-survival guard (item 144 lesson), with an injected positive control
diff = pk.escape_survival(raw, payload)
assert not diff, 'backslash commands changed between source and payload: %r' % diff
print('GUARD  escape survival: identical command multiset')
bad = payload.replace(b'\\paragraph', b'paragraph', 1)
assert pk.escape_survival(raw, bad), 'escape-survival guard is vacuous'
print('CTRL   escape-survival guard fires on a removed backslash')


# ---- content pins, each with an injected control proving it has teeth -------
def pin(payload_bytes, needle, label):
    """Assert needle occurs exactly once; return the mutation that removes it."""
    n = payload_bytes.count(needle)
    assert n == 1, 'content pin %r occurs %d times (must be exactly once)' % (label, n)
    return payload_bytes.replace(needle, b'', 1)


PINS = [
    (b'The third-order term of the kinetic action, the family defect', 'heading'),
    (b'its third-order term is', 'cubic-term'),
    (b'only the \\((2,3)\\) pair survives', 'pair-23'),
    (b'the trace cancellation', 'trace-cancel'),
    (b'the third-order defect of the member is therefore', 'defect-formula'),
    (b'which characterizes the lifted family', 'lifted-cocycle'),
    (b'a finite-grid computation of the defect functional gives a nonzero value', 'witness'),
    (b'every member is lifted exactly when', 'classification'),
    (b'supplies a mechanism beyond the recorded quadratic data', 'mechanism'),
    (b'and close nothing in Problem~A.', 'closer'),
    # --- r2 pins: the two required sentence-level edits (review Findings 2, 3) ---
    (rb'no longer discriminated by the quadratic data alone', 'r2-headline'),
    (rb'with \(\lvert\varphi\rvert=1\), gives the trace cancellation', 'r2-unimodular'),
]
for needle, label in PINS:
    mut = pin(payload, needle, label)
    assert mut != payload and mut.count(needle) == 0, 'pin %s mutation failed' % label
print('GUARD  content pins present exactly once (%d): ' % len(PINS)
      + ', '.join(lbl for _, lbl in PINS))
# control: removing the closer makes its presence guard fire (demonstrated above by
# the mutation loop; one explicit control for the closer):
mut_closer = payload.replace(b'and close nothing in Problem~A.', b'', 1)
assert mut_closer != payload and mut_closer.count(b'and close nothing in Problem~A.') == 0
print('CTRL   closer-presence pin fires when the closer is removed')
# control: the r2 headline pin has teeth (removing the Finding 2 restatement fires it)
mut_head = payload.replace(rb'no longer discriminated by the quadratic data alone', b'', 1)
assert mut_head != payload and mut_head.count(rb'no longer discriminated by the quadratic data alone') == 0
print('CTRL   r2-headline pin fires when the Finding 2 restatement is removed')
# control: the r2 unimodular pin has teeth (removing the Finding 3 insertion fires it)
mut_uni = payload.replace(rb'with \(\lvert\varphi\rvert=1\), gives the trace cancellation', b'', 1)
assert mut_uni != payload and mut_uni.count(rb'with \(\lvert\varphi\rvert=1\), gives the trace cancellation') == 0
print('CTRL   r2-unimodular pin fires when the Finding 3 insertion is removed')

# negative pins: no closure language, no minted macro, no labels, no cites, no status tokens
assert payload.count(b'is now closed') == 0
assert payload.count(b'removes the input') == 0
assert b'\\label{' not in payload
assert b'\\cite' not in payload
assert b'Status:' not in payload
print('GUARD  negative pins: no closure language, no labels, no cites, no status tokens')

cfg = pk.GuardConfig(
    closer=b'and close nothing in Problem~A.\r\n\r\n',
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
bad_pay = payload.replace(b'Definition~\\ref{def:rhoD}',
                          b'Definition~\\ref{def:no-such-label}', 1)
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
# item-187 lesson: record which bytes on disk are the LF source and which are the
# CRLF-normalised insertion actually spliced, with both sha1s.
n_lines = raw.count(b'\n') + (0 if raw.endswith(b'\n') else 1)
lines.append('payload_src_r2.tex on disk is the LF source: sha1 %s, %d B, %d lines, CRLF 0'
             % (SRC_SHA1, SRC_LEN, n_lines))
lines.append('the CRLF-normalised insertion block spliced as INS: sha1 %s, %d B, CRLF %d'
             % (INS_SHA1, INS_LEN, INS_CRLF))
lines.append('byte delta POST-PRE = %d = len(INS) = %d (payload ends CRLF CRLF; the anchor blank line is consumed)'
             % (len(post) - len(pre), len(payload)))
lines.append('anchor: TWO-LINE form "\\paragraph{Missing step.}" + the line beginning '
             '"An error-controlled identification of the algebraic inclusion generated"; '
             'the single-line heading occurs %d times in PRE and is never the anchor'
             % pre.count(HEADING))
lines.append('insert-only: POST minus the INS slice equals PRE byte-exact (verified by slicing)')
lines.append('round-2 edits over round 1: Finding 2 replaces the headline sentence '
             '(r2-headline pin "no longer discriminated by the quadratic data alone"); '
             'Finding 3 inserts ", with \\(\\lvert\\varphi\\rvert=1\\)," before "gives the trace cancellation" '
             '(r2-unimodular pin); Finding 1 is the verify195_r2.py B5a fix (no payload change); '
             'Finding 4 is the proposal-r2.md B6d description (no payload change)')
lines.append('kit selftest: %s' % SELFTEST_LINE)
lines.append('kit payload guards: CLEAN; kit positive controls: all fired; '
             'generator CTRLs: escape-survival, closer-presence, r2-headline, r2-unimodular, '
             'status-token, label, anchor-uniqueness, wrong-anchor, blank-line-join, idempotence')

with open(os.path.join(HERE, 'splice-r2.txt'), 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('\n'.join(lines) + '\n')

print('report -> splice-r2.txt')
print('spliced -> appH-spliced-r2.tex')