# make_payload_r2.py -- item 154 r2 payload generator (run from the repo root):
#   python -I proposals/154-a-odd-q-extension-selection/make_payload_r2.py
# Same structure as make_payload_r1.py: pins PRE (sha1 + bytes; aborts on drift),
# normalizes the LF payload source to a CRLF payload, runs the payload_kit hygiene
# guards with their injected positive controls plus item-154 extra guards with their
# own controls, splices before the unique "Missing step." anchor, checks POST =
# PRE + INS by slicing, and writes insert-r2.tex and appH-spliced-r2.tex.
# r2 additions (round-2 findings): token_counts pins for the new tokens (\ne, \in,
# the \{3Q,Q/2\} set notation, the (s,sigma) sheet token) with injected controls,
# backslash-survival controls for the new commands (item-144 lesson), an
# inline-group drop control and a brace-escape-loss control (all must fire),
# absence/presence assertions for the three r1->r2 edit spans, and the closer-
# token record PRE 3 -> POST 4 (finding 5). Touches only this proposal folder.
import io
import os
import sys
from contextlib import redirect_stdout

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
FOLDER = os.path.join(ROOT, 'proposals', '154-a-odd-q-extension-selection')
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk                                                  # noqa: E402

PRE_SHA1 = '37d26e1cc9ed9d98843416183675c86d4b362874'
PRE_BYTES = 995450
SRC2_SHA1 = '70d44d20dcef01bc793d561b8bfffe0736243384'
ANCHOR = b'\r\n'.join([b'\\paragraph{Missing step.}', b'An error-controlled identification'])
CLOSER = b'they do not close Problem~A.\r\n\r\n'
CLOSER_TOKEN = b'they do not close Problem~A'

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_BYTES)
print('PRE pin OK: sha1 %s, %d B' % (pk.sha1(pre), len(pre)))
if pre.count(CLOSER_TOKEN) != 3:
    raise SystemExit('closer-token PRE count changed: %d (expected 3)' % pre.count(CLOSER_TOKEN))
print('CLOSER-TOKEN PRE count = 3 (finding-5 record input)')

src = open(os.path.join(FOLDER, 'payload_src_r2.tex'), 'rb').read()
if pk.sha1(src) != SRC2_SHA1:
    raise SystemExit('payload_src_r2.tex pin mismatch: %s' % pk.sha1(src))
if b'\r' in src:
    raise SystemExit('payload source must be LF-only')
payload = pk.to_crlf_payload(src)
diff = pk.escape_survival(src, payload)
if diff:
    raise SystemExit('backslash survival failed: %r' % diff)
print('ESCAPE-SURVIVAL-OK (backslash-command multiset src == payload)')
if pk.escape_survival(b'\\rho x', b'x') == {}:
    raise SystemExit('escape-survival control is dead')
print('CTRL-FIRED escape-survival (synthetic dropped-command mutation detected)')

cfg = pk.GuardConfig(start=b'\paragraph{', closer=CLOSER, closer_token=CLOSER_TOKEN,
                     token_counts={b'\\ne': 1, b'\\in': 2, rb'\{3Q,Q/2\}': 1, rb'\((s,\sigma)\)': 1, rb'\(2Q\)': 1},
                     extra_forbidden=[('no-cite', rb'\\cite'),
                                      ('no-ref-or-label', rb'\\(?:label|ref|eqref|autoref|cref)\{'),
                                      ('no-status-label', rb'(?:OPEN|CRITICAL PATH|PROGRAMME CONDITIONAL|DERIVED)'),
                                      ('no-at-sign', rb'@')])
buf = io.StringIO()
try:
    with redirect_stdout(buf):
        pk.check_payload(payload, cfg)
finally:
    kit_out = buf.getvalue()
print(kit_out, end='')
kit_lines = kit_out.splitlines()
if not any(l.startswith('payload guards: CLEAN') for l in kit_lines):
    raise SystemExit('kit guards not CLEAN')
dead = [l for l in kit_lines if l.startswith('CTRL-DEAD')]
if dead:
    raise SystemExit('dead kit controls: %r' % dead)
kit_fired = sum(1 for l in kit_lines if l.startswith('CTRL-FIRED'))

extras = [('no-cite', rb'\cite{X}'), ('no-ref-or-label', rb'\ref{q}'),
          ('no-status-label', rb'OPEN'), ('no-at-sign', rb'@')]
extra_fired = 0
for name, inj in extras:
    mut = payload.replace(b'Krein', inj + b'Krein', 1)
    if mut == payload:
        raise SystemExit('extra control injection point missing: ' + name)
    if name not in pk.guards(mut, cfg):
        raise SystemExit('dead extra guard: ' + name)
    extra_fired += 1
    print('CTRL-FIRED %s' % name)
if 'no-cite' in pk.guards(payload, cfg) or 'no-status-label' in pk.guards(payload, cfg):
    raise SystemExit('extra guard fires on clean payload')

