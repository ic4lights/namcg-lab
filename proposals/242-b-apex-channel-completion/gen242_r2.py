r"""Item 242 round r2 -- canonical payload generator (fail-closed).

Applies the three documented r1 -> r2 edits to the FROZEN payload_242_r1.tex and
emits payload_242_r2_canonical.tex, so that

    canonical == r1 payload + the three documented edits   (byte-identical).

Edits (exact before/after blocks are in proposal-r2.md):
  E1  MAJOR 1 (REQUIRED)  the apex kinetic-energy sentence is replaced by the
      gatekeeper's corrected snippet, taken VERBATIM from the ```latex fence in
      review-r1.md "## Corrected snippet" (re-extracted at run time from the
      frozen review file and asserted equal to snippet_242_r2.txt). No new
      physics and no new assumption: the form int(|g'|^2+mu^2|g|^2)dx is the one
      recorded at appH L2271-2273 with 1/4-lambda = mu^2.
  E2  MINOR 1 tail (ADOPTED)  "whose form domain consists of energy-finite
      functions" -> "whose form domain is the closure of smooth sections under
      the form norm"  (matches appH L2315-16).
  E3  MINOR 6 (ADOPTED)  "and for the two sectors at \(n=2\)"
      -> "and checked for the two sectors at \(n=2\)"  (n=2 finiteness is
      numerical, so "derived" over-claimed).

Then: byte invariants, payload_kit guards with the project regression guards and
injected positive controls, escape survival, and the splice accounting with the
POST recomputed by two independent methods against the LIVE PRE.

Writes ONLY payload_242_r2_canonical.tex.  Run:  python -I gen242_r2.py
"""
import hashlib
import importlib.util
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CRLF = b'\r\n'

spec = importlib.util.spec_from_file_location('payload_kit', os.path.join(ROOT, 'scripts', 'payload_kit.py'))
kit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kit)

OUT = os.path.join(HERE, 'payload_242_r2_canonical.tex')
R1 = os.path.join(HERE, 'payload_242_r1.tex')
REVIEW = os.path.join(HERE, 'review-r1.md')
SNIP = os.path.join(HERE, 'snippet_242_r2.txt')
APP = os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex')
ANCHOR = b"\\paragraph{Which first law is established (conditional; not closure).}"

R1_SHA1 = '1606883f943a316e71d06d5d755a5a904e9c1e03'
R1_LEN = 3205
PRE_SHA1 = '817b678badc8904ef0369c732b73d6e44f8590b2'
PRE_LEN = 1376052

OLD_SENT = (rb"The kinetic energy \(\int_0^1|u'|^2\,\mathrm dr\) is finite for \(r^{1/2+\mu}\) "
            rb"and infinite for \(r^{1/2-\mu}\) when \(\mu>0\), and at \(\mu=0\) the second "
            rb"solution \(r^{1/2}\log r\) also has infinite energy.")
E2_BEFORE = rb"whose form domain consists of energy-finite functions"
E2_AFTER = rb"whose form domain is the closure of smooth sections under the form norm"
E3_BEFORE = rb"and for the two sectors at \(n=2\)"
E3_AFTER = rb"and checked for the two sectors at \(n=2\)"

# regression guards: statements this package must NOT make (r1 set, plus E1's)
EXTRA = [
    (b'no-generic-completion', rb'generic certified data[^.]*converges'),
    (b'no-theorem-criterion', rb'criterion is proved in general'),
    (b'no-friedrichs-identification', rb'is the Friedrichs kernel'),
    (b'no-sqrt-mu-tightening', rb'1/\\sqrt\\mu'),
    (b'no-kinetic-only-test', re.escape(rb"|u'|^2")),
    (b'no-derived-for-n2', rb'derived for the dilation sub-family and for the two sectors'),
]
EXTRA_CTRL = [
    rb' x on generic certified data the sum converges y ',
    rb' x the criterion is proved in general y ',
    rb' x the kernel is the Friedrichs kernel y ',
    rb' x separations tighten like \(1/\sqrt\mu\) y ',
    b" x the kinetic energy |u'|^2 selects the branch y ",
    rb' x derived for the dilation sub-family and for the two sectors y ',
]


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def cmd_multiset(b):
    return Counter(re.findall(rb'\\[A-Za-z]+', b))


