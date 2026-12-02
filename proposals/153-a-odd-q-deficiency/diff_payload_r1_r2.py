# Item 153 r2 byte-diff: proves that the r1 -> r2 payload change is EXACTLY the sentence swap
# authorized by review-r1.md "Corrected snippet" (finding 1) and nothing else.
# The authorized OLD and NEW sentence bytes are read FROM review-r1.md itself (marker-extracted,
# EOL-normalized), never retyped, so the proof is against the gatekeeper's own text.
# Checks: r1 src pin unchanged; OLD exactly once in src1 and never in src2; NEW exactly once in
# src2 and never in src1; positional swap src2 == src1[:i0] + NEW + src1[i0+len(OLD):]; maximal
# common prefix/suffix view of the differing middle reconstructs OLD/NEW up to their shared "):"
# tail; exactly one changed line; closer bytes and boundary-type count preserved; length delta
# equals len(NEW)-len(OLD). Two injected mutations must BREAK the swap (FIRED controls).
# Re-run (repo root): python -I proposals/153-a-odd-q-deficiency/diff_payload_r1_r2.py
import sys, io, hashlib, difflib
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

HERE = 'C:/Users/redgi/Projects/namcg-lab@gpu/proposals/153-a-odd-q-deficiency'
LF = bytes([10])
FIRED = 0
ok = True

def say(name, cond, extra=''):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name + ((' ; ' + extra) if extra else ''))
    if not cond:
        ok = False

def h(b):
    return hashlib.sha1(b).hexdigest()

src1 = open(HERE + '/payload_src_r1.tex', 'rb').read()
src2 = open(HERE + '/payload_src_r2.tex', 'rb').read()
say('payload_src_r1.tex is the gatekeeper-pinned r1 bytes',
    h(src1) == '3d0f304c248831a2b90e82f0513f50b27e81e22a' and len(src1) == 3725,
    '%s / %d B' % (h(src1), len(src1)))
say('payload_src_r2.tex matches the build-time pin',
    h(src2) == '4f3de999816d716b823f86320dcfb8558dbd5436' and len(src2) == 3746,
    '%s / %d B' % (h(src2), len(src2)))

# --- extract the authorized sentence bytes from review-r1.md (EOL-normalized) ---
md = open(HERE + '/review-r1.md', 'rb').read().replace(b'\r\n', LF)
a0 = md.find(b'Replace the payload sentence')
assert a0 >= 0, 'review-r1 marker 1 missing'
a = md.index(LF, a0) + 1
w = md.index(LF + b'with' + LF, a)
OLD = md[a:w]
assert OLD.startswith(b'"') and OLD.endswith(b'"'), 'review OLD segment not quote-delimited: %r' % OLD[:20]
OLD = OLD[1:-1]
c = w + 6   # LF + 'with' + LF = 6 bytes: c is the first byte of the NEW line
d = md.index(LF + b'(the remainder', c)
NEW = md[c:d]
assert NEW.startswith(b'"') and NEW.endswith(b'"'), 'review NEW segment not quote-delimited'
NEW = NEW[1:-1]
print('review-extracted OLD sentence: %d B ; NEW sentence: %d B' % (len(OLD), len(NEW)))

say('OLD occurs exactly once in src1 and never in src2',
    src1.count(OLD) == 1 and src2.count(OLD) == 0)
say('NEW occurs exactly once in src2 and never in src1',
    src2.count(NEW) == 1 and src1.count(NEW) == 0)

i0 = src1.index(OLD)
say('positional swap: src2 == src1[:i0] + NEW + src1[i0+len(OLD):] (nothing else changed)',
    src2 == src1[:i0] + NEW + src1[i0 + len(OLD):], 'i0=%d' % i0)

# --- maximal common prefix/suffix view of the differing middle ---
p = 0
while p < min(len(src1), len(src2)) and src1[p] == src2[p]:
    p += 1
s = 0
while s < min(len(src1), len(src2)) - p and src1[-1 - s] == src2[-1 - s]:
    s += 1
oldmid = src1[p:len(src1) - s]
newmid = src2[p:len(src2) - s]
say('differing middle is nonempty on both sides and differs',
    len(oldmid) > 0 and len(newmid) > 0 and oldmid != newmid,
    'common prefix %d B, common suffix %d B, old middle %d B, new middle %d B' % (p, s, len(oldmid), len(newmid)))
k = len(OLD) - (len(src1) - s - i0)   # bytes of the common suffix that fall inside OLD
sharedtail = src1[len(src1) - s: i0 + len(OLD)]
say('maximal-diff view ties back to the review segments (the common trim touches only shared ends of OLD/NEW)',
    k > 0 and OLD.endswith(sharedtail) and NEW.endswith(sharedtail)
    and OLD[len(OLD) - k:] == NEW[len(NEW) - k:] == sharedtail
    and oldmid == OLD[p - i0: len(OLD) - k] and newmid == NEW[p - i0: len(NEW) - k],
    'common suffix eats %d B into each segment (shared tail %r); prefix eats %d B' % (k, sharedtail, p - i0))

# --- line level: exactly one changed line ---
l1 = src1.splitlines()
l2 = src2.splitlines()
say('same line count', len(l1) == len(l2), '%d lines' % len(l1))
if len(l1) == len(l2):
    changed = [k for k in range(len(l1)) if l1[k] != l2[k]]
    say('exactly one changed line (the sentence line), all other lines byte-identical',
        len(changed) == 1, 'changed line index (0-based): %s' % changed)
    for ln in difflib.unified_diff([x.decode() for x in l1], [x.decode() for x in l2],
                                   'payload_src_r1.tex', 'payload_src_r2.tex', lineterm='', n=0):
        print('  | ' + ln)

# --- invariants that the swap must not disturb ---
CLOSERBODY = b'they do not close Problem~A.'
say('closer sentence bytes present exactly once at the end of both sources',
    src1.endswith(CLOSERBODY + LF + LF) and src2.endswith(CLOSERBODY + LF + LF))
say('boundary-type token count is 1 in both sources',
    src1.count(b'boundary-type') == 1 and src2.count(b'boundary-type') == 1)
say('length delta equals len(NEW) - len(OLD)',
    len(src2) - len(src1) == len(NEW) - len(OLD), '%+d B' % (len(src2) - len(src1)))
say('no CR bytes introduced (sources stay LF-only)',
    bytes([13]) not in src1 and bytes([13]) not in src2)

# --- injected positive controls: perturbations that MUST break the swap proof ---
badA = src2.replace(b'boundary-type', b'boundary-like', 1)
if badA != src1[:i0] + NEW + src1[i0 + len(OLD):]:
    FIRED += 1
    print('FIRED control: rewording boundary-type is rejected by the swap proof')
else:
    say('control A should have broken the swap proof', False)
badB = (src1[:i0] + NEW + src1[i0 + len(OLD):]).replace(b'fibre dies', b'fibres die', 1)
if badB != src2:
    FIRED += 1
    print('FIRED control: an extra reword outside the authorized sentence breaks src2 equality')
else:
    say('control B should have broken src2 equality', False)

print('FIRED=%d ; %s' % (FIRED, 'ALL DIFF CHECKS PASS' if ok else 'DIFF CHECKS FAILED'))
raise SystemExit(0 if ok else 1)
