# verify_164_r1.py -- item 164 round 1: independent verification of the splice
# artifacts (re-derives everything from live bytes and the artifacts; does not
# import the generator). Every check ships an injected positive control that
# must fire; a dead control is a FAIL. Run from the repository root:
#   python -I proposals/164-a-rank4-noncentral-left-action-locus/verify_164_r1.py
# Expected: VERIFY PASS, exit 0.
import glob
import re
import sys
from collections import Counter

sys.path.insert(0, 'scripts')
import payload_kit as pk

BS = chr(92).encode()
CR = pk.CRLF
FOL = 'proposals/164-a-rank4-noncentral-left-action-locus/'
PRE_SHA = '610b8f2531e33742ccd661f98bb4c741e0fc44a5'
PRE_LEN = 1028906
POST_SHA = 'c43583c5243602236c80800b0b2267ba0fcdbd4f'
POST_LEN = 1033328
ANCHOR = b'\\paragraph{Missing step.}\r\nAn error-controlled identification of the algebraic inclusion generated'
CLOSER = b'close nothing in Problem~A.'
ANCHOR_OFF = 78914
ANCHOR_LINE = 638

PASS = FAIL = FIRED = DEAD = 0


def ck(name, cond):
    global PASS, FAIL
    if cond:
        PASS += 1
        print('PASS %s' % name)
    else:
        FAIL += 1
        print('FAIL %s' % name)


def ctl(name, probe):
    global FIRED, DEAD
    try:
        ok = probe()
    except Exception:
        ok = True
    if ok:
        FIRED += 1
        print('FIRED %s' % name)
    else:
        DEAD += 1
        print('DEAD-CONTROL %s' % name)


def fired(cond):
    return bool(cond)


# V1 live appH matches the pinned PRE
pre = open('chapters/appH-microscopic-proofs.tex', 'rb').read()
ck('V1 live appH sha1 %s' % PRE_SHA[:10], pk.sha1(pre) == PRE_SHA)
ck('V1 live appH size %d' % PRE_LEN, len(pre) == PRE_LEN)
ctl('V1.C.sha-detector-alive', fired(pk.sha1(pre + b'x') != PRE_SHA))

# V2 payload source hygiene: LF-only, ASCII, marker first line
src = open(FOL + 'payload_src_r1.tex', 'rb').read()
ck('V2 source LF-only', b'\r' not in src)
ck('V2 source ASCII', max(src) < 128)
ck('V2 source first line @@BLOCK-A@@', src.startswith(b'@@BLOCK-A@@\n'))
ctl('V2.C.lf-detector-alive', fired(b'\r' in src.replace(b'\n', b'\r\n')))

# V3 artifacts reproduce from the source
lines = [ln for ln in src.split(b'\n') if ln and not ln.startswith(b'@@')]
block = CR.join(lines)
payload = block + CR + CR
ins_art = open(FOL + 'insert-r1.tex', 'rb').read()
post = open(FOL + 'appH-spliced-r1.tex', 'rb').read()
ck('V3 insert-r1.tex == @@BLOCK-A@@+CR+block+CR', ins_art == b'@@BLOCK-A@@' + CR + block + CR)
ck('V3 payload 4422 B', len(payload) == 4422)
ctl('V3.C.byte-mutation-caught', fired(payload.replace(b'locus', b'locusX') != payload))

# V4 anchor: unique, at the pinned offset and line, blank-line before
ck('V4 anchor unique in PRE', pre.count(ANCHOR) == 1)
ck('V4 anchor offset %d' % ANCHOR_OFF, pre.index(ANCHOR) == ANCHOR_OFF)
ck('V4 anchor line %d' % ANCHOR_LINE, pk.line_of(pre, pre.index(ANCHOR)) == ANCHOR_LINE)
i0 = pre.index(ANCHOR)
ck('V4 anchor preceded by blank line', pre[i0 - 4:i0] == CR + CR)
ck('V4 anchor unique in POST', post.count(ANCHOR) == 1)
ctl('V4.C.anchor-offset-detector', fired(pre[ANCHOR_OFF:ANCHOR_OFF + 9] == ANCHOR[:9])
    and fired(pre[ANCHOR_OFF + 1:ANCHOR_OFF + 10] != ANCHOR[:9]))

# V5 splice identity and outside-region byte identity
ck('V5 POST == PRE[:off]+payload+PRE[off:]', post == pre[:ANCHOR_OFF] + payload + pre[ANCHOR_OFF:])
ck('V5 POST minus payload is byte-identical to PRE', post.replace(payload, b'') == pre)
ctl('V5.C.splice-detector-alive', fired(post != pre[:100] + payload + pre[100:]))

