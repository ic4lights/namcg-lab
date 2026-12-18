"""Item 221 r2: insert-only conditional paragraph in appH recording the solution space of the LINEAR
P_*-system on the rotation-invariant class (the P_*-uniqueness analogue of appH L2706) and the
ghost-operator scope answer.  r2 revision (gatekeeper review-r1 Finding 1): payload sentences 4-5
replaced VERBATIM by the review's corrected snippet (scoped uniqueness conclusion + bounded
structural chain); the only other changes here are the r2 output filenames and the new verbatim /
escape-survival guards below (original preserved as splice221_r1-original.py).  TeX backslash is
written as '@' and converted with bytes([92]); the only literal backslashes in this file are in the
anchor construction via T().  The payload text lives in payload_src_r1.tex (read as bytes, converted
by payload_kit.to_crlf_payload).  Every guard ships a positive control that must FIRE.  Writes
appH-spliced-r2.tex (POST) and splice-r2.txt (edit table) into this folder only.
Run from the repository root:
    python proposals/221-b-pstar-linear-solution-space/splice221_r1.py
"""
import hashlib, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

BS = bytes([92])
T = lambda s: s.encode('ascii').replace(b'@', BS)
# PRE pin: appH LIVE post-220 (re-verified this session)
PRE_SHA, PRE_LEN = '3f7c099ffbae130675450651a73239d2b54e95ff', 1337535
pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA, length=PRE_LEN)

# insert-before anchor: the unique \paragraph opening the order-LUV^2 locality paragraph.
# POST-220 this paragraph sits at L2732 (the former L2725 anchor shifted +7 when item 220 integrated);
# the item-221 payload is inserted immediately before it, i.e. immediately after the item-220 paragraph.
ANCHOR = T('@paragraph{Order @(@LUV^2@): locality of the coupling on the replica cover and the '
           'Gauss-law edge sector of the connection sector (conditional; not closure).}')
assert pre.count(ANCHOR) == 1, ('anchor count in PRE', pre.count(ANCHOR))

payload_src = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
payload = pk.to_crlf_payload(payload_src)
# payload must end with the scoped status sentence + blank line (paragraph separation before the anchor)
CLOSER = b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n'
assert payload.endswith(CLOSER), 'payload does not end with the scoped status closer'
# insert-only: the payload text is not already present
assert pre.count(payload) == 0, 'payload already present in PRE'

# ---- r2 Finding-1 guards: the review's corrected snippet is applied verbatim ----
# the scoped uniqueness conclusion and the bounded structural chain must each occur exactly once ...
SCOPED = [b'holds within this polynomial class at the computed degrees',
          b'the extension of the coupling step beyond these polynomial profiles is not established here',
          b'The same conclusion is structural within this class:']
# ... and the r1 unscopec phrasings must be gone.  Teeth: the r1 original payload fails this guard.
UNSCOPEC = [b'holds in this class:', b'The same conclusion is structural:']
for ph in SCOPED:
    assert payload.count(ph) == 1, ('scoped phrase count', ph, payload.count(ph))
for ph in UNSCOPEC:
    assert payload.count(ph) == 0, ('unscopec phrase survived', ph)
orig_src = open(os.path.join(HERE, 'payload_src_r1-original.tex'), 'rb').read()
orig_payload = pk.to_crlf_payload(orig_src)
assert any(orig_payload.count(ph) != 1 for ph in SCOPED) \
    and any(orig_payload.count(ph) != 0 for ph in UNSCOPEC), \
    'positive control FAILED: the r1 payload passed the scoping guard'
# escape survival source -> payload (item-144 class), with an escape-eaten control that must fire
diff = pk.escape_survival(payload_src, payload)
assert not diff, ('escape survival source->payload', diff)
ctrl_eaten = pk.escape_survival(payload_src, payload.replace(b'\\delta', b'delta'))
assert ctrl_eaten, 'positive control FAILED: escape-eaten payload passed escape_survival'

cfg = pk.GuardConfig(start=b'\\paragraph{', closer=CLOSER, closer_token=b'Problem~B remains open',
                     ascii_only=True, max_inline=90, closure_check=True, escape_checks=True)
