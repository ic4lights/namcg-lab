"""Ordinal 82 integration splice for proposal 157 (file-based, guards-before-write).

POST = pre[:63921] + INS + pre[63921:] ; all pins from review-r2 (ACCEPT).
"""
import hashlib
import shutil
import sys

sys.path.insert(0, r'C:\Users\redgi\Projects\namcg-lab@gpu\scripts')
import payload_kit as pk  # noqa: E402

ROOT = r'C:\Users\redgi\Projects\namcg-lab@gpu'
PRE = ROOT + r'\chapters\appH-microscopic-proofs.tex'
INS_P = ROOT + r'\proposals\157-a-h3-state-compatibility\insert-r1.tex'
SRC_P = ROOT + r'\proposals\157-a-h3-state-compatibility\payload_src_r1.tex'
SPL_P = ROOT + r'\proposals\157-a-h3-state-compatibility\appH-spliced-r1.tex'
BAK_POST = ROOT + r'\scratch\integrator-backup\082-157-a-h3-state-compatibility\appH-post.tex'

ANCHOR = b'\\paragraph{Missing step.}\r\nAn error-controlled identification'
CLOSER = b'do not close Problem~A.'
POS = 63921

# ---- load + pin ----
pre = pk.read('chapters/appH-microscopic-proofs.tex',
              sha1='3b8a0847add90974400a864fbdb4a8dc6bd87e8c', length=1006249)
ins = pk.read('proposals/157-a-h3-state-compatibility/insert-r1.tex',
              sha1='938a26f20332bd789e31d318c20dd3fa9d4132df', length=2095)
src = open(SRC_P, 'rb').read()
spl = open(SPL_P, 'rb').read()
assert pk.sha1(src) == 'f0c3e8a6cf81d4eaf8983258268bfa71ce7ca702' and len(src) == 2069, 'src pin'
print('G0 pins OK: pre/ins/src')

# ---- G1: INS is the canonical CRLF payload of payload_src_r1 ----
assert ins == pk.to_crlf_payload(src), 'G1 INS != to_crlf_payload(payload_src)'
print('G1 OK: INS == to_crlf_payload(payload_src_r1.tex)')

# ---- G2: INS EOL integrity: 25 CRLF, 0 bare LF, 0 stray CR ----
assert ins.count(b'\r\n') == 25, 'G2 CRLF count %d' % ins.count(b'\r\n')
bare = ins.replace(b'\r\n', b'')
assert bare.count(b'\n') == 0 and bare.count(b'\r') == 0, 'G2 bare EOL'
print('G2 OK: INS 25 CRLF, 0 bare LF/CR')

# ---- G3: anchor exactly once at byte POS, bare heading 9x ----
assert pre.count(ANCHOR) == 1, 'G3 anchor count %d' % pre.count(ANCHOR)
assert pre.find(ANCHOR) == POS, 'G3 anchor pos %d != %d' % (pre.find(ANCHOR), POS)
assert pre.count(b'\\paragraph{Missing step.}') == 9, 'G3 bare heading count'
line_pre = pre[:POS].count(b'\r\n') + 1
assert line_pre == 418, 'G3 PRE line %d' % line_pre
print('G3 OK: anchor x1 at byte %d (PRE line %d), bare heading x9' % (POS, line_pre))

# ---- G4: POST identity ----
post = pre[:POS] + ins + pre[POS:]
assert post == spl, 'G4 POST != appH-spliced-r1.tex byte-for-byte'
assert hashlib.sha1(post).hexdigest() == 'b0758af7d08b0fcbb16a76c39fcfa8729378a971', 'G4 POST sha1'
assert len(post) == 1008344, 'G4 POST length %d' % len(post)
assert not post.startswith(b'\xef\xbb\xbf'), 'G4 BOM'
print('G4 OK: POST == spliced bytes, sha1/size/BOM OK')

# ---- G5: closer token 8 -> 9; anchor line moves 418 -> 443; payload lines 418-442 ----
cpre, cpost = pre.count(CLOSER), post.count(CLOSER)
assert (cpre, cpost) == (8, 9), 'G5 closer %d -> %d' % (cpre, cpost)
line_post = post[:POS].count(b'\r\n') + 1
assert line_post == 418, 'G5 anchor line in POST'  # anchor itself still starts where payload starts
# payload occupies POST lines 418..442 (25 lines); original anchor resumes immediately after
assert post[POS + len(ins):POS + len(ins) + len(ANCHOR)] == ANCHOR, 'G5 anchor resume bytes'
n_lines_ins = ins.count(b'\r\n')
assert n_lines_ins == 25
# check heading line in POST = 443
head_idx = post.find(b'\\paragraph{Missing step.}', POS + len(ins))
line_head = post[:head_idx].count(b'\r\n') + 1
assert line_head == 443, 'G5 heading POST line %d' % line_head
print('G5 OK: closer 8->9, payload POST lines 418-442, heading at POST line %d' % line_head)

# ---- write ----
open(PRE, 'wb').write(post)
w = open(PRE, 'rb').read()
assert w == post, 'write-back verify'
shutil.copyfile(PRE, BAK_POST)
b = open(BAK_POST, 'rb').read()
assert b == post, 'backup copy verify'
print('WRITE OK: chapters file and backup == POST (%d B, sha1 %s)' % (len(w), pk.sha1(w)))