def snippet_from_review():
    """Re-extract the corrected snippet from the frozen review; never from a message."""
    rv = open(REVIEW, 'rb').read()
    assert sha1(rv) == '1243eaaa694b110f9817309e6191bb339e43f1be', 'review-r1.md pin moved'
    assert len(rv) == 19399
    i = rv.index(b'```latex\n', rv.index(b'## Corrected snippet'))
    j = rv.index(b'\n```', i)
    return rv[i + len(b'```latex\n'):j]


def main():
    src = open(R1, 'rb').read()
    print('R1 payload (frozen source)  sha1 %s  %d B  CRLF=%d' % (sha1(src), len(src), src.count(CRLF)))
    assert sha1(src) == R1_SHA1, 'r1 payload pin moved'
    assert len(src) == R1_LEN

    snip = snippet_from_review()
    saved = open(SNIP, 'rb').read()
    print('corrected snippet  %d B  sha1 %s  (re-extracted from review-r1.md)' % (len(snip), sha1(snip)))
    assert snip == saved, 'snippet_242_r2.txt differs from the review fence'
    assert all(c < 128 for c in snip), 'snippet is not pure ASCII'
    print('snippet encoding: pure ASCII, no CR, no trailing newline -> NO conversion needed')

    p, total = src, 0
    for name, before, after in [
        ('E1/MAJOR1-apex-dichotomy', OLD_SENT, snip),
        ('E2/MINOR1-form-domain', E2_BEFORE, E2_AFTER),
        ('E3/MINOR6-n2-honesty', E3_BEFORE, E3_AFTER),
    ]:
        assert p.count(before) == 1, '%s: before-text occurs %d times (must be exactly 1)' % (name, p.count(before))
        assert p.count(after) == 0, '%s: after-text already present' % name
        i = p.index(before)
        p = p[:i] + after + p[i + len(before):]
        total += len(after) - len(before)
        assert len(p) == len(src) + total
        print('  applied %-30s  %+5d B  (cumulative %+d B)' % (name, len(after) - len(before), total))
    print('edits: 3 applied, net %+d B, expected %d B, got %d B' % (total, len(src) + total, len(p)))
    assert len(p) == len(src) + total

    # ------------------------------- byte invariants
    assert not p.startswith(b'\xef\xbb\xbf'), 'BOM'
    assert all(c < 128 for c in p), 'non-ascii byte present'
    assert not re.search(rb'(?<!\r)\n', p), 'bare LF'
    assert not re.search(rb'\r(?!\n)', p), 'bare CR'
    assert p.endswith(b'\r\n\r\n'), 'trailing blank line not embedded'
    assert not re.search(rb'\r\n\r\n\r\n', p), 'double blank line'
    assert not re.search(rb'[ \t]\r?\n', p), 'trailing whitespace'
    print('byte invariants: ASCII-only, CRLF-only, no BOM, trailing blank embedded, no double blank, no trailing ws')
    print('PRE-build  sha1 %s  %d B  CRLF=%d  lines=%d' % (sha1(p), len(p), p.count(CRLF), p.count(CRLF) + 1))

    # -------------------------------------------------- payload_kit guards
    labels = kit.chapter_labels()
    assert b'eq:per-ray-bessel-sum' in labels, 'referenced label not defined in chapters/'
    cfg = kit.GuardConfig(
        start=b'\\paragraph{',
        closer=b'which remains open.\r\n\r\n',
        closer_token=b'which remains open.',
        labels=labels,
        cite_keys=None,
        ascii_only=True,
        allow_new_labels=False,
        max_inline=90,
        closure_check=True,
        escape_checks=True,
        allow_inline_split=False,
        extra_forbidden=EXTRA,
    )
    print('GuardConfig: closer %r' % cfg.closer)
    print('             closer_token %r (payload count %d); NO new label; max_inline=%d'
          % (cfg.closer_token, p.count(cfg.closer_token), cfg.max_inline))
    kit.check_payload(p, cfg, verbose=True)

    dead = []
    for (name, _rx), inj in zip(EXTRA, EXTRA_CTRL):
        h = len(p) // 2
        fired = name in kit.guards(p[:h] + inj + p[h:], cfg)
        print('CTRL-%s %s' % ('FIRED' if fired else 'DEAD', name.decode()))
        if not fired:
            dead.append(name)
    assert not dead, 'dead regression guard(s): %r' % dead
    assert kit.guards(p, cfg) == [], 'canonical payload trips a regression guard'

    # -------------------------------------------------- backslash survival
    cs, cp = cmd_multiset(src), cmd_multiset(p)
    diff = {k.decode(): (cs[k], cp[k], cp[k] - cs[k]) for k in set(cs) | set(cp) if cs[k] != cp[k]}
    expect = {}
    for _, before, after in [(0, OLD_SENT, snip), (0, E2_BEFORE, E2_AFTER), (0, E3_BEFORE, E3_AFTER)]:
        a, b = cmd_multiset(before), cmd_multiset(after)
        for k in set(a) | set(b):
            if a[k] != b[k]:
                key = k.decode()
                expect[key] = expect.get(key, 0) + (b[k] - a[k])
    got = {k: v[2] for k, v in diff.items()}
    print('escape_survival r1 -> r2 (cmd: src, payload, delta):')
    for k in sorted(diff):
        print('    %-14s %r' % (k, diff[k]))
    print('expected deltas from the 3 raw-byte edits: %r' % dict(sorted(expect.items())))
    assert got == expect, 'backslash-command change is not the documented edit set'
    assert got, 'the edit set must change the command multiset (teeth non-vacuous)'
    ncmd = sum(cp.values())
    print('escape_survival total: %d command tokens over %d distinct' % (ncmd, len(cp)))
    assert ncmd > 40, 'too few backslash commands (escape-eating suspect)'

    # -------------------------------------------------- splice accounting
    pre = open(APP, 'rb').read()
    print('PRE appH sha1 %s  %d B  CRLF=%d' % (sha1(pre), len(pre), pre.count(CRLF)))
    assert sha1(pre) == PRE_SHA1, 'appH pin moved'
    assert len(pre) == PRE_LEN, 'appH length pin moved'
    assert pre.count(ANCHOR) == 1, 'anchor count %d (must be 1)' % pre.count(ANCHOR)
    i = pre.index(ANCHOR)
    assert pre[i - 4:i] == CRLF * 2, 'anchor not preceded by a CRLF blank line'
    assert pre[:i].count(CRLF) + 1 == 2491, 'anchor not at line 2491'
    print('anchor: count 1, byte offset %d, appH line %d' % (i, kit.line_of(pre, i)))
    post = kit.splice_before(pre, ANCHOR, p)
    kit.splice_report(pre, p, post, ANCHOR)
    assert len(post) == len(pre) + len(p)
    post2 = pre[:i] + p + pre[i:]
    assert post2 == post and sha1(post2) == sha1(post), 'POST not reproduced by independent slicing'
    print('POST independently recomputed by slicing: identical')
    print('POST prediction for integration: sha1 %s  %d B  CRLF=%d  (= PRE %d B + payload %d B)'
          % (sha1(post), len(post), post.count(CRLF), len(pre), len(p)))
    print('NOTE: these POST pins are the r2-payload prediction; the integrator must')
    print('      recompute them live at splice time against the current tree.')

    open(OUT, 'wb').write(p)
    print('wrote %s  sha1 %s  %d B  CRLF=%d  lines=%d'
          % (os.path.basename(OUT), sha1(p), len(p), p.count(CRLF), p.count(CRLF) + 1))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())