pk.check_payload(payload, cfg)   # hygiene guards + every injected positive control; raises on failure

post = pk.splice_before(pre, ANCHOR, payload, require_blank_before=True)

# ---- POST accounting and teeth ----
assert post.count(ANCHOR) == 1, 'anchor must still occur exactly once'
assert post.count(payload) == 1, 'payload must occur exactly once in POST'
assert len(post) == len(pre) + len(payload), ('splice byte accounting', len(post), len(pre), len(payload))
# the scoped status sentence count rises by exactly one (the payload adds its own closer)
STATUS = b'Problem~B remains open and PROGRAMME CONDITIONAL.'
assert post.count(STATUS) == pre.count(STATUS) + 1, ('status-sentence count', post.count(STATUS), pre.count(STATUS))
# the payload lands strictly between the item-220 paragraph and the order-LUV^2 anchor
i_item220 = post.index(b'connection-sector conditions and the Dirichlet-to-Neumann comparison')
i_pay = post.index(payload)
i_anchor = post.index(ANCHOR)
assert i_item220 < i_pay < i_anchor, ('payload placement', i_item220, i_pay, i_anchor)
# backslash survival: every backslash command in the payload survives into POST unchanged
cmds_pay = {}
for m in re.finditer(rb'\\[A-Za-z]+', payload):
    cmds_pay[m.group(0)] = cmds_pay.get(m.group(0), 0) + 1
cmds_post = {}
for m in re.finditer(rb'\\[A-Za-z]+', post):
    cmds_post[m.group(0)] = cmds_post.get(m.group(0), 0) + 1
for c, n in cmds_pay.items():
    assert cmds_post.get(c, 0) >= n, ('backslash command lost', c)
# the mirrored count-2 phrase: the payload deliberately mirrors the recorded appH L2706 wording, so
# the phrase occurs exactly twice in POST (payload once + recorded L2706 once)
MIRROR = b'the scalar, connection and ghost operators are all'
assert post.count(MIRROR) == 2, ('mirror phrase count in POST', post.count(MIRROR))
# inline-math delimiters balance in the payload span
assert payload.count(b'\\(') == payload.count(b'\\)'), ('inline-math unbalanced', payload.count(b'\\('), payload.count(b'\\)'))
# EOL / BOM / control bytes
assert not post.startswith(bytes([0xEF, 0xBB, 0xBF])), 'BOM'
assert post.count(b'\r\n') == pre.count(b'\r\n') + payload.count(b'\r\n'), 'CRLF count'
assert len(re.findall(rb'(?<!\r)\n', post)) == len(re.findall(rb'(?<!\r)\n', pre)), 'bare LF introduced'
assert all(32 <= c < 127 or c in (13, 10) for c in payload), 'control or non-ascii byte in payload'
# positive control for the splice teeth: a deliberately wrong anchor must NOT be found
assert pre.count(T('@paragraph{Order @(@LUV^2@): locality of the coupling on the replica cover XX')) == 0
# positive control for the guards: a payload violating max_inline must be rejected
bad = payload + b'\\(' + b'x' * 200 + b'\\)' + CLOSER
try:
    pk.check_payload(bad, cfg)
    raise SystemExit('positive control FAILED: over-long inline math was accepted')
except AssertionError:
    pass

open(os.path.join(HERE, 'appH-spliced-r2.tex'), 'wb').write(post)
rep = pk.splice_report(pre, payload, post, ANCHOR)
rep_txt = rep if isinstance(rep, str) else ('\n'.join(rep) if isinstance(rep, list) else rep.decode('utf-8'))
with open(os.path.join(HERE, 'splice-r2.txt'), 'w', encoding='utf-8', newline='\n') as f:
    f.write(rep_txt)
print('PRE  sha1 %s %d B' % (pk.sha1(pre), len(pre)))
print('POST sha1 %s %d B (delta %+d)' % (pk.sha1(post), len(post), len(post) - len(pre)))
print('payload %d B; backslash cmds in payload: %d distinct; anchor count POST %d; status count %d->%d'
      % (len(payload), len(cmds_pay), post.count(ANCHOR), pre.count(STATUS), post.count(STATUS)))
print('SPLICE221 OK')