"""Out-of-repo compile certificate for the ROUND-2 payload of package 317.

Run from the repository root:

    python -I proposals/317-shale-closed-form-growth-control/cert_317r2.py

gen_317r2.py writes nothing but the payload, so POST is recomputed here from PRE and the
payload bytes by an INDEPENDENT slice (not by kit.splice_before), cross-checked against the
sha256 recorded in gen_317r2_output.txt.  The script then copies namcg-book7.tex, chapters/,
bib/, figs/, frontmatter/ and the graphics into a scratch directory OUTSIDE the repository,
overwrites chapters/appH-microscopic-proofs.tex with those POST bytes, runs
pdflatex; bibtex; pdflatex; pdflatex, and requires

  * rc = 0 on every pdflatex pass,
  * 0 undefined citations, 0 undefined references, 0 multiply-defined labels,
  * 0 Overfull \\hbox wider than 2.0pt (the build_check threshold, live since item 130),
  * every PDF text probe found in the compiled PDF (each probe is present in POST and
    absent from PRE, so a hit proves the payload rendered and not some earlier text),
  * a clean `git diff --check` in a throwaway repository, with an injected trailing-space
    control that MUST fire.

It also re-checks the round-2 specific text invariants (F1 heading verbatim, no workflow
metadata, the tightened hypothesis, no UV-cutoff claim) on the POST bytes.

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
ANCHOR_LINE = 3124
APP_SHA = 'a9fad86c12d1333284b09478d7d31b7edb715187f4d6d1e1d1da3e378d13b417'
CRLF = b'\r\n'

pre = open(os.path.join(ROOT, TARGET), 'rb').read()
payload = open(os.path.join(HERE, 'payload_317r2.tex'), 'rb').read()

assert hashlib.sha256(pre).hexdigest() == APP_SHA, 'PRE pin moved: %s' % hashlib.sha256(pre).hexdigest()
print('PRE   sha256 %s  %d B  CRLF=%d' % (APP_SHA, len(pre), pre.count(CRLF)))
print('INS   sha256 %s  %d B  CRLF=%d'
      % (hashlib.sha256(payload).hexdigest(), len(payload), payload.count(CRLF)))

anchor = pre.split(CRLF)[ANCHOR_LINE - 1]
assert anchor.startswith(b'\\paragraph{Overall sign of the tree-level transfer'), anchor
assert pre.count(anchor) == 1, 'anchor must occur exactly once'
i = pre.index(anchor)
assert pre[i - 4:i] == CRLF + CRLF, 'anchor must be preceded by a blank line'
assert payload.endswith(CRLF + CRLF), 'payload must end CRLF CRLF for the blank-line join'
assert b'\n' not in payload.replace(CRLF, b''), 'payload has a bare LF'
assert b'\r' not in payload.replace(CRLF, b''), 'payload has a bare CR'
assert pre.count(payload) == 0, 'payload already present in PRE'

post = pre[:i] + payload + pre[i:]                      # independent slice
assert post == pre.replace(anchor, payload + anchor, 1), 'slice/replace disagreement'
assert len(post) == len(pre) + len(payload), 'byte accounting'
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:], 'POST differs outside the insertion'
assert post.count(anchor) == 1 and post.count(payload) == 1
nlp, nlq = pre.count(CRLF), post.count(CRLF)
assert nlq == nlp + payload.count(CRLF), 'line accounting'
nb_pre = sum(1 for l in pre.split(CRLF) if l.startswith(b'\\paragraph{'))
nb_post = sum(1 for l in post.split(CRLF) if l.startswith(b'\\paragraph{'))
assert nb_post == nb_pre + 1, 'paragraph-block accounting'
POST_SHA = hashlib.sha256(post).hexdigest()
print('POST  sha256 %s  %d B  CRLF=%d  delta +%d'
      % (POST_SHA, len(post), nlq, len(post) - len(pre)))
print('POST lines %d (+%d), paragraph blocks %d -> %d (+1)'
      % (len(post.split(CRLF)), nlq - nlp, nb_pre, nb_post))

rec = open(os.path.join(HERE, 'gen_317r2_output.txt'), 'rb').read().decode('utf-8', 'replace')
m = re.search(r'POST  sha256 ([0-9a-f]{64})\s+(\d+) B', rec)
assert m, 'no POST sha256 recorded in gen_317r2_output.txt'
assert m.group(1) == POST_SHA and int(m.group(2)) == len(post), \
    'POST disagrees with the generator record: %s %s vs %s %d' % (m.group(1), m.group(2), POST_SHA, len(post))
print('generator recorded POST %s %s B -> MATCH' % (m.group(1), m.group(2)))
mp = re.search(r'payload ([0-9a-f]{64})\s+(\d+) B, (\d+) CRLF', rec)
assert mp and mp.group(1) == hashlib.sha256(payload).hexdigest() and int(mp.group(2)) == len(payload), \
    'payload disagrees with the generator record'
print('generator recorded payload %s %s B -> MATCH' % (mp.group(1), mp.group(2)))

# ------------------------------------------------- round-2 text invariants on POST

head = (b'\\paragraph{Closed form of the first-order mean number and its spectral\r\n'
        b'positivity (finite-size identity; growth still uncontrolled; not closure).}')
assert post.count(head) == 1, 'the F1 heading is not present verbatim exactly once'
assert b'(package 317;' not in post and b'established identity; growth still uncontrolled).' not in post, \
    'the round-1 heading survived'
assert not re.search(rb'(?i)\b(package|proposal)\b', payload), 'workflow metadata in the payload'
assert b'be positive definite,\r\nso that \\(\\Delta_\\Pi^{-1/2}\\) exists, as in the identity above.' in post, \
    'the tightened hypothesis is not present verbatim'
assert b'positive definite on' not in payload, 'the untightened hypothesis survived'
assert not re.search(rb'(?i)\b(UV|ultraviolet)\b', payload), 'a UV-cutoff claim entered the payload'
assert post.count(b'or orders beyond the first.') >= 1, 'scope closer missing'
print('round-2 text invariants on POST: OK')

# ------------------------------------------------- compile certificate

# 'exists, as in the identity above' was the first choice for the tightened hypothesis but it
# straddles a page break in the compiled book: pdftotext interleaves the running head
# ("322 L. Status of the Open Problems") between "the" and "identity", so the probe missed
# although the sentence renders (observed in certdbg_317r2_output.txt).  The probe below is
# the contiguous first fragment of the same sentence, which lies before the break.
probes = [
    'be positive definite,',                         # tightened hypothesis (new in r2)
    'admits no cancellation at leading order',       # bounded no-cancellation statement
    'does not control the refinement growth',        # scope denial
    'finite-size identity; growth still uncontrolled',   # the corrected heading
]
for pr in probes:
    b = pr.encode('utf-8')
    assert b in post, 'probe not in POST: %r' % pr
    assert b not in pre, 'probe already in PRE, so a PDF hit would not prove the payload rendered: %r' % pr
print('probes: %d, each present in POST and absent from PRE' % len(probes))

scratch = os.path.join(tempfile.gettempdir(), 'namcg-317-cert-r2')
assert not os.path.normcase(scratch).startswith(os.path.normcase(ROOT)), 'scratch must be outside the repo'
ok, lines = kit.compile_cert(scratch, {TARGET: post}, probes=probes, fail_pt=2.0, tag='317r2')
print('CERT_RESULT ' + ('PASS' if ok else 'FAIL'))
sys.exit(0 if ok else 1)