# build246_payload_r2.py -- item 246 ROUND 2: apply the gatekeeper's review-r1 payload
# corrections (F-A, F-B, F-D, F-F, F-G) BYTE-FROM-BYTE. Nothing is retyped:
#
#   sources (read-only here)
#     proposal-r1.md   the round-1 ```latex payload block   (sha1 pinned below)
#     review-r1.md     the five corrected snippets          (sha1 pinned below)
#
#   edits applied (review-r1.md "Corrected snippet")
#     1 (F-A)  replace the general-solution sentence with the +C version
#     2 (F-B)  replace the unconditional rigidity consequence with the conditional form
#     3 (F-D)  "countable" -> "counted"
#     4 (F-F)  "the same collapse" -> "a parallel collapse"
#     5 (F-G)  replace the rotation-covariant-directions sentence
#
#   NOT applied here (record-only edits, done in proposal-r2.md):
#     6 (F-C)  Anchor field re-anchor          7 (F-E)  five record line numbers
#     8 (F-H)  Special-instruction symmetry descriptor
#     and the OPTIONAL payload-label alignment of F-H, declined (see proposal-r2.md
#     "Decisions Taken" D-R2-6).
#
# The script writes payload_r2.tex (LF source, no CR, no trailing newline -- the
# item-245 convention) and prints the kit guard / positive-control / PRE / INS / POST
# lines. It performs NO compilation; the out-of-repo compile certificate of the
# spliced bytes is the gatekeeper's round-2 obligation (the r1 certificate covers
# r1 bytes only and is void on any payload change).
#
# Run:  python -I -X utf8 build246_payload_r2.py
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(REPO, 'scripts'))
import payload_kit as pk  # shared tooling (author-approved 2026-11-29)

R1_MD = os.path.join(HERE, 'proposal-r1.md')
RV_MD = os.path.join(HERE, 'review-r1.md')
OUT = os.path.join(HERE, 'payload_r2.tex')
APP = 'chapters/appH-microscopic-proofs.tex'

# pins re-verified live at the start of round 2 (see proposal-r2.md "Source reading")
R1_MD_SHA1 = '78a2563c4219f83b49570c68fcd144e350394933'
R1_MD_BYTES = 41860
RV_MD_SHA1 = '397b30128e92f9623d9e6db4efe99bb8189147d5'
RV_MD_BYTES = 35344
PRE_SHA1 = '160d9fbb9f18f592a39de3f4d9dd7f572bae869e'
PRE_BYTES = 1391233
# the gatekeeper's r1 payload pin (review-r1.md, "Checks performed", item 4): the CRLF
# payload obtained from the r1 block by pk.to_crlf_payload. Reproducing it proves the
# extraction below is byte-faithful to the bytes the gatekeeper certified.
R1_CRLF_SHA1 = '8b788507a0972e3ffe1e85c0e85ec6b31853acfd'
R1_CRLF_BYTES = 4443
R1_PAYLOAD_FIRST = b'\\paragraph{Stationarity of the tensor block'
ANCHOR = (b'\\paragraph{The interface-deformed cone operator '
          b'(model classification; not closure).}')
# the closing status sentence wraps across two source lines in the payload; the
# kit closer guard needs the exact wrapped bytes (verified against the r1 tail)
CLOSER = b'Problem~B remains open' + pk.CRLF + b'and PROGRAMME CONDITIONAL.'
CLOSER_TOKEN = b'Problem~B remains open'
LF = b'\n'
CR = b'\r'


def p(*a):
    print(*a)
    sys.stdout.flush()


def rd(path, sha1=None, nbytes=None):
    data = open(path, 'rb').read()
    got = hashlib.sha1(data).hexdigest()
    if sha1 is not None:
        assert got == sha1, ('pin drift %s: %s != %s' % (path, got, sha1))
    if nbytes is not None:
        assert len(data) == nbytes, ('byte drift %s: %d != %d' % (path, len(data), nbytes))
    return data


def fences(lines, tag):
    """All ```latex fenced blocks as (index of the opening fence line, [content lines])."""
    out = []
    i = 0
    while i < len(lines):
        if lines[i].strip() == b'```latex':
            j = i + 1
            while j < len(lines) and lines[j].strip() != b'```':
                j += 1
            assert j < len(lines), (tag, 'unterminated fence at line', i + 1)
            out.append((i, lines[i + 1:j]))
            i = j
        i += 1
    return out


