# pins168_r2.py -- item 168 r2 pin / audit record (run from repo root or anywhere):
#   python -I scripts/run_capped.py --timeout 120 -- python -I proposals/168-a-rank4-window-norm-comparison/pins168_r2.py
# Records sha1+size of the r1 (byte-frozen) and r2 artifacts for audit (pinned-file
# supersession convention: BOTH rounds' hashes are recorded), verifies the r1 files are
# byte-frozen at their review-r1 pins, verifies the live chapters/appH-microscopic-proofs.tex
# still matches the PRE pin (splice baseline), verifies the r1->r2 source AND payload byte
# diff is exactly the single regime-factor fix (3.7 -> 3.66, +1 B) and nothing else, and
# verifies the r2 splice byte accounting (len POST = len PRE + len payload; payload occurs once).
import os, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
def sha1(b): return hashlib.sha1(b).hexdigest()
def rd(name):
    with open(os.path.join(HERE, name), 'rb') as f:
        return f.read()

# --- r1 pins (gatekeeper review-r1 verified; kept byte-frozen as the r1 audit record) ---
R1_SRC_SHA1 = '1b20ffe49e4d9bd07116cc3066ff196449ead44f'; R1_SRC_LEN = 5988
R1_PAY_SHA1 = '05c93cc48d772291d7151402375ac8b1df9dd4b2'; R1_PAY_LEN = 6087
R1_SPL_SHA1 = 'bc895ed27657b2de3e37734d3ac1f829adec654f'; R1_SPL_LEN = 1049261
# --- r2 pins (this round) ---
R2_SRC_SHA1 = 'd07571932b2d3be9aee0efa2e12427b92da89b31'; R2_SRC_LEN = 5989
R2_PAY_SHA1 = '9fab75d4976bdb996bcd00f9ad4ec9ebd7536bac'; R2_PAY_LEN = 6088
R2_SPL_SHA1 = '8aae9bd8a8320d2906c250e60242f121a6db621a'; R2_SPL_LEN = 1049262
# --- shared PRE pin (live chapters/appH-microscopic-proofs.tex baseline) ---
PRE_SHA1 = '75492d2df57f50283819a254824396b7111a352e'; PRE_LEN = 1043174

src1, src2 = rd('payload_src_r1.tex'), rd('payload_src_r2.tex')
pay1, pay2 = rd('payload-r1.tex'), rd('payload-r2.tex')
spl1, spl2 = rd('appH-spliced-r1.tex'), rd('appH-spliced-r2.tex')

# 0. live splice baseline still at the PRE pin
repo = os.path.abspath(os.path.join(HERE, '..', '..'))
live = open(os.path.join(repo, 'chapters', 'appH-microscopic-proofs.tex'), 'rb').read()
assert sha1(live) == PRE_SHA1 and len(live) == PRE_LEN, ('live appH drifted', sha1(live), len(live))

# 1. r1 artifacts byte-frozen at their review-r1 pins
assert sha1(src1) == R1_SRC_SHA1 and len(src1) == R1_SRC_LEN, ('r1 src', sha1(src1))
assert sha1(pay1) == R1_PAY_SHA1 and len(pay1) == R1_PAY_LEN, ('r1 pay', sha1(pay1))
assert sha1(spl1) == R1_SPL_SHA1 and len(spl1) == R1_SPL_LEN, ('r1 spl', sha1(spl1))

# 2. r2 artifacts at the recorded pins
assert sha1(src2) == R2_SRC_SHA1 and len(src2) == R2_SRC_LEN, ('r2 src', sha1(src2))
assert sha1(pay2) == R2_PAY_SHA1 and len(pay2) == R2_PAY_LEN, ('r2 pay', sha1(pay2))
assert sha1(spl2) == R2_SPL_SHA1 and len(spl2) == R2_SPL_LEN, ('r2 spl', sha1(spl2))

# 3. r1->r2 SOURCE diff == exactly the single regime-factor fix, nothing else
bs = chr(92).encode()                      # one backslash byte
old = bs + b'(3.7' + bs + b') at'          # \(3.7\) at   (10 B)
new = bs + b'(3.66' + bs + b') at'         # \(3.66\) at  (11 B)
assert len(old) == 10 and len(new) == 11
assert src1.count(old) == 1 and src2.count(old) == 0
assert src2 == src1.replace(old, new, 1), 'r1->r2 source diff is not the single fix'
assert len(src2) == len(src1) + 1

# 4. r1->r2 PAYLOAD diff == exactly the single regime-factor fix, nothing else
assert pay1.count(old) == 1 and pay2.count(old) == 0
assert pay2 == pay1.replace(old, new, 1), 'r1->r2 payload diff is not the single fix'
assert len(pay2) == len(pay1) + 1

# 5. r2 splice byte accounting: len POST = len PRE + len payload; payload occurs once
assert len(spl2) == PRE_LEN + R2_PAY_LEN, (len(spl2), PRE_LEN + R2_PAY_LEN)
assert spl2.count(pay2) == 1, spl2.count(pay2)

print('PRE  (live appH)   sha1 %s len %d  [splice baseline, unchanged]' % (PRE_SHA1, PRE_LEN))
print('r1 payload_src     sha1 %s len %d  (BYTE-FROZEN)' % (R1_SRC_SHA1, R1_SRC_LEN))
print('r2 payload_src     sha1 %s len %d  (+1 B over r1)' % (R2_SRC_SHA1, R2_SRC_LEN))
print('r1 payload         sha1 %s len %d  (BYTE-FROZEN)' % (R1_PAY_SHA1, R1_PAY_LEN))
print('r2 payload         sha1 %s len %d  (+1 B over r1)' % (R2_PAY_SHA1, R2_PAY_LEN))
print('r1 appH-spliced    sha1 %s len %d  (BYTE-FROZEN)' % (R1_SPL_SHA1, R1_SPL_LEN))
print('r2 appH-spliced    sha1 %s len %d  (= PRE %d + payload %d)' % (R2_SPL_SHA1, R2_SPL_LEN, PRE_LEN, R2_PAY_LEN))
print('r1->r2 source AND payload byte diff == single fix 3.7 -> 3.66 (+1 B), nothing else: CONFIRMED')
print('PINS168_R2 OK')