#!/usr/bin/env python3
"""Item 252 generator: one new paragraph in chapters/appH-microscopic-proofs.tex, spliced
immediately before the unique anchor line of the paragraph on the interface-deformed cone operator
(pure insertion, canonical kit splice). Run from the repository root:

    python proposals/252-b-stationarity-derivation/gen_payload_252.py
"""
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

DIR = 'proposals/252-b-stationarity-derivation/'
PRE_SHA1 = 'fc20cb3a9474460171788328fc63ee75102df0d5'
PRE_LEN = 1403744
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
print('PRE   sha1 %s  %d B' % (pk.sha1(pre), len(pre)))
src = open(DIR + 'payload_src_r1.tex', 'rb').read()
assert b'\r' not in src, 'payload source must be LF'
payload = pk.to_crlf_payload(src)

cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME\r\nCONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open',
                     labels=pk.chapter_labels())
pk.check_payload(payload, cfg)

# backslash-survival guard for the commands this payload depends on (item-144 lesson), with control
NEED = [b'\\operatorname{Tr}', b'\\varepsilon', b'\\tilde P_n', b'\\Pi_c', b'\\Pi_b', b'\\lambda',
        b'\\mathbb I', b'\\LUV', b'\\tfrac', b'\\partial_n^2', b'\\ref{ass:EE}', b'\\rho_D']
def survival(p):
    return [t for t in NEED if t not in p]
assert survival(payload) == [], survival(payload)
corrupt = payload.replace(b'\\rho', b'\rho')
assert survival(corrupt) != [], 'backslash-survival control did not fire'
print('CTRL backslash-survival FIRED (\\rho -> CR+ho corruption detected)')

# no line of the payload repeats the recorded criterion as a claim about the normalised class:
# the hyperplane/criterion/family must be attributed to "the class as written"
i = payload.index(b'The hyperplane')
assert b'class as written' in payload[i:i + 400], 'attribution of the recorded criterion missing'
ctrl = payload[:i] + payload[i:i + 400].replace(b'class as written', b'class') + payload[i + 400:]
assert b'class as written' not in ctrl[i:i + 400], 'attribution control did not fire'
print('CTRL attribution guard FIRED')

# the payload carries no new label and exactly one status closer
assert payload.count(b'\\label{') == 0
assert payload.count(b'PROGRAMME') == 1

post = pk.splice_before(pre, ANCHOR, payload)
j = pre.index(ANCHOR)
assert post == pre[:j] + payload + pre[j:]
print('ANCHOR unique at PRE line %d' % pk.line_of(pre, j))
print('INS   sha1 %s  %d B  %d CRLF' % (pk.sha1(payload), len(payload), payload.count(b'\r\n')))
print('POST  sha1 %s  %d B  (= PRE + INS: %s)' % (pk.sha1(post), len(post), len(post) == len(pre) + len(payload)))
print('POST payload lines %d-%d, anchor moves to %d' % (pk.line_of(post, j), pk.line_of(post, j + len(payload)) - 1,
                                                        pk.line_of(post, j + len(payload))))
open(DIR + 'appH-spliced.tex', 'wb').write(post)
open(DIR + 'payload_r1_crlf.tex', 'wb').write(payload)
print('GEN OK')
