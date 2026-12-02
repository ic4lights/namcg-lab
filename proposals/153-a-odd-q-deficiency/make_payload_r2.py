# -*- coding: ascii -*-
# Item 153 r2 payload generator. Builds the CRLF payload from payload_src_r2.tex (the r1 bytes with
# the review-r1 finding-1 sentence replaced; see diff_payload_r1_r2.py), re-hashes the LIVE appH and
# STOPS on pin drift, runs the canonical payload_kit guards with all injected positive controls, adds
# r2-specific survival controls for the new bytes (Gamma, big, big, and the non-letter command that
# the kit escape-survival regex does not see), the closer reword/deletion controls and the join
# control, splices before the unique Missing step anchor of the LIVE appH, and writes insert-r2.tex
# and appH-spliced-r2.tex with the PRE/INS/POST byte accounting.
# This source contains NO backslash literals (built via BS) so the bytes cannot be mangled in transit.
# Re-run (repo root):
#   python -I proposals/153-a-odd-q-deficiency/make_payload_r2.py
import sys, re, hashlib

HERE = 'C:/Users/redgi/Projects/namcg-lab@gpu/proposals/153-a-odd-q-deficiency'
ROOT = 'C:/Users/redgi/Projects/namcg-lab@gpu'
sys.path.insert(0, ROOT + '/scripts')
import payload_kit as pk

BS = chr(92)
CRLF = bytes([13, 10])
CRLFCRLF = bytes([13, 10, 13, 10])

def T(s):
    return (BS + s).encode('ascii')

REL = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = '4784a654933237b123c49a1b3b25c42e6f875fe2'
PRE_LEN = 991682
SRC_SHA1 = '4f3de999816d716b823f86320dcfb8558dbd5436'
SRC_LEN = 3746
ANCHOR = T('paragraph{Missing step.}') + CRLF + b'An error-controlled identification'
CLOSER = b'they do not close Problem~A.' + CRLFCRLF
CLOSER_TOKEN = b'boundary-type'   # single body token, not the heading: the kit control
# injects at the first space after byte 12, which lands inside the heading


def h(b):
    return hashlib.sha1(b).hexdigest()

pre = pk.read(REL, sha1=PRE_SHA1, length=PRE_LEN)   # live re-hash; raises on drift (STOP)
print('PASS PRE: live appH matches the r1 pin (no tree drift): %s / %d B' % (PRE_SHA1, PRE_LEN))
assert pre.count(b'Odd powers of') == 0, 'heading token already present in PRE'
src = open(HERE + '/payload_src_r2.tex', 'rb').read()
assert h(src) == SRC_SHA1 and len(src) == SRC_LEN, \
    'payload_src_r2.tex drifted from the build-time pin: %s / %d B' % (h(src), len(src))
print('PASS src pin: payload_src_r2.tex %s / %d B' % (SRC_SHA1, SRC_LEN))
assert src.endswith(b'\n\n'), 'payload source must end with a blank line (CRLFCRLF join)'
payload = pk.to_crlf_payload(src)
naive = len(src) + src.count(LFC := bytes([10]))
print('naive LF->CRLF of src = %d B ; canonical payload = %d B ; delta %+d B' % (naive, len(payload), len(payload) - naive))

cfg = pk.GuardConfig(start=T('paragraph{'), closer=CLOSER, closer_token=CLOSER_TOKEN,
                     labels=set(),            # payload carries no ref/eqref targets
                     cite_keys=set(),         # payload carries no citations
                     ascii_only=True, allow_new_labels=False, max_inline=90,
                     token_counts={T('kappa'): 1, T('mu'): 7, T('nu'): 8,
                                   T('lambda'): 27, T('sigma'): 9})
pk.check_payload(payload, cfg)          # raises unless guards CLEAN and all controls FIRE
print('check_payload: guards CLEAN, all injected controls FIRED')

bodies = re.findall(re.escape(T('(')) + b'(.*?)' + re.escape(T(')')), payload, re.S)
print('PASS inline: longest backslash-paren inline body is %d B (guard limit 90)' % max(len(b) for b in bodies))

diff = pk.escape_survival(src, payload)
assert diff == {}, 'escape survival failed: %r' % diff
print('PASS escape_survival(src, payload): equal command multisets over the FULL r2 bytes')
ctl = pk.escape_survival(src, payload.replace(T('nu'), b'XU', 1))
assert ctl, 'escape_survival nu control did not fire'
print('CTRL-FIRED escape_survival control (nu mangled): %r' % ctl)
ctlG = pk.escape_survival(src, payload.replace(T('Gamma'), b'Xamma', 1))
assert ctlG, 'escape_survival Gamma control did not fire'
print('CTRL-FIRED escape_survival control (new command Gamma mangled): %r' % ctlG)

# raw-count survival incl. the non-letter command \! that the kit letter-regex cannot see
for t in (T('Gamma'), T('bigl'), T('bigr'), T('!')):
    assert src.count(t) == payload.count(t) and payload.count(t) >= 1, t
print('PASS raw-count: Gamma/bigl/bigr/backslash-! counts equal src vs payload (nonzero: %s)' %
      [payload.count(t) for t in (T('Gamma'), T('bigl'), T('bigr'), T('!'))])
for t in (T('Gamma'), T('bigl'), T('bigr'), T('!')):
    mut = payload.replace(t, b'X', 1)
    assert src.count(t) != mut.count(t)
    print('CTRL-FIRED raw-count control: dropping one %s breaks the src/payload equality' %
          t.decode('ascii').replace(BS, 'BS'))

# closer guard: canonical closer + one token; reword and deletion of the closer sentence must block
assert payload.endswith(CLOSER) and payload.count(CLOSER_TOKEN) == 1
rw = payload.replace(b'they do not close Problem~A.', b'they agree with the open problems.', 1)
assert 'closer' in pk.guards(rw, cfg), 'closer reword control did not block'
print('CTRL-FIRED closer guard: reworded closer sentence is rejected')
cut = payload[:payload.rindex(b'These are exact')] + CRLFCRLF
assert 'closer' in pk.guards(cut, cfg), 'closer deletion control did not block'
print('CTRL-FIRED closer guard: deleted closer sentence is rejected')

# join guard: payload must end closer + CRLFCRLF (positive control: strip two bytes, require fire)
badpl = payload[:-2]
try:
    pk.splice_before(pre, ANCHOR, badpl)
    fired_join = False
except AssertionError:
    fired_join = True
assert fired_join, 'closer blank-line guard control did not fire'
print('CTRL-FIRED join-guard control: payload without CRLFCRLF rejected by splice_before')

post = pk.splice_before(pre, ANCHOR, payload)
assert len(post) == len(pre) + len(payload), (len(post), len(pre), len(payload))
assert post.count(CLOSER_TOKEN) == 1
assert post.count(T('paragraph{Missing step.}')) == pre.count(T('paragraph{Missing step.}'))
i = post.index(payload)
assert post[i - 4:i] == CRLFCRLF and post[i + len(payload):i + len(payload) + 4] != bytes([13, 10, 13, 10, 13, 10])
print('PASS join: blank line before payload, single blank line before the anchor')
open(HERE + '/insert-r2.tex', 'wb').write(payload)
open(HERE + '/appH-spliced-r2.tex', 'wb').write(post)
for f in ('payload_src_r2.tex', 'insert-r2.tex', 'appH-spliced-r2.tex'):
    d = open(HERE + '/' + f, 'rb').read()
    print('FILE %s %s %d B' % (f, h(d), len(d)))
pk.splice_report(pre, payload, post, ANCHOR)
print('WROTE insert-r2.tex and appH-spliced-r2.tex')
