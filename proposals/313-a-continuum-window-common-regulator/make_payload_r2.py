"""Package 313 r2 generator (review-r1 F1-F5 wording fixes): PRE pin, canonical splice of one Problem A paragraph before the Missing step,
payload_kit guards with positive controls, package guards with their own positive controls, spliced copy and
POST pin. Writes only inside this proposal folder.
Run from the repository root:
    python proposals/313-a-continuum-window-common-regulator/make_payload_r2.py
"""
import os
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

HERE = 'proposals/313-a-continuum-window-common-regulator'
APPH, BIB = 'chapters/appH-microscopic-proofs.tex', 'bib/namcg.bib'
PIN = ('8869d13d2e836d4040e0dabbedf4f9289af40ea5', 1769625)
ANCHOR = b'\\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\\ref{sec:ch17-done}:'
CLOSER = b'They do not derive Assumption~\\ref{ass:dictionary}, and this paragraph does not close Problem~A.\r\n\r\n'
PREV_CLOSE = (b'the reconstruction remains an input.\r\nThey do not derive Assumption~\\ref{ass:dictionary}, '
              b'and this paragraph does not close Problem~A.\r\n\r\n')

pre = pk.read(APPH, sha1=PIN[0], length=PIN[1])
bib = open(BIB, 'rb').read()
print('PRE   %s sha1 %s %d B' % (APPH, pk.sha1(pre), len(pre)))
print('bib   sha1 %s %d B (unchanged; IKKT1997 present: %s)' % (pk.sha1(bib), len(bib), b'@article{IKKT1997,' in bib))
assert b'@article{IKKT1997,' in bib
keys = pk.bib_keys(bib)
assert pre.count(ANCHOR) == 1
# the anchor is preceded by the item-223 paragraph (one-loop self-energy with the ten-dimensional content)
i = pre.find(ANCHOR)
assert pre[:i].endswith(PREV_CLOSE), 'anchor not preceded by the item-223 closer'
j = pre.rfind(b'\\paragraph{', 0, i)
assert pre[j:].startswith(b'\\paragraph{The one-loop self-energy at the constant block with the content of the ten-dimensional matrix model'), pre[j:j + 120]
print('anchor: count 1, PRE line %d, preceded by item-223 paragraph (PRE line %d)' % (pk.line_of(pre, i), pk.line_of(pre, j)))

psrc = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()
payload = pk.to_crlf_payload(psrc)
cfg = pk.GuardConfig(closer=CLOSER, closer_token=b'this paragraph does not close Problem~A', cite_keys=keys)
pk.check_payload(payload, cfg)
diff = pk.escape_survival(psrc, payload)
assert not diff, diff
print('escape survival: OK (%d backslash commands)' % len(re.findall(rb'\\[A-Za-z]+', payload)))

post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)

# ---------------------------------------------------------------- package guards (each with a positive control)
STATUS_RX = rb'(?m)^.*(?:Status:|Priority:|Completion:).*$'


def g_status(a, b):
    return re.findall(STATUS_RX, a) == re.findall(STATUS_RX, b)


def g_crlf(b):
    return re.search(rb'(?<!\r)\n', b) is None and re.search(rb'\r(?!\n)', b) is None


def g_noeps(b):
    # notation guard: the payload must not reuse \epsilon (item 219's coupling constant) or a bare s as a variable
    return re.search(rb'\\epsilon', b) is None and re.search(rb'\\mathrm ds\b', b) is None


def g_labels(b):
    return re.findall(rb'\\label\{', b) == []


def g_one_closer(b):
    return b.count(b'this paragraph does not close Problem~A') == 1


ok = dict(status=g_status(pre, post), crlf=g_crlf(post), noeps=g_noeps(payload), nolabel=g_labels(payload),
          closer=g_one_closer(payload), accounting=len(post) == len(pre) + len(payload),
          slice=post[:i] + post[i + len(payload):] == pre and post[i:i + len(payload)] == payload)
print('GUARD ' + ' '.join('%s=%s' % kv for kv in ok.items()))
assert all(ok.values())
sl = re.findall(STATUS_RX, post)
assert not g_status(pre, post.replace(sl[0], sl[0] + b' X', 1)); print('CTRL-FIRED status-line')
assert not g_crlf(post.replace(b'\r\n', b'\n', 1)); print('CTRL-FIRED bare-lf')
assert not g_noeps(payload + b'\\(\\epsilon\\)'); print('CTRL-FIRED epsilon-notation')
assert not g_noeps(payload + b'\\mathrm ds'); print('CTRL-FIRED ds-notation')
assert not g_labels(payload + b'\\label{x}'); print('CTRL-FIRED new-label')
assert not g_one_closer(payload + payload); print('CTRL-FIRED single-closer')
print('status lines unchanged: %d' % len(sl))

# ---------------------------------------------------------------- r2 guards (review-r1 F1-F5), each with a positive control
R2_REQUIRED = [b'w_i\\) times', b'|\\theta_1\\theta_2|', b'\\(\\mathrm e^{-tH_i}\\) is not trace class',
               b'give formally, since these integrals diverge separately at small',
               b'the reflection positivity of the two-point function of the transverse components, and not that of the measure']
R2_FORBIDDEN = [b'\\theta_1\\theta_2)', b'its two-point part', b'\\operatorname{Tr}\\mathrm e^{-tH_i}\\) is not trace class',
                b'the species sum of these vanishes']


def g_r2(b):
    want = {b'|\\theta_1\\theta_2|': 2}
    return all(b.count(x) == want.get(x, 1) for x in R2_REQUIRED) and not any(x in b for x in R2_FORBIDDEN)


assert g_r2(payload); print('GUARD r2-wording=True (required %d, forbidden %d)' % (len(R2_REQUIRED), len(R2_FORBIDDEN)))
assert b'|\\theta_1\\theta_2|' in post and b'w_i\\) times' in post
assert not g_r2(payload.replace(b'w_i\\) times', b'times', 1)); print('CTRL-FIRED r2-missing-wi')
assert not g_r2(payload.replace(b'|\\theta_1\\theta_2|', b'\\theta_1\\theta_2', 1)); print('CTRL-FIRED r2-unsigned-density')
assert not g_r2(payload + b'its two-point part'); print('CTRL-FIRED r2-vague-two-point')
assert not g_r2(payload.replace(b'give formally, ', b'give ', 1)); print('CTRL-FIRED r2-formally')
psrc1 = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
assert not g_r2(pk.to_crlf_payload(psrc1)); print('CTRL-FIRED r2-on-r1-payload')

labels = pk.chapter_labels()
refs = sorted(set(re.findall(rb'\\(?:ref|eqref)\{([^}]*)\}', payload)))
for lab in refs:
    assert lab in labels, lab
print('refs resolved: %s' % [r.decode() for r in refs])
print('cites: %s' % sorted(set(x.decode() for x in re.findall(rb'\\cite(?:\[[^\]]*\])?\{([^}]*)\}', payload))))

open(os.path.join(HERE, 'appH-spliced-r2.tex'), 'wb').write(post)
print('INS   sha1 %s %d B CRLF=%d' % (pk.sha1(payload), len(payload), payload.count(b'\r\n')))
print('POST  %s sha1 %s %d B -> %s/appH-spliced-r2.tex' % (APPH, pk.sha1(post), len(post), HERE))
print('GENERATOR OK')
