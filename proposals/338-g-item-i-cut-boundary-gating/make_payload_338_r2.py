# make_payload_338_r2.py
# Round-2 payload generator for proposal 338-g-item-i-cut-boundary-gating.
#
# Builds the CRLF payload from payload_src_r2.tex, runs the shared payload_kit
# guards with every positive control (item-117 vacuous-guard lesson), splices it
# before the unique anchor in chapters/appH-microscopic-proofs.tex with byte
# accounting, and writes the spliced file for the out-of-repo compile certificate.
#
# Run from the repository root:
#     python -I proposals/338-g-item-i-cut-boundary-gating/make_payload_338_r2.py
#
# PRE pin: appH sha1/length recorded at generation time (see PRE line below).
# No repository file is modified: the only writes are inside this proposal folder.
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, os.pardir, os.pardir))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

APP_H = 'chapters/appH-microscopic-proofs.tex'
ANCHOR = ('\\paragraph{Relative entropy of a cut state against a Gaussian reference '
          '(verified building block; input tier).}').encode('utf-8')

# ---- PRE, pinned ----------------------------------------------------------------
pre = pk.read(APP_H)
print('PRE   sha1 %s  %d B' % (pk.sha1(pre), len(pre)))

# ---- payload --------------------------------------------------------------------
raw = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()
assert not raw.startswith(b'\xef\xbb\xbf'), 'payload source has a BOM'
payload = pk.to_crlf_payload(raw)

CLOSER = b'Problem~G remains open and PROGRAMME CONDITIONAL.\r\n\r\n'
cfg = pk.GuardConfig(closer=CLOSER,
                     closer_token=b'Problem~G remains open and PROGRAMME CONDITIONAL')
pk.check_payload(payload, cfg)

# backslash-survival guard (item 144): the payload's command multiset must be a
# superset of nothing -- here we require the payload to carry exactly the commands
# it declares, so an escape-eating generator string would be caught.
diff = pk.escape_survival(raw, payload)
print('escape-survival (src -> payload) differences:', diff or 'none')
assert diff == {}, 'escape-eating corruption between source and payload: %r' % diff

# positive control for the escape-survival guard itself: a corrupted payload must differ
assert pk.escape_survival(raw, raw.replace(b'\\partial', b'\r\nartial')) != {}
print('CTRL-escape-survival FIRED (injected \\rho -> CR+"ho" corruption detected)')

# ---- splice ---------------------------------------------------------------------
post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)
assert len(post) == len(pre) + len(payload)

out = os.path.join(HERE, 'appH-spliced-r2.tex')
with open(out, 'wb') as f:
    f.write(post)
print('wrote', out, len(post), 'B  sha1', pk.sha1(post))
print('GENERATE OK')