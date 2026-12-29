"""Out-of-repo compile certificate for the ROUND-2 payload of package 318.

Run from the repository root:

    python -I proposals/318-a-smooth-boundary-cut-growth/cert_318r2.py

build_318r2.py writes nothing but the payload, so POST is recomputed here from PRE and
the payload bytes by an independent slice, cross-checked against the sha256 recorded in
build_318r2_output.txt.  It then copies namcg-book7.tex, chapters/, bib/, figs/,
frontmatter/ and the graphics into a scratch directory OUTSIDE the repository,
overwrites chapters/appH-microscopic-proofs.tex with those POST bytes, runs
pdflatex; bibtex; pdflatex; pdflatex, and requires

  * rc = 0 on every pdflatex pass,
  * 0 undefined citations, 0 undefined references, 0 multiply-defined labels,
  * 0 Overfull \\hbox wider than 2.0pt (the build_check threshold, live since item 130),
  * every PDF text probe found in the compiled PDF (each probe verified present in the
    POST bytes and absent from every chapter file, so a PDF hit proves the payload
    rendered and not some other passage),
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
ANCHOR_LINE = 3147
ANCHOR_PREFIX = b'\\paragraph{Overall sign of the tree-level transfer'

# ------------------------------------------------------------------ recompute POST

pre = open(os.path.join(ROOT, TARGET), 'rb').read()
payload = open(os.path.join(HERE, 'payload_318r2.tex'), 'rb').read()

print('PRE   %s  %d B' % (hashlib.sha256(pre).hexdigest(), len(pre)))
print('INS   %s  %d B  CRLF=%d' % (hashlib.sha256(payload).hexdigest(), len(payload),
                                   payload.count(b'\r\n')))

anchor = pre.split(b'\r\n')[ANCHOR_LINE - 1]
assert anchor.startswith(ANCHOR_PREFIX), anchor[:90]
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
rec = open(os.path.join(HERE, 'build_318r2_output.txt'), 'rb').read().decode('utf-8', 'replace')
m = re.search(r'POST  sha256 ([0-9a-f]{64})\s+(\d+) B', rec)
assert m, 'no POST sha256 recorded in build_318r2_output.txt'
print('build recorded POST %s %s B -> %s'
      % (m.group(1), m.group(2),
         'MATCH' if (m.group(1) == hashlib.sha256(post).hexdigest()
                     and int(m.group(2)) == len(post)) else 'MISMATCH'))
assert m.group(1) == hashlib.sha256(post).hexdigest(), 'POST sha256 disagrees with the build record'
assert int(m.group(2)) == len(post), 'POST size disagrees with the build record'

# the round-2 corrections must be carried by the payload (review-r1 F1, F2, F3, D2)
assert b'35.7\\%' in payload, 'F1 even-n deficit figure missing'
assert b'measured in lattice sites' in payload, 'F2 unit convention missing'
assert b'growth data are conditional and numerical' in payload, 'CONDITIONAL/NUMERICAL scope missing'
assert b'identifies the mechanism' not in payload, 'D2 mechanism language present'
assert not re.search(rb'(?i)established[- ]numerical|derivation[- ]grade|essentially constant',
                     payload), 'a forbidden r1 phrase survived in the payload'
print('F1/F2/D2 correction checks: present and absent clauses all verified')

# ------------------------------------------------------------------ compile certificate

# Probes: strings that occur in the payload and in NO chapter file, so a PDF hit proves
# the payload rendered.  Plain words only (hyphenation- and whitespace-robust after the
# kit's flattening); each is verified present in POST and absent from PRE below.
probes = [
    'the complement profile leaves',              # F1 odd-n identity
    'Richardson extrapolation',                   # D3 closed-form extension
    'measured in lattice sites',                  # F2 unit convention
    'data are conditional and numerical',         # D2 scope classification
    'dictionary consuming only sharp regions',    # F8 conditional tension
]
for pr in probes:
    b = pr.encode('utf-8')
    assert b in post, 'probe not in POST: %r' % pr
    assert b not in pre, 'probe already in PRE: %r' % pr
print('probes: %d, each present in POST and absent from PRE' % len(probes))

scratch = os.path.join(tempfile.gettempdir(), 'namcg-318-cert-r2')
assert not os.path.normcase(scratch).startswith(os.path.normcase(ROOT)), 'scratch must be outside the repo'
ok, lines = kit.compile_cert(scratch, {TARGET: post}, probes=probes, fail_pt=2.0, tag='318r2')
print('CERT_RESULT ' + ('PASS' if ok else 'FAIL'))
sys.exit(0 if ok else 1)