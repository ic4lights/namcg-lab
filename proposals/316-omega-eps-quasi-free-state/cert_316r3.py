"""Out-of-repo compile certificate for the ROUND-3 payload of package 316.

Run from the repository root:

    python -I proposals/316-omega-eps-quasi-free-state/cert_316r3.py

Unlike cert_316r2.py this script does NOT read a pre-computed POST file: build_316r3.py
writes nothing but the payload, so POST is recomputed here from PRE and the payload bytes
by an independent slice, cross-checked against the sha256 recorded in
build_316r3_output.txt.  It then copies namcg-book7.tex, chapters/, bib/, figs/,
frontmatter/ and the graphics into a scratch directory OUTSIDE the repository,
overwrites chapters/appH-microscopic-proofs.tex with those POST bytes, runs
pdflatex; bibtex; pdflatex; pdflatex, and requires

  * rc = 0 on every pdflatex pass,
  * 0 undefined citations, 0 undefined references, 0 multiply-defined labels,
  * 0 Overfull \\hbox wider than 2.0pt (the build_check threshold, live since item 130),
  * every PDF text probe found in the compiled PDF,
  * a clean `git diff --check` in a throwaway repository, with an injected
    trailing-space control that MUST fire (a control that cannot fail is not a control).

The scratch trees are removed afterwards.  No repository file is written.
"""
import hashlib
import os
import re
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))

import payload_kit as kit  # noqa: E402

TARGET = 'chapters/appH-microscopic-proofs.tex'
ANCHOR_LINE = 3089

# ------------------------------------------------------------------ recompute POST

pre = open(os.path.join(ROOT, TARGET), 'rb').read()
payload = open(os.path.join(HERE, 'payload_316r3.tex'), 'rb').read()

print('PRE   %s  %d B' % (hashlib.sha256(pre).hexdigest(), len(pre)))
print('INS   %s  %d B  CRLF=%d' % (hashlib.sha256(payload).hexdigest(), len(payload),
                                   payload.count(b'\r\n')))

anchor = pre.split(b'\r\n')[ANCHOR_LINE - 1]
assert anchor.startswith(b'\\paragraph{Overall sign of the tree-level transfer'), anchor
assert pre.count(anchor) == 1, 'anchor must occur exactly once'
i = pre.index(anchor)
assert pre[i - 4:i] == b'\r\n\r\n', 'anchor must be preceded by a CRLF blank line'
assert payload.endswith(b'\r\n\r\n'), 'payload must end CRLF CRLF for the blank-line join'
assert b'\n' not in payload.replace(b'\r\n', b''), 'payload has a bare LF'
assert pre.count(payload) == 0, 'payload already present in PRE'

# independent recomputation: slice, not replace
post = pre[:i] + payload + pre[i:]
assert post == pre.replace(anchor, payload + anchor, 1), 'slice/replace disagreement'
assert len(post) == len(pre) + len(payload), 'byte accounting'
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:], 'POST differs outside the insertion'
assert post.count(anchor) == 1 and post.count(payload) == 1
nlp, nlq = pre.count(b'\r\n'), post.count(b'\r\n')
assert nlq == nlp + payload.count(b'\r\n'), 'line accounting'
nb_pre = sum(1 for l in pre.split(b'\r\n') if l.startswith(b'\\paragraph{'))
nb_post = sum(1 for l in post.split(b'\r\n') if l.startswith(b'\\paragraph{'))
assert nb_post == nb_pre + 1, 'paragraph-block accounting'
print('POST  %s  %d B  delta +%d' % (hashlib.sha256(post).hexdigest(), len(post), len(post) - len(pre)))
print('POST lines %d (+%d), paragraph blocks %d -> %d (+1)'
      % (len(post.split(b'\r\n')), nlq - nlp, nb_pre, nb_post))

# cross-check against the sha256 the build recorded, parsed out of its own output file
rec = open(os.path.join(HERE, 'build_316r3_output.txt'), 'rb').read().decode('utf-8', 'replace')
m = re.search(r'POST  sha256 ([0-9a-f]{64})\s+(\d+) B', rec)
assert m, 'no POST sha256 recorded in build_316r3_output.txt'
print('build recorded POST %s %s B -> %s'
      % (m.group(1), m.group(2),
         'MATCH' if (m.group(1) == hashlib.sha256(post).hexdigest()
                     and int(m.group(2)) == len(post)) else 'MISMATCH'))
assert m.group(1) == hashlib.sha256(post).hexdigest(), 'POST sha256 disagrees with the build record'
assert int(m.group(2)) == len(post), 'POST size disagrees with the build record'

# the r2 payload must NOT be what gets compiled, and the r3 payload must carry the fixes
r2 = open(os.path.join(HERE, 'payload_316r2.tex'), 'rb').read()
assert post.count(r2) == 0, 'the round-2 payload leaked into POST'
assert b'Hilbert--Schmidt' not in payload and b'one-particle metric' not in payload, 'M1 gloss present'
assert b'third preceding paragraph' not in payload, 'B1 ordinal referent present'
assert not re.search(rb'(?:the|this|that|next|the last|the second|the third)\s+preceding\s+paragraph',
                     payload), 'an ordinal backward reference survived in the payload'
assert b'the paragraph on the slice, the momenta and' in payload, 'B2 topic referent missing'

# ------------------------------------------------------------------ compile certificate

# Probes: strings that occur in the payload and nowhere else in the compiled source.
# Short, hyphenation-resistant; each is verified present in the POST bytes above by the
# guards in build_316r3.py.
probes = [
    'the paragraph on the slice',      # B2 topic-based referent (new in r3)
    'to leading order on the range',   # m1 sharpening (new in r3)
    'the mean of the number operator',  # E2b mean-number statement
    'within half a lattice spacing',    # M2 one-dimensional refinement statement
]
for pr in probes:
    b = pr.encode('utf-8')
    assert b in post, 'probe not in POST: %r' % pr
    assert b not in pre, 'probe already in PRE, so a PDF hit would not prove the payload rendered: %r' % pr
print('probes: %d, each present in POST and absent from PRE' % len(probes))

scratch = os.path.join(tempfile.gettempdir(), 'namcg-316-cert-r3')
assert not os.path.normcase(scratch).startswith(os.path.normcase(ROOT)), 'scratch must be outside the repo'
ok, lines = kit.compile_cert(scratch, {TARGET: post}, probes=probes, fail_pt=2.0, tag='316r3')
print('CERT_RESULT ' + ('PASS' if ok else 'FAIL'))
sys.exit(0 if ok else 1)