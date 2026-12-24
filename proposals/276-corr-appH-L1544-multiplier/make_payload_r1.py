"""Item 276 r1: in-line REPLACEMENT at appH L1544 (kernel multiplier of the transported commutator of M_g).
Run from the repo root:  python proposals/276-corr-appH-L1544-multiplier/make_payload_r1.py"""
import sys, re
sys.path.insert(0, 'scripts')
import payload_kit as pk
D = 'proposals/276-corr-appH-L1544-multiplier/'
APPH = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1, PRE_LEN = '70babee6fd28fcf71c0a9a5c120b25894546cc88', 1557940
pre = pk.read(APPH, sha1=PRE_SHA1, length=PRE_LEN)
OLD_SRC = open(D + 'old_src_r1.tex', 'rb').read()
NEW_SRC = open(D + 'payload_src_r1.tex', 'rb').read()
OLD, NEW = OLD_SRC, NEW_SRC                     # single-line fragments: no line endings inside
assert b'\n' not in OLD and b'\r' not in OLD and b'\n' not in NEW and b'\r' not in NEW
print('OLD count in PRE:', pre.count(OLD))
assert pre.count(OLD) == 1
i = pre.index(OLD)
LINE = pk.line_of(pre, i)
print('OLD at line', LINE)
assert LINE == 1544
# escape survival source -> bytes used
es = pk.escape_survival(NEW_SRC, NEW); print('escape-survival NEW:', 'OK' if not es else es); assert not es
# CTRL: backslash survival must fire on an eaten \zeta (item-144 class corruption)
bad = NEW.replace(b'\\zeta', b'\x0c' + b'eta', 1)
fired = bool(pk.escape_survival(NEW_SRC, bad)); print('CTRL-%s escape-survival' % ('FIRED' if fired else 'DEAD')); assert fired
# splice
post = pk.replace_once(pre, OLD, NEW)
post_ind = pre[:i] + NEW + pre[i + len(OLD):]             # independent POST by slicing
assert post == post_ind
assert len(post) == len(pre) - len(OLD) + len(NEW)
# CTRL: exactly-once anchor must refuse a doubled OLD
try:
    pk.replace_once(pre + OLD, OLD, NEW); print('CTRL-DEAD old-exactly-once'); raise SystemExit(1)
except AssertionError:
    print('CTRL-FIRED old-exactly-once')
# line structure: CRLF preserved, only line 1544 differs
pl, ql = pre.split(b'\r\n'), post.split(b'\r\n')
assert len(pl) == len(ql) and pre.count(b'\r\n') == post.count(b'\r\n')
assert pre.count(b'\n') == pre.count(b'\r\n') and post.count(b'\n') == post.count(b'\r\n')
diff = [k + 1 for k in range(len(pl)) if pl[k] != ql[k]]
print('changed lines:', diff); assert diff == [1544]
newline = ql[1543] + b'\r\n'
# guards on the full replaced line (CRLF-terminated); start/closer off: this is an in-line correction
HTML = ('html-entity', rb'&(?:amp|lt|gt|quot|apos|nbsp|#\d+|#x[0-9a-fA-F]+);')
cfg = pk.GuardConfig(start=None, closer=None, closer_token=None, extra_forbidden=[HTML],
                     token_counts={b'\\mathsf': ql[1543].count(b'\\mathsf')})
pk.check_payload(newline, cfg)
ctrl = newline[:40] + b' &amp; ' + newline[40:]
fired = 'html-entity' in pk.guards(ctrl, cfg); print('CTRL-%s html-entity' % ('FIRED' if fired else 'DEAD')); assert fired
# mathematical content pins
assert newline.count(b'-2\\mathsf q_2u_1u_2') == 1 and newline.count(b'u=\\zeta-\\zeta\'=u_1+\\mathrm iu_2') == 1
assert b'u_1^2(1+2\\mathsf q_1)\\),' not in newline          # the old equality no longer stands alone
assert newline.count(b'\\mathcal Y^{-1}\\mathrm{ad}_{M_g}\\mathcal Y\\neq M_g\\otimes1') == 1   # conclusion kept
# whole-file pins
assert post.count(b'\\label{') == pre.count(b'\\label{')
assert not re.search(rb'&(?:amp|lt|gt|quot);', post[i - 200:i + len(NEW) + 200])
open(D + 'appH-spliced-r1.tex', 'wb').write(post)
print('PRE   sha1 %s  %d B' % (pk.sha1(pre), len(pre)))
print('OLD   sha1 %s  %d B' % (pk.sha1(OLD), len(OLD)))
print('NEW   sha1 %s  %d B' % (pk.sha1(NEW), len(NEW)))
print('POST  sha1 %s  %d B  (delta %+d B)' % (pk.sha1(post), len(post), len(post) - len(pre)))
print('POST(independent slice) sha1 %s' % pk.sha1(post_ind))
print('NEW LINE 1544 sha1 %s  %d B' % (pk.sha1(newline), len(newline)))
print('ALL GENERATOR CHECKS PASS')
