"""Item 280 r1: one in-line REPLACEMENT edit in appH (correction O1, Problem D finite-N toy).
Run from the repo root:  python proposals/280-corr-O1-problemD-toy/make_payload_r1.py"""
import sys, re
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/280-corr-O1-problemD-toy/'
APPH = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1, PRE_LEN = 'a4900ec71f1a20d9a126c807bb86fe6356aa33e9', 1577525
pre = pk.read(APPH, sha1=PRE_SHA1, length=PRE_LEN)
CRLF = b'\r\n'
HTML = ('html-entity', rb'&(?:amp|lt|gt|quot|apos|nbsp|#\d+|#x[0-9a-fA-F]+);')

# OLD: mid-line fragment of PRE line 6629 (no line break); NEW: source LF -> CRLF, one trailing LF stripped
OLD = open(D + 'editO1_old.tex', 'rb').read()
assert b'\r' not in OLD and b'\n' not in OLD
nsrc = open(D + 'editO1_new.tex', 'rb').read()
assert b'\r' not in nsrc and nsrc.endswith(b'\n') and not nsrc.endswith(b'\n\n')
nsrc = nsrc[:-1]
NEW = nsrc.replace(b'\n', CRLF)
assert NEW.count(CRLF) == 4, 'display adds exactly four line breaks'

c = pre.count(OLD); print('OLD count in PRE = %d' % c); assert c == 1
i = pre.index(OLD)
print('OLD at PRE line %d' % pk.line_of(pre, i)); assert pk.line_of(pre, i) == 6629
para = pre.rfind(b'\\paragraph{A finite-\\(N\\) matrix toy for the class relations.}', 0, i)
assert para != -1 and pk.line_of(pre, para) == 6628

# escape survival source -> bytes (item-144 class), with positive control
es = pk.escape_survival(nsrc, NEW); print('escape-survival NEW %s' % ('OK' if not es else es)); assert not es
m = re.search(rb'\\[a-z]', NEW)
bad = NEW[:m.start()] + b'\x0c' + NEW[m.start() + 2:]
fired = bool(pk.escape_survival(nsrc, bad)); print('CTRL-%s escape-survival' % ('FIRED' if fired else 'DEAD')); assert fired
# own backslash-survival guard: every backslash of the source survives byte-for-byte
assert NEW.count(b'\\') == nsrc.count(b'\\')
bad2 = NEW.replace(b'\\mathbb', b'\x07athbb', 1)
fired = bad2.count(b'\\') != nsrc.count(b'\\'); print('CTRL-%s backslash-count' % ('FIRED' if fired else 'DEAD')); assert fired

# guards on the whole replaced line block (PRE line 6629 after replacement, CRLF-terminated)
ls = pre.rfind(CRLF, 0, i) + 2
le = pre.index(CRLF, i) + 2
unit = pre[ls:i] + NEW + pre[i + len(OLD):le]
toks = {b'\\mathbb': len(re.findall(rb'\\mathbb(?![A-Za-z])', unit))}
cfg = pk.GuardConfig(start=None, closer=None, closer_token=None, extra_forbidden=[HTML], token_counts=toks)
pk.check_payload(unit, cfg)
ctrl = unit[:40] + b' &amp; ' + unit[40:]
fired = 'html-entity' in pk.guards(ctrl, cfg); print('CTRL-%s html-entity' % ('FIRED' if fired else 'DEAD')); assert fired
# NEW itself guarded too (display bytes)
pk.check_payload(NEW + CRLF, pk.GuardConfig(start=None, closer=None, closer_token=None, extra_forbidden=[HTML]))
try:
    pk.replace_once(pre + OLD, OLD, NEW); print('CTRL-DEAD old-exactly-once'); raise SystemExit(1)
except AssertionError:
    print('CTRL-FIRED old-exactly-once')
post = pk.replace_once(pre, OLD, NEW)
print('OLD %d B sha1 %s | NEW %d B sha1 %s' % (len(OLD), pk.sha1(OLD), len(NEW), pk.sha1(NEW)))

# independent POST by slicing
ind = pre[:i] + NEW + pre[i + len(OLD):]
assert ind == post and len(post) == len(pre) - len(OLD) + len(NEW)
# whole-file structure
assert post.count(b'\n') == post.count(CRLF) and pre.count(b'\n') == pre.count(CRLF)
assert post.count(b'\\label{') == pre.count(b'\\label{')
assert len(re.findall(HTML[1], post)) == len(re.findall(HTML[1], pre))
assert post.count(b'\\[') - pre.count(b'\\[') == 1 and post.count(b'\\]') - pre.count(b'\\]') == 1
# content pins
assert b'\\mathsf T_{12}{}^2=\\cot\\theta' not in post                                    # anholonomy-as-torsion removed
assert b'\\mathbb D_a=e_a-\\omega_a\\xi' not in post                                         # non-equivariant D_a removed
assert b'[\\lambda\\xi,\\mathbb D_a]=-(\\mathbb D_a\\lambda)\\xi' not in post                  # rotation-term-free form removed
assert post.count(b'[\\mathbb D_1,\\mathbb D_2]=-\\cot\\theta') == 0
assert post.count(b'[h_1,h_2]=-\\cot\\theta\\,h_2-\\xi') == 1
assert post.count(b'[\\lambda\\xi,\\mathbb D_a]=\\lambda[\\xi,\\mathbb D_a]-(\\mathbb D_a\\lambda)\\xi') == 1
assert post.count(b'commutator of two horizontal lifts is not a combination of the') == 1   # item-279 Edit D claim kept
assert post.count(b'a vertical derivation of first order and not an operator of order zero, is not optional.') == 1
assert post.count(b'Abelian in fibre, torsion-free and two-dimensional') == 1
pl, ql = pre.split(CRLF), post.split(CRLF)
print('PRE lines %d, POST lines %d (delta %+d)' % (len(pl), len(ql), len(ql) - len(pl)))
open(D + 'appH-spliced-r1.tex', 'wb').write(post)
print('PRE   sha1 %s  %d B' % (pk.sha1(pre), len(pre)))
print('POST  sha1 %s  %d B  (delta %+d B)' % (pk.sha1(post), len(post), len(post) - len(pre)))
print('POST(independent slice) sha1 %s' % pk.sha1(ind))
print('ALL GENERATOR CHECKS PASS')