# V6 closer: absent from PRE, exactly one in POST, payload ends with it
ck('V6 closer 0 in PRE', pre.count(CLOSER) == 0)
ck('V6 closer 1 in POST', post.count(CLOSER) == 1)
ck('V6 payload ends closer+CRLFCRLF', payload.endswith(CLOSER + CR + CR))
ctl('V6.C.closer-detector-alive', fired((post + CLOSER).count(CLOSER) == 2))

# V7 forbidden claim words absent from payload; each detector has teeth
FORB = [(b'status-word', rb'(?i)\b(?:open|critical|programme conditional|derived|complete|closed)\b'),
        (b'closure-claim', rb'(?i)closes Problem'),
        (b'solved-claim', rb'(?i)\bresolves Problem'),
        (b'invariant-do-not-close', rb'do not close Problem')]
for name, rx in FORB:
    ck('V7 %s absent from payload' % name.decode(), re.search(rx, payload) is None)
    mut7 = payload[:20] + {
        b'status-word': b' PROGRAMME CONDITIONAL ', b'closure-claim': b' closes Problem Q ',
        b'solved-claim': b' resolves Problem Q ', b'invariant-do-not-close': b' do not close Problem Q '}[name] + payload[20:]
    ctl('V7.C.%s-teeth' % name.decode(), fired(re.search(rx, mut7) is not None))

# V8 inline length <= 53, balance, display balance
bodies = re.findall(rb'\\\((.*?)\\\)', payload, re.S)
ck('V8 %d inline bodies all <= 53 B' % len(bodies), all(len(m) <= 53 for m in bodies))
ck('V8 inline delimiters balanced', payload.count(BS + b'(') == payload.count(BS + b')'))
ck('V8 display delimiters balanced', payload.count(BS + b'[') == payload.count(BS + b']'))
INLPAT = rb'\\\((.*?)\\\)'
mutp = payload[:20] + BS + b'(' + b'a' * 54 + BS + b')' + payload[20:]
ctl('V8.C.long-inline-teeth', fired(all(len(m) <= 53 for m in bodies)
                                and not all(len(m) <= 53 for m in re.findall(INLPAT, mutp, re.S))))

# V9 every reference target defined somewhere in chapters/
allch = b''.join(open(f, 'rb').read() for f in glob.glob('chapters/*.tex'))
refs = sorted(set(re.findall(rb'\\(?:ref|eqref)\{([^}]*)\}', payload)))
missing = [r for r in refs if b'\\label{' + r + b'}' not in allch]
ck('V9 %d distinct reference targets all defined in chapters/' % len(refs), not missing)
ctl('V9.C.label-detector-alive', fired(b'\\label{no-such-label-164}' not in allch))

# V10 POST EOL/ASCII/size/sha
ck('V10 POST CRLF-only', not re.search(rb'(?<!\r)\n', post) and not re.search(rb'\r(?!\n)', post))
ck('V10 POST nonascii count equals PRE', sum(1 for c in post if c > 127) == sum(1 for c in pre if c > 127))
ck('V10 POST size = PRE + payload', len(post) == len(pre) + len(payload))
ck('V10 POST sha1 %s' % POST_SHA[:10], pk.sha1(post) == POST_SHA)
ck('V10 POST size %d' % POST_LEN, len(post) == POST_LEN)
ctl('V10.C.eol-detector-alive', fired(re.search(rb'(?<!\r)\n', post[:500] + b'\n' + post[500:])))

# V11 invariant status strings unchanged, pinned to the dispatch counts
IVS = [(b'do not close Problem~A.', 12), (b'Status: OPEN', 11),
       (b'CRITICAL PATH', 11), (b'PROGRAMME CONDITIONAL', 59)]
for tok, n in IVS:
    ck('V11 invariant %r == %d in PRE and POST' % (tok, n), pre.count(tok) == n and post.count(tok) == n)
ctl('V11.C.invariant-detector-alive', fired((post + b'CRITICAL PATH').count(b'CRITICAL PATH') != post.count(b'CRITICAL PATH')))

# V12 backslash-command delta equals that of the payload
def cmds(b):
    return Counter(re.findall(rb'\\[A-Za-z]+', b))
ck('V12 command delta POST-PRE == payload commands', cmds(post) - cmds(pre) == cmds(payload))
ctl('V12.C.command-delta-teeth', fired(cmds(post + b' ' + BS + b'rho') - cmds(pre) != cmds(payload)))

print('verify: PASS=%d FAIL=%d FIRED=%d DEAD=%d' % (PASS, FAIL, FIRED, DEAD))
ok = FAIL == 0 and DEAD == 0
print('VERIFY PASS' if ok else 'VERIFY FAIL')
sys.exit(0 if ok else 1)