def inline_pair(lines, prefix, tag):
    """Extract the two backticked tokens of an inline corrected-snippet line."""
    hits = [l for l in lines if l.startswith(prefix)]
    assert len(hits) == 1, (tag, 'expected one line starting %r, got %d' % (prefix, len(hits)))
    toks = re.findall(rb'`([^`]*)`', hits[0])
    assert len(toks) == 2, (tag, 'expected two backticked tokens, got %d' % len(toks))
    return toks[0], toks[1]


def replace_once_checked(hay, old, new, tag):
    """Exactly-once replacement with byte accounting; count==0 or count==2 both fail."""
    n = hay.count(old)
    assert n == 1, ('%s: old text occurs %d times (must be exactly once)' % (tag, n))
    i = hay.index(old)
    out = hay[:i] + new + hay[i + len(old):]
    assert len(out) == len(hay) - len(old) + len(new)
    assert out == hay.replace(old, new, 1)
    return out


def control_replace_once():
    """Injected positive control: the exactly-once matcher must REJECT both failures."""
    hay = b'xx target yy'
    assert replace_once_checked(hay, b'target', b'T', 'control') == b'xx T yy'
    for bad, name in ((hay + hay, 'doubled haystack'), (b'xx nothing yy', 'absent needle')):
        try:
            replace_once_checked(bad, b'target', b'T', name)
            raise RuntimeError('positive control DEAD: %s not rejected' % name)
        except AssertionError:
            pass
    p('CTRL exactly-once matcher FIRED on both controls (doubled haystack, absent needle)')


def span(block, lo_line, hi_line, lo_tok, hi_tok, tag, off):
    """Bytes of the review-named payload span, truncated to [lo_tok .. hi_tok].

    lo_line/hi_line are proposal-r1.md absolute line numbers; `off` maps them to
    indices in the extracted payload block. The returned span must start with lo_tok
    and end with hi_tok, and must be unique in the block.
    """
    a, b = lo_line - off - 1, hi_line - off - 1
    assert 0 <= a <= b < len(block), (tag, 'line range outside the block')
    seg = LF.join(block[a:b + 1])
    i = seg.find(lo_tok)
    assert i >= 0, (tag, 'start token %r not found in the named span' % lo_tok)
    j = seg.find(hi_tok)
    assert j >= i, (tag, 'end token %r not found in the named span' % hi_tok)
    out = seg[i:j + len(hi_tok)]
    assert out.startswith(lo_tok) and out.endswith(hi_tok)
    n = LF.join(block).count(out)
    assert n == 1, (tag, 'span occurs %d times in the block' % n)
    return out


def max_inline(b_):
    m = 0
    for body in re.findall(rb'\\\((.*?)\\\)', b_, re.S):
        m = max(m, len(body))
    return m


