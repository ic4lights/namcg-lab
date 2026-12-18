#!/usr/bin/env python3
"""Item-229 r1 payload generator: pin PRE, load payload, run kit guards + splice.

Run from the repository root:
    python -I proposals/229-f-h2-b2-gauge-invariant-completion/gen_payload_229_r1.py

Prints PRE / INS / POST accounting lines and writes the spliced appH next to this
script for the out-of-repo compile certificate. No repository file is modified.
"""
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

HERE = os.path.dirname(os.path.abspath(__file__))

# --- pin the PRE bytes of the target manuscript file (anchor-critical) ---
APP = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = '969868f3808857c3351b1ffa0e6d761311bc0b44'
PRE_LEN = 1353883
pre = pk.read(APP, sha1=PRE_SHA1, length=PRE_LEN)
print('PRE  %s sha1=%s bytes=%d' % (APP, pk.sha1(pre), len(pre)))

# --- load the payload source and normalise to a CRLF payload ---
src = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
payload = pk.to_crlf_payload(src)
print('INS  payload_src_r1.tex sha1=%s bytes=%d (normalised CRLF)' % (pk.sha1(src), len(payload)))

# --- backslash-survival guard: command multiset of src must equal payload ---
diff = pk.escape_survival(src, payload)
print('BACKSLASH-SURVIVAL src-vs-payload command-multiset diff: %r' % (diff,))
assert diff == {}, 'escape survival failed: %r' % diff

# --- unique splice anchor: the next paragraph header (payload goes AFTER the
#     Problem-F missing-step paragraph, i.e. beside it, per item-228 L336-344) ---
ANCHOR = (b"\\paragraph{Presentation~A in the Poisson limit: the "
          b"\\(\\Theta\\)-built metric and the connection sector "
          b"(conditional; not closure).}")
assert pre.count(ANCHOR) == 1, 'anchor count %d' % pre.count(ANCHOR)

# --- hygiene guards + every positive control (raises on any failure/dead ctrl) ---
cfg = pk.GuardConfig(
    start=b'\\paragraph{',
    closer=b'is untouched.\r\n\r\n',
    closer_token=b'Problem~F remains open',
    labels=None,                 # default: all chapter labels
    cite_keys=None,              # no \cite in this payload
    allow_new_labels=False,
)
pk.check_payload(payload, cfg)

# --- canonical splice + byte accounting (POST recomputed by slicing inside kit) ---
post = pk.splice_before(pre, ANCHOR, payload)
assert len(post) == len(pre) + len(payload), 'POST length accounting'
print('POST %s sha1=%s bytes=%d (PRE %d + payload %d)'
      % (APP, pk.sha1(post), len(post), len(pre), len(payload)))
print('ANCHOR count in POST: %d ; payload count in POST: %d'
      % (post.count(ANCHOR), post.count(payload)))

# --- write the spliced file for the out-of-repo compile certificate ---
out = os.path.join(HERE, 'appH-spliced.tex')
with open(out, 'wb') as f:
    f.write(post)
print('wrote spliced file: %s (%d bytes)' % (out, len(post)))
print('GEN-OK')