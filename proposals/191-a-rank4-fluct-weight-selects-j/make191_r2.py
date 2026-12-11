# -*- coding: utf-8 -*-
"""Generator for proposal 191 round 2 (insert-only paragraph before "Missing step.").

Copy of make191_r1.py with the two gatekeeper wording corrections of
review-r1.md applied to the payload source (apply_f1f2_r2.py).  NO MATHEMATICS
CHANGES: claims C1-C9 keep their r1 classification, the honest narrowing is
identical, and the only payload difference is payload lines 8 and 9 (+44 B).

Pins the PRE bytes of chapters/appH-microscopic-proofs.tex (sha1
a003755ca56f31bee5e49fb0fc8678d1def67197, 1,162,614 B -- the item-190 POST),
loads the r2 payload source, runs the shared hygiene guards with their positive
controls, splices the payload before the unique two-line "Missing step." anchor,
and writes the spliced file and the splice report into this proposal folder.
Nothing outside this folder is written.  The r1 artifacts are READ-ONLY here:
their hashes are recorded before and re-verified after the run.

Supersession (item-189 precedent): r1 artifacts stay byte-untouched; every new
artifact uses an r2 filename.  splice-r2.txt records BOTH payload forms (LF
source and CRLF-normalised INS) and the full r1 -> r2 supersession block.

Guards (each with an injected control proving it fires; DEAD must be 0):
  * kit selftest first;
  * PRE pin (sha1 + length) asserted before the splice;
  * r2 payload-source pin (sha1 + length), produced by apply_f1f2_r2.py;
  * independent re-derivation of the CRLF payload without the kit;
  * escape-survival backslash-multiset check on the new payload bytes (item 144);
  * nine content pins present exactly once, each with a mutation control, plus
    three cross-round controls proving the two UPDATED pins have teeth on the
    r1 text and that the two flagged fragments are gone from r2;
  * negative pins: no closure language, no minted macro, no new label, no cite;
  * kit payload guards + a label control;
  * canonical splice with POST = PRE + payload byte accounting and an
    independent POST-minus-payload == PRE slice check (insert-only);
  * anchor uniqueness before and after the splice;
  * blank-line-join control;
  * idempotence;
  * output content pin: the written spliced file matches the computed POST;
  * r1 artifact hashes re-verified unchanged after the run.
"""
import hashlib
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

# ---- supersession pins: r1 artifacts are read-only, never written here -------
R1 = {
    'payload_src_r1.tex': ('1dac1a4ba1696a5ec61f6d72fab953441b66717c', 4349),
    'appH-spliced-r1.tex': ('fa0c7fbeb6d87a07101b950c44b67e7a41657ebb', 1166979),
    'make191_r1.py': ('3ce4d7e5e6c2feb07ae0842f08dbcbcb42524b7e', 9254),
    'cert191_r1.py': ('47de949d20531093724a2aedffbff830ce0685a1', 1792),
    's191_family.py': ('b8699dc2f63fa71b53f62336cca31dcf46ff6c2d', 7527),
    's191_trace.py': ('08c7356908e182f489dd7d02eda18cfee21d18c1', 5887),
    'splice-r1.txt': ('6a9364971e139ac3f1ff54a1a98685b640ca74c3', 687),
    'proposal-r1.md': ('efc46dde17453ac840e3496f7467b7f51c3e8257', 28249),
    'review-r1.md': ('0b3b2c9307972893a8856ee94a5273fe982d5ea5', 20570),
}
R1_SRC_SHA1, R1_SRC_LEN = R1['payload_src_r1.tex']
R1_INS_SHA1, R1_INS_LEN = 'a3b9676692d67926f9326edbaf10429aaf0e88a5', 4365
R1_POST_SHA1, R1_POST_LEN = R1['appH-spliced-r1.tex']

R2_SRC_SHA1, R2_SRC_LEN = '209a52f7a81e6894114fda08d831d3572060d9bb', 4393

# the two flagged fragments (review-r1.md F1/F2); OLD must be gone from r2, NEW present
F8_OLD = b'so it selects none.'
F8_NEW = b'so the charge on that side selects no member.'
F9_OLD = b'A matrix-integral weight on the fluctuation space'
F9_NEW = b'A matrix-integral weight built from traces of transferred operators'

r1_hashes = {}
for name, (sha, ln) in sorted(R1.items()):
    b = open(os.path.join(HERE, name), 'rb').read()
    got = hashlib.sha1(b).hexdigest()
    assert got == sha and len(b) == ln, 'r1 artifact %s changed before the run' % name
    r1_hashes[name] = (got, len(b))

pre = pk.read(REL, sha1=PRE_SHA1, length=PRE_LEN)
print('PRE    sha1 %s  %d B' % (pk.sha1(pre), len(pre)))

raw = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()
assert hashlib.sha1(raw).hexdigest() == R2_SRC_SHA1, 'r2 source pin mismatch'
assert len(raw) == R2_SRC_LEN, 'r2 source length mismatch: %d' % len(raw)
payload = pk.to_crlf_payload(raw)
print('PAYLOAD source %d B -> CRLF %d B' % (len(raw), len(payload)))

# independent re-derivation of the CRLF form, without calling the kit
ind = raw.replace(b'\r\n', b'\n').rstrip(b'\n') + b'\n\n'
ind = ind.replace(b'\n', b'\r\n')
assert ind == payload, 'independent CRLF re-derivation disagrees with the kit'
assert payload.endswith(b'\r\n\r\n') and b'\n' not in payload.replace(b'\r\n', b'')
print('GUARD  independent CRLF re-derivation matches the kit payload')

