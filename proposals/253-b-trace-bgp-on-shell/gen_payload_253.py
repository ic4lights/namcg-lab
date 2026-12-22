#!/usr/bin/env python3
"""Item 253 generator, round 1: one insertion into chapters/appH-microscopic-proofs.tex.

  E1 (insertion) payload_src_r1.tex (LF source -> CRLF) spliced immediately before the unique anchor line
                 \\paragraph{The interface-deformed cone operator (model classification; not closure).}
                 i.e. directly after the item-252 paragraph on the normalisation of the conical-contact class.

POST is recomputed independently by slicing. Writes appH-spliced-r1.tex (the spliced file for the compile
certificate) and payload_r1_crlf.tex into the proposal folder only. Run from the repository root:

    python proposals/253-b-trace-bgp-on-shell/gen_payload_253.py
"""
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

DIR = 'proposals/253-b-trace-bgp-on-shell/'
PRE_SHA1 = '0dc6d437120c7cfbb92c6105a7d52646d00b4443'
PRE_LEN = 1410190
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
print('PRE   sha1 %s  %d B' % (pk.sha1(pre), len(pre)))
labels = pk.chapter_labels()

src = open(DIR + 'payload_src_r1.tex', 'rb').read()
assert b'\r' not in src, 'payload source must be LF'
payload = pk.to_crlf_payload(src)
cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME\r\nCONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', labels=labels)
print('[E1] kit guards')
pk.check_payload(payload, cfg)

# ---------------------------------------------------------------- extra guards, each with a positive control
NEED = [b'\\operatorname{Tr}', b'\\varepsilon', b'\\Gamma_1', b'\\delta X', b'\\delta J', b'\\otimes',
        b'\\xi', b'\\tfrac12', b'\\tfrac1n', b'\\rho_D^n', b'\\eqref{eq:Smatrix}', b'\\ref{ass:EE}',
        b'\\hat X^\\mu', b'\\partial_\\varepsilon S_D', b'\\langle', b'\\rangle', b'\\bigl', b'\\bigr',
        b'\\neq0', b'\\ln\\det']


def survival(p):
    return [t for t in NEED if t not in p]


assert survival(payload) == [], survival(payload)
assert pk.escape_survival(src, payload) == {}, pk.escape_survival(src, payload)
bad = payload.replace(b'\\rho', b'\rho')
assert survival(bad) != [] and pk.escape_survival(src, bad) != {}, 'backslash control dead'
print('CTRL backslash-survival FIRED (\\rho -> CR+ho corruption detected)')
bad2 = payload.replace(b'\\langle', b'\tlangle')
assert survival(bad2) != [], 'tab control dead'
print('CTRL backslash-survival FIRED (\\langle -> TAB+langle corruption detected)')

# (b) no status-label wording inside the payload beyond the single closing status sentence
LABELWORDS = [b'CRITICAL PATH', b'Status:', b'Priority:', b'Completion:', b'DERIVED']
def labelhits(p):
    return [w for w in LABELWORDS if w in p]
assert labelhits(payload) == [], labelhits(payload)
assert labelhits(payload + b'Status: OPEN') != [], 'label-word control dead'
print('CTRL label-words FIRED on injected "Status: OPEN"')
assert payload.count(b'PROGRAMME') == 1
assert (payload + b'PROGRAMME').count(b'PROGRAMME') == 2
print('CTRL single-PROGRAMME FIRED on injected duplicate')

# (c) no \label, no \cite (no bib change)
assert b'\\label{' not in payload and b'\\cite' not in payload
assert b'\\label{' in payload + b'\\label{x}'
print('CTRL no-label/no-cite FIRED on injected \\label{x}')

# (d) every display is closed and the payload has exactly 4 displays
opens, closes = payload.count(b'\\['), payload.count(b'\\]')
assert opens == closes == 4, (opens, closes)
assert (payload + b'\\[').count(b'\\[') != (payload + b'\\[').count(b'\\]')
print('CTRL display-balance FIRED on injected unclosed \\[')

# (e) no body line longer than 120 bytes in the source (the \paragraph heading line is exempt)
longest = max(len(l) for l in src.split(b'\n')[1:])
assert longest <= 120, longest
assert max(len(l) for l in (src + b'x' * 130).split(b'\n')) > 120
print('CTRL source-line-length FIRED on injected 130-byte line; longest source line = %d' % longest)

# ---------------------------------------------------------------- splice (kit) and independent POST
post = pk.splice_before(pre, ANCHOR, payload)
i = pre.index(ANCHOR)
post_slice = pre[:i] + payload + pre[i:]
assert post == post_slice
assert pk.sha1(post) == pk.sha1(post_slice)
assert len(post) == PRE_LEN + len(payload)
# reversibility
assert post[:i] + post[i + len(payload):] == pre
# the Problem B status passage is byte-intact
status = (b'Status: OPEN. Priority: CRITICAL PATH. Completion:\r\nPROGRAMME CONDITIONAL. The first-law identity '
          b'is established, but\r\nthe stationarity condition for the tensor block is not derived.')
assert pre.count(status) == 1 and post.count(status) == 1
pk.splice_report(pre, payload, post, ANCHOR)
print('POST independently recomputed by slicing: MATCH')
open(DIR + 'payload_r1_crlf.tex', 'wb').write(payload)
open(DIR + 'appH-spliced-r1.tex', 'wb').write(post)
print('wrote payload_r1_crlf.tex sha1 %s  %d B' % (pk.sha1(payload), len(payload)))
print('wrote appH-spliced-r1.tex sha1 %s  %d B' % (pk.sha1(post), len(post)))
