# make_payload_r1.py -- item 154 r1 payload generator (run from the repo root):
#   python -I proposals/154-a-odd-q-extension-selection/make_payload_r1.py
# Pins PRE (sha1 + bytes; aborts on drift), normalizes the LF payload source to a
# CRLF payload, runs the payload_kit hygiene guards with their injected positive
# controls plus item-154 extra guards with their own controls, splices before the
# unique "Missing step." anchor, checks POST = PRE + INS by slicing, and writes
# insert-r1.tex and appH-spliced-r1.tex. The compile certificate is run as a
# separate command (printed at the end). Touches only this proposal folder.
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
ANCHOR = b'\r\n'.join([b'\\paragraph{Missing step.}', b'An error-controlled identification'])
CLOSER = b'they do not close Problem~A.\r\n\r\n'
CLOSER_TOKEN = b'they do not close Problem~A'

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_BYTES)
print('PRE pin OK: sha1 %s, %d B' % (pk.sha1(pre), len(pre)))

src = open(os.path.join(FOLDER, 'payload_src_r1.tex'), 'rb').read()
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

post = pk.splice_before(pre, ANCHOR, payload)
assert len(post) == len(pre) + len(payload)
assert post.count(ANCHOR) == 1 and post.count(payload) == 1
open(os.path.join(FOLDER, 'insert-r1.tex'), 'wb').write(payload)
open(os.path.join(FOLDER, 'appH-spliced-r1.tex'), 'wb').write(post)
print('wrote insert-r1.tex (%d B) and appH-spliced-r1.tex (%d B)' % (len(payload), len(post)))
pk.splice_report(pre, payload, post, ANCHOR)
print('TOTAL-CTRL-FIRED=%d (kit %d + extras %d + escape-survival 1)' % (kit_fired + extra_fired + 1, kit_fired, extra_fired))
print('cert command (run from repo root, scratch dir outside the repository):')
print('  python -I scripts/payload_kit.py cert C:/Users/redgi/scratch-154-cert '
      'chapters/appH-microscopic-proofs.tex=proposals/154-a-odd-q-extension-selection/appH-spliced-r1.tex '
      '--probe "Extension-selection tests on the symmetric odd member" --probe "unbounded above and below"')