# the r1 INS block, recovered from the r1 POST by slicing (read-only)
r1_post = open(os.path.join(HERE, 'appH-spliced-r1.tex'), 'rb').read()
assert hashlib.sha1(r1_post).hexdigest() == R1_POST_SHA1 and len(r1_post) == R1_POST_LEN
j1 = r1_post.index(ANCHOR)
r1_ins = r1_post[j1 - R1_INS_LEN:j1]
assert hashlib.sha1(r1_ins).hexdigest() == R1_INS_SHA1, 'recovered r1 INS pin mismatch'
assert len(r1_ins) == R1_INS_LEN and r1_ins.endswith(b'\r\n\r\n')
print('GUARD  r1 INS recovered from the r1 POST: sha1 %s  %d B' % (R1_INS_SHA1, R1_INS_LEN))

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
    # UPDATED per review-r1.md F2: the r1 pin b'so it selects none.' asserted more
    # than the verified content (it would require the unresolved claim C9)
    (F8_NEW, 'comparison-blindness'),
    # unchanged, and still present on the corrected line 9 (verified below)
    (b'which diverges as', 'definability-obstruction'),
    # NEW per review-r1.md F1: the subject now matches the "because" clause
    (F9_NEW, 'definability-subject'),
    (b'it does not cover the complex structure', 'measure-class-distinction'),
    (b'remains the stated symmetry input and not a derived datum', 'conclusion'),
    (b'and close nothing in Problem~A.', 'closer'),
]
for needle, label in PINS:
    mut = pin(payload, needle, label)
    assert mut != payload and mut.count(needle) == 0, 'pin %s mutation failed' % label
print('GUARD  content pins present exactly once (%d): ' % len(PINS)
      + ', '.join(lbl for _, lbl in PINS))
# control: removing ANY pinned sentence makes its presence guard fire (demonstrated
# above by the mutation loop); one explicit control for the closer:
mut_closer = payload.replace(b'and close nothing in Problem~A.', b'', 1)
assert mut_closer != payload and mut_closer.count(b'and close nothing in Problem~A.') == 0
print('CTRL   closer-presence pin fires when the closer is removed')

# ---- cross-round controls: the updated pins have teeth on the r1 text -------
assert r1_ins.count(F8_NEW) == 0, 'F2 pin is not new: it already occurs in the r1 INS'
assert r1_ins.count(F9_NEW) == 0, 'F1 pin is not new: it already occurs in the r1 INS'
print('CTRL   comparison-blindness pin fires on the r1 text (r1 INS lacks the new tail)')
print('CTRL   definability-subject pin fires on the r1 text (r1 INS lacks the new subject)')
assert payload.count(F8_OLD) == 0 and payload.count(F9_OLD) == 0, 'flagged fragment survived'
assert r1_ins.count(F8_OLD) == 1 and r1_ins.count(F9_OLD) == 1, 'r1 fragment bookkeeping failed'
print('CTRL   flagged r1 fragments present once in r1 and absent from r2 (F1/F2 applied)')
# the F1 "because" clause is unchanged and the definability-obstruction pin still hits
assert payload.count(b'which diverges as') == 1
assert payload.count(b'is moreover not definable from the recorded data, because') == 1
print('GUARD  definability-obstruction clause intact on the corrected line 9')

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
src = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()
assert b'\r' not in src, 'payload source is not pure LF'
n_lines = src.count(b'\n') + (0 if src.endswith(b'\n') else 1)
lines.append('payload_src_r2.tex on disk is the LF source: sha1 %s, %d B, %d lines, CRLF 0'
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
lines.append('SUPERSESSION r1 -> r2 (review-r1.md findings F1 and F2; no mathematics changed):')
lines.append('  r1 LF source payload_src_r1.tex: sha1 %s, %d B, 13 lines' % (R1_SRC_SHA1, R1_SRC_LEN))
lines.append('  r1 CRLF INS:                     sha1 %s, %d B, CRLF %d'
             % (R1_INS_SHA1, R1_INS_LEN, r1_ins.count(b'\r\n')))
lines.append('  r1 POST appH-spliced-r1.tex:     sha1 %s, %d B' % (R1_POST_SHA1, R1_POST_LEN))
lines.append('  r2 LF source payload_src_r2.tex: sha1 %s, %d B, 13 lines' % (R2_SRC_SHA1, R2_SRC_LEN))
lines.append('  r2 CRLF INS:                     sha1 %s, %d B, CRLF %d'
             % (pk.sha1(payload), len(payload), payload.count(b'\r\n')))
lines.append('  r2 POST appH-spliced-r2.tex:     sha1 %s, %d B' % (pk.sha1(post), len(post)))
lines.append('  delta: LF source %+d B, INS %+d B, POST %+d B; line counts unchanged '
             '(the corrections are within payload lines 8 and 9)'
             % (len(src) - R1_SRC_LEN, len(payload) - R1_INS_LEN, len(post) - R1_POST_LEN))
lines.append('  r1 artifacts re-hashed after the run and unchanged: '
             + ', '.join('%s %s %d B' % (n, r1_hashes[n][0][:12], r1_hashes[n][1])
                         for n in sorted(r1_hashes)))

# r1 artifacts must be byte-untouched by this run
for name, (sha, ln) in sorted(R1.items()):
    b = open(os.path.join(HERE, name), 'rb').read()
    assert hashlib.sha1(b).hexdigest() == sha and len(b) == ln, 'r1 artifact %s was modified' % name
print('GUARD  all %d r1 artifacts byte-untouched after the run' % len(R1))

with open(os.path.join(HERE, 'splice-r2.txt'), 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('\n'.join(lines) + '\n')

print('report -> splice-r2.txt')
print('spliced -> appH-spliced-r2.tex')