# r2 new-token controls (item-144 lesson: every hygiene/teeth control needs an
# injected mutation proving it fires). Each entry: (name, mutated bytes, guard, src-level?)
new_ctrl = [
    ('tc-ne-removed', payload.replace(rb'\(u+v\ne0\)', rb'\(u+v=0\)', 1), 'token-count:\\ne', 'p'),
    ('tc-in-removed', payload.replace(rb'\in\{3Q,Q/2\}', rb'=\{3Q,Q/2\}', 1), 'token-count:\\in', 'p'),
    ('tc-set-brace-removed', payload.replace(rb'\{3Q,Q/2\}', rb'Q/2', 1),
     'token-count:\\{3Q,Q/2\\}', 'p'),
    ('tc-sheet-token-removed', payload.replace(rb'\((s,\sigma)\)', rb'\sigma', 1),
     'token-count:\\((s,\\sigma)\\)', 'p'),
    ('esc-sigma-power-dropped', pk.to_crlf_payload(src.replace(rb'\sigma^{m+1}', rb's^{m+1}', 1)),
     'ESCAPE', 'p'),
    ('esc-ne-dropped', pk.to_crlf_payload(src.replace(rb'\(u+v\ne0\)', rb'\(u+v=0\)', 1)),
     'ESCAPE', 'p'),
    ('q-witness-inline-dropped', payload.replace(rb'\(2Q\)', rb'2Q', 1), 'token-count:\\(2Q\\)', 'p'),
    ('brace-escape-half-lost', payload.replace(rb'\{3Q,Q/2\}', rb'{3Q,Q/2\}', 1), 'brace-balance', 'p'),
]
new_fired = 0
for name, mut, guard, _lvl in new_ctrl:
    if mut == payload and guard != 'ESCAPE':
        raise SystemExit('control injection point missing: ' + name)
    if guard == 'ESCAPE':
        if not pk.escape_survival(src, mut):
            raise SystemExit('dead control (survival blind): ' + name)
    elif guard not in pk.guards(mut, cfg):
        raise SystemExit('dead control: ' + name)
    new_fired += 1
    print('CTRL-FIRED %s' % name)
# teeth sanity: none of these guards complains about the CLEAN payload
clean_bad = pk.guards(payload, cfg)
for name, mut, guard, _lvl in new_ctrl:
    if guard != 'ESCAPE' and guard in clean_bad:
        raise SystemExit('guard %s fires on clean payload' % guard)

# r1->r2 span bookkeeping (findings 1, 6, 7): old spans absent, authorized new spans present
old_spans = [b'which is real and at every point of the chart takes both signs',
             b'complementary half-lines of \\(\\sigma\\)',
             b'would commute with all multiplications']
new_spans = [b'which is real, and takes both signs at every point off the single point',
             b'complementary sets of positive measure in \\((s,\\sigma)\\)',
             b'lie in the commutant of the MASA of \\(\\sigma\\)-multiplications']
for o in old_spans:
    if o in payload:
        raise SystemExit('r1 span survived into r2 payload: %r' % o[:50])
for nsp in new_spans:
    if payload.count(nsp) != 1:
        raise SystemExit('authorized r2 span missing: %r' % nsp[:50])
print('SPAN-BOOKKEEPING-OK (3 old spans absent, 3 authorized spans present once)')

post = pk.splice_before(pre, ANCHOR, payload)
assert len(post) == len(pre) + len(payload)
assert post.count(ANCHOR) == 1 and post.count(payload) == 1
if post.count(CLOSER_TOKEN) != 4:
    raise SystemExit('closer-token POST count %d (expected 4, finding-5 record)' % post.count(CLOSER_TOKEN))
print('CLOSER-TOKEN PRE 3 -> POST 4 (finding-5 record verified)')
open(os.path.join(FOLDER, 'insert-r2.tex'), 'wb').write(payload)
open(os.path.join(FOLDER, 'appH-spliced-r2.tex'), 'wb').write(post)
print('wrote insert-r2.tex (%d B) and appH-spliced-r2.tex (%d B)' % (len(payload), len(post)))
pk.splice_report(pre, payload, post, ANCHOR)
print('TOTAL-CTRL-FIRED=%d (kit %d + extras %d + escape-survival 1 + new-token %d)'
      % (kit_fired + extra_fired + 1 + new_fired, kit_fired, extra_fired, new_fired))
print('cert command (run from repo root, scratch dir outside the repository):')
print('  python -I scripts/payload_kit.py cert C:/Users/redgi/scratch-154-cert-r2 '
      'chapters/appH-microscopic-proofs.tex=proposals/154-a-odd-q-extension-selection/appH-spliced-r2.tex '
      '--probe "Extension-selection tests on the symmetric odd member" --probe "unbounded above and below"')
