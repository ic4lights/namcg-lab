"""Item 279 r1: four in-line REPLACEMENT edits in appH (P2-1: edits A, B, C; P3-1: edit D).
Run from the repo root:  python proposals/279-corr-P2-1-P3-1/make_payload_r1.py"""
import sys, re
sys.path.insert(0, 'scripts')
import payload_kit as pk
D = 'proposals/279-corr-P2-1-P3-1/'
APPH = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1, PRE_LEN = 'dc4dce85d140b6cbee2a3178dbc3cf8fd592332a', 1576724
pre = pk.read(APPH, sha1=PRE_SHA1, length=PRE_LEN)
CRLF = b'\r\n'
HTML = ('html-entity', rb'&(?:amp|lt|gt|quot|apos|nbsp|#\d+|#x[0-9a-fA-F]+);')


def frag(name, multiline):
    src = open(D + name, 'rb').read()
    assert b'\r' not in src
    if multiline:
        assert src.endswith(b'\n') and not src.endswith(b'\n\n')
        return src, src.replace(b'\n', CRLF)
    assert b'\n' not in src
    return src, src


# (tag, old file, new file, multiline, expected PRE line of OLD start)
EDITS = [('A', 'editA_old.tex', 'editA_new.tex', True, 4336),
         ('B', 'editB_old.tex', 'editB_new.tex', True, 4345),
         ('C', 'editC_old.tex', 'editC_new.tex', True, 4365),
         ('D', 'editD_old.tex', 'editD_new.tex', False, 6622)]

cfg_kw = dict(start=None, closer=None, closer_token=None, extra_forbidden=[HTML])
post = pre
spans = []
for tag, fo, fn, ml, line in EDITS:
    osrc, OLD = frag(fo, ml)
    nsrc, NEW = frag(fn, ml)
    c = pre.count(OLD)
    print('edit %s: OLD count in PRE = %d' % (tag, c)); assert c == 1
    i = pre.index(OLD)
    if ml:
        assert pre[i - 2:i] == CRLF, 'multi-line OLD must start at a line start'
    print('edit %s: OLD at PRE line %d' % (tag, pk.line_of(pre, i))); assert pk.line_of(pre, i) == line
    assert post.count(OLD) == 1, 'OLD of %s disturbed by an earlier edit' % tag
    # escape survival source -> bytes used, with a positive control (item-144 class)
    es = pk.escape_survival(nsrc, NEW); print('edit %s: escape-survival NEW %s' % (tag, 'OK' if not es else es)); assert not es
    m = re.search(rb'\\[a-z]', NEW)
    if m:   # eat the first backslash command into a form feed (item-144 corruption)
        bad = NEW[:m.start()] + b'\x0c' + NEW[m.start() + 2:]
    else:   # fragment without a letter command: the source carries one the bytes lost
        bad, nsrc = NEW, nsrc + b' \\rho'
    fired = bool(pk.escape_survival(nsrc, bad)); print('CTRL-%s escape-survival-%s' % ('FIRED' if fired else 'DEAD', tag)); assert fired
    nsrc = open(D + fn, 'rb').read()
    # guards on the full NEW lines (CRLF-terminated). For D: the whole line 6622 after replacement.
    if ml:
        unit = NEW
    else:
        ls = pre.rfind(CRLF, 0, i) + 2
        le = pre.index(CRLF, i) + 2
        unit = pre[ls:i] + NEW + pre[i + len(OLD):le]
    toks = {b'\\mathbb': len(re.findall(rb'\\mathbb(?![A-Za-z])', unit))} if b'\\mathbb' in unit else None
    cfg = pk.GuardConfig(token_counts=toks, **cfg_kw)
    pk.check_payload(unit, cfg)
    ctrl = unit[:40] + b' &amp; ' + unit[40:]
    fired = 'html-entity' in pk.guards(ctrl, cfg); print('CTRL-%s html-entity-%s' % ('FIRED' if fired else 'DEAD', tag)); assert fired
    try:
        pk.replace_once(post + OLD, OLD, NEW); print('CTRL-DEAD old-exactly-once-%s' % tag); raise SystemExit(1)
    except AssertionError:
        print('CTRL-FIRED old-exactly-once-%s' % tag)
    post = pk.replace_once(post, OLD, NEW)
    spans.append((i, OLD, NEW))
    print('edit %s: OLD %d B sha1 %s | NEW %d B sha1 %s' % (tag, len(OLD), pk.sha1(OLD), len(NEW), pk.sha1(NEW)))

# independent POST: rebuild from PRE by slicing in ascending order of position
ind, k = b'', 0
for i, OLD, NEW in sorted(spans, key=lambda t: t[0]):
    assert i >= k
    ind += pre[k:i] + NEW; k = i + len(OLD)
ind += pre[k:]
assert ind == post, 'independent POST disagrees'
assert len(post) == len(pre) + sum(len(n) - len(o) for _, o, n in spans)
# whole-file structure
assert post.count(b'\n') == post.count(CRLF) and pre.count(b'\n') == pre.count(CRLF)
assert post.count(b'\\label{') == pre.count(b'\\label{')
assert not re.search(HTML[1], post) or len(re.findall(HTML[1], post)) == len(re.findall(HTML[1], pre))
# content pins
assert b'two first-order operators is not itself first-order' not in post
assert b'zeroth-order slot' not in post
assert post.count(b'commutator of two horizontal lifts is not a combination of the') == 1
assert post.count(b'[\\mathbb D_1,\\mathbb D_2]=-\\cot\\theta\\,\\mathbb D_2-\\xi') == 1     # kept equation
assert b"scalar and\r\nDirac sectors' transmission data" not in post
assert post.count(b'less singular extension of the paragraph on fermion replica') == 2 - 1 + 1  # A (split) + C
assert post.count(b'not one self-adjoint\r\nextension among many') == 1                      # kept, scalar scope
# changed lines report
pl, ql = pre.split(CRLF), post.split(CRLF)
print('PRE lines %d, POST lines %d (delta %+d)' % (len(pl), len(ql), len(ql) - len(pl)))
open(D + 'appH-spliced-r1.tex', 'wb').write(post)
print('PRE   sha1 %s  %d B' % (pk.sha1(pre), len(pre)))
print('POST  sha1 %s  %d B  (delta %+d B)' % (pk.sha1(post), len(post), len(post) - len(pre)))
print('POST(independent slice) sha1 %s' % pk.sha1(ind))
print('ALL GENERATOR CHECKS PASS')
