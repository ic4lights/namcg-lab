# pins167_r2.py -- item 167 r2 byte/anchor pins (run from repo root):
#   python -I proposals/167-a-rank4-products-remainder-bound/pins167_r2.py
# Pins the r2 generation and audits that the superseded r1 artifacts are byte-identical.
# Records PRE (live appH), payload and POST byte accounting, anchor byte position,
# and uniqueness; prints PIN lines. Fails loudly on any mismatch with TARGET.md pins.
import sys, os, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))

def sha1(b): return hashlib.sha1(b).hexdigest()
def read(p):
    with open(p, 'rb') as fh: return fh.read()

PRE = read(os.path.join(REPO, 'chapters', 'appH-microscopic-proofs.tex'))
ANCHOR = ('\\paragraph{Products of the frozen local model at the stationary point.} '
          'Fix \\(y_*=(\\zeta_*,p_*)\\) with\r\n').encode('ascii')
ok_pre = (sha1(PRE) == 'db4ea3286cc37f0630ecaad74741e53521058c73' and len(PRE) == 1039156)
i = PRE.find(ANCHOR)
print('PIN PRE   sha1=%s len=%d expect_sha1=db4ea3286cc37f0630ecaad74741e53521058c73 expect_len=1039156 -> %s'
      % (sha1(PRE), len(PRE), 'OK' if ok_pre else 'MISMATCH'))
print('PIN anchor count=%d byte=%d blankline_preceded=%s'
      % (PRE.count(ANCHOR), i, PRE[i-4:i] == b'\r\n\r\n'))
PAY = read(os.path.join(HERE, 'payload-r2.tex'))
POST = read(os.path.join(HERE, 'appH-spliced-r2.tex'))
ok_acct = len(POST) == len(PRE) + len(PAY) and POST[:i] == PRE[:i] and POST[i+len(PAY):] == PRE[i:]
print('PIN PAY   sha1=%s len=%d' % (sha1(PAY), len(PAY)))
print('PIN POST  sha1=%s len=%d = PRE+PAY byte accounting -> %s'
      % (sha1(POST), len(POST), 'OK' if ok_acct else 'MISMATCH'))
# payload hygiene quick pins: ASCII, CRLF-only, no BOM
ok_pay = (max(PAY) < 128 and b'\n' not in PAY.replace(b'\r\n', b'')
          and not PAY.startswith(b'\xef\xbb\xbf') and PAY.endswith(b'\r\n\r\n'))
print('PIN PAY   ascii=%s crlf_only=%s no_bom=%s ends_blank=%s -> %s'
      % (max(PAY) < 128, b'\n' not in PAY.replace(b'\r\n', b''), not PAY.startswith(b'\xef\xbb\xbf'),
         PAY.endswith(b'\r\n\r\n'), 'OK' if ok_pay else 'MISMATCH'))
# r2 text pins: corrected ratio present, stale ratio absent in payload AND spliced file
ok_txt = (b'(2r_*^2t^2)' not in PAY and b'(2r_*^2t^2)' not in POST
          and PAY.count(rb'relative ratio \(s^2(4t^2+Q_W^2+\ell^2)/(2r_*^2)\)') == 1)
print('PIN RATIO corrected=1 stale_absent=True -> %s' % ('OK' if ok_txt else 'MISMATCH'))
# r1 audit: superseded artifacts unchanged (kept for audit)
PAY1 = read(os.path.join(HERE, 'payload-r1.tex'))
POST1 = read(os.path.join(HERE, 'appH-spliced-r1.tex'))
ok_r1 = (sha1(PAY1) == '7279a02037b7c77dbd767e41ce3fef017d1a0510' and len(PAY1) == 4061
         and sha1(POST1) == '2912cc74c302b832391c00b084a2149e8231c041' and len(POST1) == 1043217)
print('PIN R1-AUDIT payload-r1.tex %s/4061 spliced %s/1043217 -> %s'
      % (sha1(PAY1)[:8], sha1(POST1)[:8], 'OK (kept for audit)' if ok_r1 else 'MISMATCH'))
sys.exit(0 if (ok_pre and ok_acct and ok_pay and ok_txt and ok_r1
               and PRE.count(ANCHOR) == 1 and i > 0
               and PRE[i-4:i] == b'\r\n\r\n') else 1)
