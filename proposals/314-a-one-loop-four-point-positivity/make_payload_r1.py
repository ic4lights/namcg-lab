"""Package 314 r1 generator: PRE pin, canonical splice of one Problem A paragraph before the Missing step (after item 224),
payload_kit guards with positive controls, package guards with their own positive controls, spliced copy and POST pin.
Writes only inside this proposal folder.  Run from the repository root:
    python proposals/314-a-one-loop-four-point-positivity/make_payload_r1.py
"""
import os, re, sys
sys.path.insert(0, 'scripts')
import payload_kit as pk

HERE = 'proposals/314-a-one-loop-four-point-positivity'
APPH, BIB = 'chapters/appH-microscopic-proofs.tex', 'bib/namcg.bib'
PIN = ('030cad22f36e441ad83d24351421df3898d5085e', 1777989)
ANCHOR = b'\\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\\ref{sec:ch17-done}:'
CLOSER = b'They do not derive Assumption~\\ref{ass:dictionary}, and this paragraph does not close Problem~A.\r\n\r\n'
PREV_CLOSE = (b'beyond the two-point function at one loop the reconstruction remains an input.\r\n'
              b'They do not derive Assumption~\\ref{ass:dictionary}, and this paragraph does not close Problem~A.\r\n\r\n')

pre = pk.read(APPH, sha1=PIN[0], length=PIN[1])
bib = open(BIB, 'rb').read()
print('PRE   %s sha1 %s %d B' % (APPH, pk.sha1(pre), len(pre)))
assert b'@article{IKKT1997,' in bib
print('bib   sha1 %s %d B (unchanged; IKKT1997 present)' % (pk.sha1(bib), len(bib)))
keys = pk.bib_keys(bib)
assert pre.count(ANCHOR) == 1
i = pre.find(ANCHOR)
assert pre[:i].endswith(PREV_CLOSE), 'anchor not preceded by the item-224 closer'
j = pre.rfind(b'\\paragraph{', 0, i)
assert pre[j:].startswith(b'\\paragraph{The one-loop self-energy at the constant block with a common proper-time cut-off'), pre[j:j + 120]
print('anchor: count 1, PRE line %d, preceded by item-224 paragraph (PRE line %d)' % (pk.line_of(pre, i), pk.line_of(pre, j)))

psrc = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
payload = pk.to_crlf_payload(psrc)
cfg = pk.GuardConfig(closer=CLOSER, closer_token=b'this paragraph does not close Problem~A', cite_keys=keys)
pk.check_payload(payload, cfg)
diff = pk.escape_survival(psrc, payload)
assert not diff, diff
print('escape survival: OK (%d backslash commands)' % len(re.findall(rb'\\[A-Za-z]+', payload)))

post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)

STATUS_RX = rb'(?m)^.*(?:Status:|Priority:|Completion:).*$'
def g_status(a, b): return re.findall(STATUS_RX, a) == re.findall(STATUS_RX, b)
def g_crlf(b): return re.search(rb'(?<!\r)\n', b) is None and re.search(rb'\r(?!\n)', b) is None
def g_noeps(b):
    # item 220 uses \epsilon as its coupling and item 223 uses s for the spinor size: the sign vector is \chi
    return re.search(rb'\\epsilon', b) is None and re.search(rb'\\varepsilon', b) is None
def g_labels(b): return re.findall(rb'\\label\{', b) == []
def g_one_closer(b): return b.count(b'this paragraph does not close Problem~A') == 1
# scope guards: the payload must not claim positivity of the measure or a decided rotation form
FORBID = [rb'rotation form[^.]*is nonnegative', rb'measure is reflection positive', rb'positive-type', rb'(?<!not )\bclose[sd]? Problem']
REQUIRE = [b'not computed here', b'decided by the tree terms', b'(numerical, values on these families only)',
           b'Hence \\(\\Gamma^{(4)}<0\\) on every such wave']
def g_scope(b): return not any(re.search(x, b) for x in FORBID) and all(b.count(x) == 1 for x in REQUIRE)

ok = dict(status=g_status(pre, post), crlf=g_crlf(post), noeps=g_noeps(payload), nolabel=g_labels(payload),
          closer=g_one_closer(payload), scope=g_scope(payload), accounting=len(post) == len(pre) + len(payload),
          slice=post[:i] + post[i + len(payload):] == pre and post[i:i + len(payload)] == payload)
print('GUARD ' + ' '.join('%s=%s' % kv for kv in ok.items()))
assert all(ok.values())
sl = re.findall(STATUS_RX, post)
assert not g_status(pre, post.replace(sl[0], sl[0] + b' X', 1)); print('CTRL-FIRED status-line')
assert not g_crlf(post.replace(b'\r\n', b'\n', 1)); print('CTRL-FIRED bare-lf')
assert not g_noeps(payload + b'\\(\\epsilon\\)'); print('CTRL-FIRED epsilon-notation')
assert not g_labels(payload + b'\\label{x}'); print('CTRL-FIRED new-label')
assert not g_one_closer(payload + payload); print('CTRL-FIRED single-closer')
assert not g_scope(payload + b' the measure is reflection positive.'); print('CTRL-FIRED scope-overclaim')
assert not g_scope(payload.replace(b'not computed here', b'computed here', 1)); print('CTRL-FIRED scope-missing-open-step')
assert not g_scope(payload + b' This closes Problem~A.'); print('CTRL-FIRED scope-closure')
print('status lines unchanged: %d' % len(sl))

labels = pk.chapter_labels()
refs = sorted(set(re.findall(rb'\\(?:ref|eqref)\{([^}]*)\}', payload)))
for lab in refs: assert lab in labels, lab
print('refs resolved: %s' % [r.decode() for r in refs])
print('cites: %s' % sorted(set(x.decode() for x in re.findall(rb'\\cite(?:\[[^\]]*\])?\{([^}]*)\}', payload))))
open(os.path.join(HERE, 'appH-spliced-r1.tex'), 'wb').write(post)
print('INS   sha1 %s %d B CRLF=%d' % (pk.sha1(payload), len(payload), payload.count(b'\r\n')))
print('POST  %s sha1 %s %d B -> %s/appH-spliced-r1.tex' % (APPH, pk.sha1(post), len(post), HERE))
print('GENERATOR OK')
