# -*- coding: ascii -*-
# Generator for item 155 r1 payload. Run from the REPO ROOT:
#   python -I proposals/155-a-matrix-side-measure/make_payload_r1.py
# Pins the live appH PRE bytes, builds the CRLF payload from payload_src_r1.tex
# (no escaping: bytes are read verbatim, escape_survival proves it), runs the
# payload_kit guard suite plus its controls, adds package-specific injected
# controls for the banned-token/ref/closer guards, splices at the unique
# two-line Missing-step anchor, verifies byte accounting, and writes
# appH-spliced-r1.tex. Prints PRE/INS/POST lines for the reproduction pack.

import os
import sys

ROOT = os.path.abspath(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk                      # noqa: E402

FOLD = os.path.join(ROOT, 'proposals', '155-a-matrix-side-measure')
PRE_SHA = 'e24431f60c4c7d703be16c04d2d94c33fe1b0afa'
PRE_LEN = 1000541
ANCHOR = (rb'\paragraph{Missing step.}' + pk.CRLF + rb'An error-controlled identification')

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA, length=PRE_LEN)
print('LIVE-APP-PIN-OK', PRE_SHA, PRE_LEN)
assert pre.count(ANCHOR) == 1, 'anchor count %d' % pre.count(ANCHOR)
print('ANCHOR-UNIQUE-OK byte', pre.index(ANCHOR))

src = open(os.path.join(FOLD, 'payload_src_r1.tex'), 'rb').read()
assert b'\r' not in src, 'source must be LF'
payload = pk.to_crlf_payload(src)
diff = pk.escape_survival(src, payload)
assert not diff, 'escape survival diff: %r' % (diff,)
print('ESCAPE-SURVIVAL-OK')

cfg = pk.GuardConfig(
    closer=rb'do not close Problem~A.' + pk.CRLF + pk.CRLF,
    closer_token=rb'do not close Problem~A.',
    labels=set(),                 # payload must carry no \ref at all
    cite_keys=set(),              # payload must carry no \cite at all
    token_counts={rb'\paragraph': 1},
    extra_forbidden=[
        ('forbid-status',     rb'Status:'),
        ('forbid-priority',   rb'Priority:'),
        ('forbid-completion', rb'Completion:'),
        ('forbid-critpath',   rb'CRITICAL PATH'),
        ('forbid-progcond',   rb'PROGRAMME CONDITIONAL'),
        ('forbid-ref',        rb'\\ref\{'),
        ('forbid-cite',       rb'\\cite'),
        ('forbid-label',      rb'\\label\{'),
    ],
)
pk.check_payload(payload, cfg)   # kit guards + kit positive controls; raises on any failure

def inj(b):
    return payload[:-2] + b + payload[-2:]

def expect(name, token, label):
    bad = pk.guards(inj(token), cfg)
    ok = name in bad
    print('CTRL-%s %s (%r in %r)' % ('FIRED' if ok else 'DEAD', label, name, bad[:4]))
    assert ok, label

expect('non-ascii', b'\xc3\xa9 x', 'injected UTF-8 byte')
expect('forbid-status', rb' Status: OPEN. ', 'banned Status: token')
expect('forbid-priority', rb' Priority: HIGH. ', 'banned Priority: token')
expect('forbid-completion', rb' Completion: DONE. ', 'banned Completion: token')
expect('forbid-critpath', rb' CRITICAL PATH ', 'banned CRITICAL PATH token')
expect('forbid-progcond', rb' PROGRAMME CONDITIONAL ', 'banned PROGRAMME CONDITIONAL token')
expect('label:ass:dictionary', rb' \ref{ass:dictionary} ', 'injected ref')
expect('new-label', rb' \label{kit-x} ', 'injected label')
expect('closer-count', b' ' + cfg.closer_token + b'. ', 'duplicated closer')
expect('long-inline', b' \\(' + b'a+' * 46 + b'a\\) ', 'over-long inline math')
expect('token-count:\\paragraph', rb' \paragraph{dup} ', 'doubled paragraph token')
expect('process-language', b' as proposed ', 'process language')
expect('closure-claim', b' Problem~B is now solved. ', 'closure claim')
m = payload.replace(cfg.closer_token, b'CLOSES IT')
ok = 'closer' in pk.guards(m, cfg)
print('CTRL-%s closer-tail removed' % ('FIRED' if ok else 'DEAD'))
assert ok

post = pk.splice_before(pre, ANCHOR, payload)
i = pre.index(ANCHOR)
assert post == pre[:i] + payload + pre[i:], 'splice identity failed'
assert len(post) == len(pre) + len(payload)
assert post.count(ANCHOR) == 1 and post.count(payload) == 1
print('SPLICE-IDENTITY-OK ANCHOR-BYTE %d' % i)
out = os.path.join(FOLD, 'appH-spliced-r1.tex')
open(out, 'wb').write(post)
print('PRE  sha1 %s %d B' % (pk.sha1(pre), len(pre)))
print('INS  sha1 %s %d B' % (pk.sha1(payload), len(payload)))
print('POST sha1 %s %d B' % (pk.sha1(post), len(post)))
print('WRITTEN', out)
print('DONE')