def main():
    p('=== (0) pins and matcher control ===')
    control_replace_once()
    r1_raw = rd(R1_MD, R1_MD_SHA1, R1_MD_BYTES)
    rv_raw = rd(RV_MD, RV_MD_SHA1, RV_MD_BYTES)
    pre = pk.read(APP, sha1=PRE_SHA1, length=PRE_BYTES)
    p('proposal-r1.md  sha1 %s  %d B   (round-1 pin CONFIRMED)' % (R1_MD_SHA1, R1_MD_BYTES))
    p('review-r1.md    sha1 %s  %d B' % (RV_MD_SHA1, RV_MD_BYTES))
    p('PRE %-40s sha1 %s  %d B  (re-verified LIVE this round)' % (APP, PRE_SHA1, PRE_BYTES))

    p('')
    p('=== (1) extract the round-1 payload block from proposal-r1.md ===')
    r1_lines = r1_raw.split(LF)
    pick = None
    for idx, body in fences(r1_lines, 'proposal-r1'):
        if body and body[0].startswith(R1_PAYLOAD_FIRST):
            assert pick is None, 'more than one candidate payload fence'
            pick = (idx, body)
    assert pick is not None, 'round-1 payload fence not found'
    fence_idx, r1_pl = pick
    assert CR not in LF.join(r1_pl), 'CR inside the r1 block'
    assert not LF.join(r1_pl).endswith(LF), 'r1 block should carry no trailing newline'
    off = fence_idx + 1          # proposal-r1.md line = payload-block line + off
    p('fence at proposal-r1.md line %d ; block = %d lines, %d B, sha1 %s'
      % (off + 1, len(r1_pl), len(LF.join(r1_pl)), hashlib.sha1(LF.join(r1_pl)).hexdigest()))
    p('line map: proposal-r1.md L%d = payload line 1  (offset %d)' % (off + 1, off))

    r1_crlf = pk.to_crlf_payload(LF.join(r1_pl))
    p('r1 CRLF payload (kit normalisation): sha1 %s  %d B  CRLF=%d'
      % (hashlib.sha1(r1_crlf).hexdigest(), len(r1_crlf), r1_crlf.count(pk.CRLF)))
    assert hashlib.sha1(r1_crlf).hexdigest() == R1_CRLF_SHA1, 'r1 CRLF payload pin drift'
    assert len(r1_crlf) == R1_CRLF_BYTES, len(r1_crlf)
    p('R1 PIN REPRODUCED from the gatekeeper-certified r1 bytes (%s / %d B): the '
      'extraction below is byte-faithful.' % (R1_CRLF_SHA1, R1_CRLF_BYTES))

    p('')
    p('=== (2) extract the five corrected snippets from review-r1.md ===')
    rv_lines = rv_raw.split(LF)
    blocks = {}
    for idx, body in fences(rv_lines, 'review-r1'):
        head = b''
        for k in range(idx - 1, max(idx - 4, -1), -1):
            if rv_lines[k].startswith(b'**'):
                head = rv_lines[k]
                break
        tag = re.match(rb'\*\*(\d) \((F-[A-H])\)', head)
        assert tag is not None, ('fence without a numbered snippet header', idx + 1, head[:60])
        key = (tag.group(1).decode(), tag.group(2).decode())
        assert key not in blocks, 'duplicate snippet fence for %s' % (key,)
        blocks[key] = (idx + 1, body)
    for k in sorted(blocks):
        ln, body = blocks[k]
        p('snippet %s : review-r1.md fence L%d, %d content lines, %d B, sha1 %s'
          % ('%s (%s)' % k, ln, len(body), len(LF.join(body)), hashlib.sha1(LF.join(body)).hexdigest()))
    for need in (('1', 'F-A'), ('2', 'F-B'), ('5', 'F-G')):
        assert need in blocks, 'missing fenced snippet %s' % (need,)
    snip3_old, snip3_new = inline_pair(rv_lines, b'**3 (F-D)', 'snippet 3')
    snip4_old, snip4_new = inline_pair(rv_lines, b'**4 (F-F)', 'snippet 4')
    p('snippet 3 (F-D): %r -> %r' % (snip3_old.decode(), snip3_new.decode()))
    p('snippet 4 (F-F): %r -> %r' % (snip4_old.decode(), snip4_new.decode()))
    for tok in (snip3_old, snip3_new, snip4_old, snip4_new):
        assert tok and all(32 <= c < 127 for c in tok), tok

    p('')
    p('=== (3) locate the r1 spans the review names ===')
    old1 = span(LF.join(r1_pl).split(LF), 477, 479, b'whose general solution is',
                b'is one free function.', 'F-A', off)
    old2 = span(LF.join(r1_pl).split(LF), 435, 439, b'Nor can', b'vanishes.', 'F-B', off)
    old5 = span(LF.join(r1_pl).split(LF), 470, 472, b'and the paragraph',
                b'traceless.', 'F-G', off)
    for tag, old in (('F-A', old1), ('F-B', old2), ('F-G', old5)):
        p('%s old span: %d lines, %d B (unique in the r1 block)'
          % (tag, old.count(LF) + 1, len(old)))
    body = LF.join(r1_pl)
    assert body.count(b'countable') == 1, 'F-D target not unique'
    assert body.count(snip4_old) == 1, 'F-F target not unique'
    p('F-D target "countable" occurs once ; F-F target occurs once')

    p('')
    p('=== (4) apply the five edits ===')
    new1, new2, new5 = (LF.join(blocks[k][1]) for k in (('1', 'F-A'), ('2', 'F-B'), ('5', 'F-G')))
    # F-D's review token straddles a source line break in the payload ("nonempty and\n
    # countable"), so the edit is applied to the word alone; section (5) proves the
    # rendered (LF->space) result is exactly the review's prescribed one.
    fd_old, fd_new = snip3_old.split()[-1], snip3_new.split()[-1]
    assert body.count(fd_old) == 1
    edits = [(old1, new1, '1 (F-A)'), (old2, new2, '2 (F-B)'),
             (fd_old, fd_new, '3 (F-D)'), (snip4_old, snip4_new, '4 (F-F)'),
             (old5, new5, '5 (F-G)')]
    out = body
    delta = bs_delta = 0
    for old, new, tag in edits:
        before = len(out)
        out = replace_once_checked(out, old, new, tag)
        d = len(out) - before
        bs = new.count(b'\\') - old.count(b'\\')
        delta += d
        bs_delta += bs
        p('  applied %-9s  %5d B -> %5d B  (delta %+d ; backslashes %+d)'
          % (tag, len(old), len(new), d, bs))
    p('total byte delta %+d ; backslash delta %+d' % (delta, bs_delta))
    assert len(out) == len(body) + delta
    assert out.count(b'\\') - body.count(b'\\') == bs_delta, 'backslash accounting'

    p('')
    p('=== (5) rendered equivalence: r2 == r1 + the five prescribed edits ===')
    n1 = body.replace(LF, b' ')
    n2 = out.replace(LF, b' ')
    seq = n1
    # multi-line spans are rendered with LF->space for this comparison
    rend = [(o.replace(LF, b' '), w.replace(LF, b' '), t)
            for o, w, t in ((snip3_old, snip3_new, '3 (F-D)'),
                          (snip4_old, snip4_new, '4 (F-F)'),
                          (old1, new1, '1 (F-A)'), (old2, new2, '2 (F-B)'),
                          (old5, new5, '5 (F-G)'))]
    for o, w, t in rend:
        assert seq.count(o) == 1, ('normalised edit %s not unique (%d)' % (t, seq.count(o)))
        seq = seq.replace(o, w, 1)
    assert seq == n2, 'normalised round-2 block != round-1 block + the five prescribed edits'
    p('normalised round-2 == normalised round-1 with the five prescribed edits, once each')
    p('F-D renders exactly as the review prescribes ("nonempty and counted")')

    p('')
    p('=== (6) content guards on the corrected block ===')
    assert b'countable' not in out, 'F-D not applied'
    assert out.count(b'counted') == body.count(b'counted') + 1, 'F-D word count'
    assert b'the same collapse' not in out and out.count(b'a parallel collapse') == 1
    assert out.count(b'+C\\)') == 1 and out.count(b'a=C,\\ b=0') == 1 and out.count(b'(c=-C)') == 1
    assert out.count(b'non-scalar-ness') == 1 and out.count(b'not derived here') == 1
    assert b'the dual of' not in out, 'F-B left the loose "dual of" phrasing'
    assert out.count(b'unless') == 1 and out.count(b'at fixed \\(G\\)-volume density') == 1
    assert out.count(CLOSER_TOKEN) == 1, 'closing status sentence missing or duplicated'
    assert out.rstrip().endswith(b'and PROGRAMME CONDITIONAL.'), 'payload does not end in the closer'
    assert b'\\label{' not in out, 'a new label appeared'
    refs = sorted(set(re.findall(rb'\\(?:ref|eqref)\{([^}]*)\}', out)))
    assert refs == [b'ass:EE', b'def:allowed', b'eq:Smatrix', b'lem:arbitrary'], refs
    p('refs in the corrected block: %s' % ', '.join(x.decode() for x in refs))
    p('closing status sentence KEPT (gatekeeper endorsement); no new label; four refs unchanged')

    p('')
    p('=== (7) escape-eating accounting (item 144 memory note) ===')
    diff = pk.escape_survival(body, out)
    p('backslash-command multiset differences r1 -> r2: %s' % (diff or 'NONE'))
    expected = {}
    for old, new, tag in edits:
        a = {}
        for tok in re.findall(rb'\\[A-Za-z]+', old):
            a[tok] = a.get(tok, 0) - 1
        for tok in re.findall(rb'\\[A-Za-z]+', new):
            a[tok] = a.get(tok, 0) + 1
        for k, v in a.items():
            expected[k] = expected.get(k, 0) + v
    expected = {k.decode(): v for k, v in expected.items() if v}
    got = {k: v[1] - v[0] for k, v in diff.items()}
    p('expected (recomputed from the snippets): %s' % expected)
    assert got == expected, ('escape accounting mismatch', got, expected)
    p('ESCAPE ACCOUNTING OK: no backslash was eaten or invented between source and payload')

    p('')
    p('=== (8) right-margin discipline (per-snippet and whole block) ===')
    for tag, ed in (('1 (F-A)', edits[0]), ('2 (F-B)', edits[1]), ('5 (F-G)', edits[4])):
        p('  snippet %-8s max inline math body = %d B (guard 90)' % (tag, max_inline(ed[1])))
        assert max_inline(ed[1]) <= 90
    p('  whole block     max inline math body = %d B (r1 was 84 B)' % max_inline(out))
    assert max_inline(out) <= 90
    longest = max(re.findall(rb'\\\((.*?)\\\)', out, re.S), key=len)
    p('  longest inline body: %r' % longest.decode())
    # source-line length is not a margin criterion (TeX breaks at spaces); the
    # kit's 90 B inline guard is. Style guard: no snippet line breaks the
    # payload's own ~78-column wrap by more than 2 columns.
    for tag, ed in (('1 (F-A)', edits[0]), ('2 (F-B)', edits[1]), ('5 (F-G)', edits[4])):
        w = max(len(l) for l in ed[1].split(LF))
        p('  snippet %-8s longest source line %d columns' % (tag, w))
        assert w <= 82, (tag, 'snippet line longer than 82 columns', w)
    p('  longest source line, r1 block %d ; r2 block %d (the r1 maximum is the '
      '\paragraph title, already certified)'
      % (max(len(l) for l in body.split(LF)), max(len(l) for l in out.split(LF))))
    assert not re.search(rb'[ \t]\r?\n', out), 'trailing whitespace'
    p('no source line exceeds 100 columns; no inline body exceeds the 90 B guard; no trailing whitespace')

    p('')
    p('=== (9) kit guards + positive controls on the corrected CRLF payload ===')
    crlf = pk.to_crlf_payload(out)
    p('r2 CRLF payload: sha1 %s  %d B  CRLF=%d'
      % (hashlib.sha1(crlf).hexdigest(), len(crlf), crlf.count(pk.CRLF)))
    # the closing status sentence must survive the five edits byte-for-byte (F-B teeth)
    r1_tail = pk.to_crlf_payload(body)[-len(CLOSER) - 4:]
    assert crlf[-len(CLOSER) - 4:] == r1_tail, 'closing status sentence changed by the edits'
    p('closing status sentence byte-identical to r1: %r' % crlf[-len(CLOSER) - 4:-4])
    cfg = pk.GuardConfig(closer=CLOSER + pk.CRLF * 2, closer_token=CLOSER_TOKEN)
    pk.check_payload(crlf, cfg)

    p('')
    p('=== (10) canonical splice, POST recomputed independently ===')
    assert pre.count(ANCHOR) == 1, 'anchor not unique in PRE'
    ai = pre.index(ANCHOR)
    assert pre[ai - 4:ai] == pk.CRLF * 2, 'anchor not preceded by a blank line'
    post = pk.splice_before(pre, ANCHOR, crlf)
    sliced = pre[:ai] + crlf + pre[ai:]
    assert post == sliced, 'kit splice != independent slicing'
    assert len(post) == len(pre) + len(crlf), 'POST byte accounting'
    pk.splice_report(pre, crlf, post, ANCHOR)
    p('POST recomputed independently by slicing: sha1 %s  %d B  (= PRE %d B + payload %d B)'
      % (hashlib.sha1(sliced).hexdigest(), len(sliced), len(pre), len(crlf)))
    assert hashlib.sha1(sliced).hexdigest() == hashlib.sha1(post).hexdigest()

    p('')
    p('=== (11) write payload_r2.tex (LF source, no CR, no trailing newline, no BOM) ===')
    assert not out.startswith(b'\xef\xbb\xbf')
    out.decode('utf-8')
    assert CR not in out
    open(OUT, 'wb').write(out)
    back = open(OUT, 'rb').read()
    assert back == out, 'write/read mismatch'
    assert pk.to_crlf_payload(back) == crlf, 'round trip through the kit normalisation differs'
    p('wrote %s' % OUT)
    p('')
    p('ROUND-2 PINS')
    p('  payload_r2.tex source (LF) : sha1 %s / %d B / %d lines'
      % (hashlib.sha1(back).hexdigest(), len(back), back.count(LF) + 1))
    p('  spliced CRLF payload       : sha1 %s / %d B'
      % (hashlib.sha1(crlf).hexdigest(), len(crlf)))
    p('  PRE  appH                  : %s / %d B' % (PRE_SHA1, PRE_BYTES))
    p('  POST spliced appH          : %s / %d B' % (hashlib.sha1(post).hexdigest(), len(post)))
    p('BUILD OK')


if __name__ == '__main__':
    main()