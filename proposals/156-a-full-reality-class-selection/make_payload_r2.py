# make_payload_r2.py -- item 156 r2 payload guard + canonical splice (uses scripts/payload_kit.py).
# Run from anywhere:  python -I make_payload_r2.py
import io, os, re, sys
FOLDER = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(FOLDER, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

OUT = []
def log(s):
    print(s); OUT.append(s)

src = io.open(os.path.join(FOLDER, 'payload_src_r2.tex'), 'rb').read()
assert b'\r' not in src, 'payload_src_r2.tex must be LF'
p = pk.to_crlf_payload(src)
diff = pk.escape_survival(src, p)
assert diff == {}, 'escape-survival mismatch: %r' % diff
log('ESCAPE-SURVIVAL-OK src/payload backslash-command multisets equal')

CLOSER = b'do not close Problem~A.\r\n\r\n'
TOKEN = b'do not close Problem~A.'
# Pins: exact token counts in the r2 payload (kit regex semantics, tok(?![A-Za-z])).
TOKS = {b'\\bar': 4, b'\\sigma': 15, b'\\alpha': 5, b'\\neq': 2, b'\\varphi': 3,
        b'\\tau': 2, b'\\theta': 4, b'\\nu': 1, b'\\hat': 4}
for tok, n in TOKS.items():
    got = len(re.findall(re.escape(tok) + b'(?![A-Za-z])', p))
    assert got == n, 'token pin %r: got %d expected %d' % (tok, got, n)
log('TOKEN-PINS-OK ' + repr({k.decode('latin-1'): v for k, v in TOKS.items()}))

# r2 changes the token counts vs r1 ({bar:4, sigma:11->15, alpha:5, neq:2, varphi:2->3,
# tau:2, theta:3->4, nu:1, hat:4}); pin the delta explicitly so an accidental revert trips.
assert TOKS[b'\\sigma'] == 15 and TOKS[b'\\varphi'] == 3 and TOKS[b'\\theta'] == 4
EXTRA = [
    ('ban-hash-form', rb'W\s*\\?#'),
    ('ban-CWC', rb'CWC'),
    ('ban-even-in', rb'(?i)\beven in\b'),
    ('ban-WWW', rb'WWW'),
    ('ban-status-tokens', rb'Status:|Priority:|Completion:|CRITICAL PATH|PROGRAMME CONDITIONAL'),
    ('ban-ref-cite', rb'\\(ref|eqref|autoref|cref|cite)'),
    ('ban-assumption', rb'ass:dictionary'),
    ('ban-sheets-index', rb'sheet index'),
    ('ban-puncture', rb'puncture'),
]
cfg = pk.GuardConfig(start=b'\\paragraph{', closer=CLOSER, closer_token=TOKEN,
                     ascii_only=True, max_inline=90, token_counts=dict(TOKS),
                     extra_forbidden=EXTRA)
pk.check_payload(p, cfg)   # guards CLEAN + all standard positive controls FIRE, else raises
FIRED = 0
def ctrl(name, mutated, expect):
    global FIRED
    bad = pk.guards(mutated, cfg)
    if any(b == expect or b.startswith(expect) for b in bad):
        FIRED += 1; log('CTRL-FIRED ' + name)
    else:
        raise SystemExit('CTRL-DEAD ' + name + ' guards=' + repr(bad))

INJECT = {'ban-hash-form': b'W \\# ', 'ban-CWC': b'CWC ', 'ban-even-in': b' even in ',
          'ban-WWW': b'WWW ', 'ban-status-tokens': b'Status: ', 'ban-ref-cite': b'\\ref{x} ',
          'ban-assumption': b'ass:dictionary ', 'ban-sheets-index': b'sheet index ',
          'ban-puncture': b'puncture '}
for name, rx in EXTRA:
    ctrl(name + '-injected', pk._inject(p, INJECT[name]), name)
ctrl('token-count-bar-corrupted', p.replace(b'\\bar W', b'\\barx W', 1), 'token-count:')
ctrl('token-count-varphi-revert-to-r1', p.replace(b'\\varphi', b'\\varph', 1), 'token-count:')
ctrl('closer-token-duplicated', p[:-len(CLOSER)] + TOKEN + b' ' + CLOSER, 'closer-count')

pre = pk.read(os.path.join('chapters', 'appH-microscopic-proofs.tex'),
              sha1='687abc1b2d2fea7151441f2f98599b46958d4f4c', length=1002844)
log('PRE-OK appH sha1 %s %d B' % (pk.sha1(pre), len(pre)))
anchor = b'\\paragraph{Missing step.}\r\nAn error-controlled identification'
assert pre.count(anchor) == 1 and pre.count(b'\\paragraph{Missing step.}') == 9
assert pre.count(TOKEN) == 7
post = pk.splice_before(pre, anchor, p)
i = pre.index(anchor)
assert post == pre[:i] + p + pre[i:]
assert post.count(anchor) == 1 and post.count(p) == 1 and post.count(TOKEN) == 8
log('CLOSER-DATA-OK 7 -> 8 (delta +1)')
pk.splice_report(pre, p, post, anchor)
log('ANCHOR-OK unique at PRE byte %d, line %d; bare paragraph line 9x' % (i, pk.line_of(pre, i)))
oi = os.path.join(FOLDER, 'insert-r2.tex')
io.open(oi, 'wb').write(p)
log('WROTE ' + oi + ' sha1 %s %d B' % (pk.sha1(p), len(p)))
op = os.path.join(FOLDER, 'appH-spliced-r2.tex')
io.open(op, 'wb').write(post)
log('WROTE ' + op + ' sha1 %s %d B' % (pk.sha1(post), len(post)))
log('CTRL-CUSTOM = %d / %d (standard controls counted by check_payload)' % (FIRED, len(EXTRA) + 3))
io.open(os.path.join(FOLDER, 'make_payload_r2.out'), 'wb').write(
    ('\n'.join(OUT) + '\n').encode())
print('DONE')
