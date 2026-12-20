r"""Item 241 round r2 -- canonical payload generator.

Applies the documented r1 -> r2 edits to the FROZEN payload_241_r1.tex and emits
payload_241_r2_canonical.tex deterministically, so that
    canonical == r1 payload + the seven documented edits   (byte-identical).

Edits (exact before/after blocks are in proposal-r2.md):
  E1  F1 (major, REQUIRED)  line 8  regime sentence 1 -> the gatekeeper's corrected
      snippet (review-r1.md L102), Unicode em dashes converted to ASCII TeX ---
  E2  F1 (major, REQUIRED)  line 13 regime sentence 2 -> the gatekeeper's corrected
      snippet (review-r1.md L111), same ASCII conversion
  E3  F2 (minor, REQUIRED)  line 14  "each to 10^{-11} or better"
      -> "each to 1.5\times10^{-11} or better"
  E4  F3 (optional, ADOPTED) line 2  sum bound  \mu_k>0  -> \mu_k\ge0  (prose)
  E5  F3 (optional, ADOPTED) line 5  sum bound  \mu_k>0  -> \mu_k\ge0  (display)
  E6  F6 (optional, ADOPTED) line 14 hedge the conditional representation reading
  E7  F6 (optional, ADOPTED) line 15 hedge the conjectural apex mechanism
      ("locate ... in" -> "point to ... as the missing ingredient"), keeping
      "sub-unit channel" as the name of the limit-circle range 0 <= mu < 1
      recorded at appH L2267-2273, which is NOT the divergence-regime
      criterion F1 removes

Then runs the payload_kit guards with positive controls (R4), a GuardConfig adapted
to THIS payload's distinct closer (R5), escape_survival against the expected
multiset change, regression guards on the removed mis-statements, and the splice
accounting with the POST recomputed from scratch (R7).

Run:  python -I gen241_r2.py          (writes only payload_241_r2_canonical.tex)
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

OUT = os.path.join(HERE, 'payload_241_r2_canonical.tex')
APP = os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex')
ANCHOR = b"\\paragraph{Which first law is established (conditional; not closure).}"

# ------------------------------------------------------------------ the edits
# Raw strings only (item-144 escape-eating class). Each `before` must occur
# EXACTLY ONCE in the r1 payload and each `after` must be absent from it.
EDITS = [
    ('E1/F1-regime-1',
     r"When the root set carries no channel below \(\mu=1\), so that \(\operatorname{tr}M(0)\neq2\) and the zero angular channel of the uniform cone has no per-ray counterpart, the integral diverges, and the coefficient of the divergence is the same on every data set checked while the additive constant is data dependent:",
     r"When the certified roots carry no channel near the bottom of the spectrum standing in for the uniform cone's zero angular channel --- the three data sets checked have \(\operatorname{tr}M(0)\neq2\), smallest root \(\mu_{\min}\ge0.44\), and positive-root sum equal to the uniform sum minus its \(\mu=0\) term --- the integral diverges, and the coefficient of the divergence is the same on every data set checked while the additive constant is data dependent:"),
    ('E2/F1-regime-2',
     r"Where the data do carry a channel below \(\mu=1\), that deficit is cancelled at leading order and a second, data-dependent logarithmic divergence remains, with \(\mathrm dC_{\mathrm{ray}}/\mathrm d\log X\) constant in \(X\), inherited from the displacement of the certified roots from the uniform lattice.",
     r"Where the data do carry a channel close to \(\mu=0\) --- the sub-family checked has \(\mu_{\min}=0.17\) --- that deficit is cancelled at leading order and a second, data-dependent logarithmic divergence remains, with \(\mathrm dC_{\mathrm{ray}}/\mathrm d\log X\) constant in \(X\), inherited from the displacement of the certified roots from the uniform lattice."),
    ('E3/F2-precision',
     r"each to \(10^{-11}\) or better",
     r"each to \(1.5\times10^{-11}\) or better"),
    ('E4/F3-bound-prose',
     r"at a certified root \(\mu_k>0\)",
     r"at a certified root \(\mu_k\ge0\)"),
    ('E5/F3-bound-display',
     r"\sum_{\mu_k>0}",
     r"\sum_{\mu_k\ge0}"),
    ('E6/F6-hedge-representation',
     r"The obstruction belongs to the representation and not to the class.",
     r"The evidence indicates that the obstruction belongs to the representation rather than to the class."),
    ('E7/F6-hedge-apex',
     r"and they locate the missing ingredient in the radial contribution at the apex of the sub-unit channel, which the trace condition does not capture.",
     r"and they point to the radial contribution at the apex of the sub-unit channel as the missing ingredient, which the trace condition does not capture."),
]

# Regression guards: the mis-statements F1/F2 remove and the F3 bound F3 replaces
# must not reappear, and the honest "every data set checked" phrasing must not be
# strengthened into a universality claim (review-r1.md F7 / dispatch instruction 3).
EXTRA = [
    (b'F1-mu1-criterion', rb'channel below \\\(\\mu=1\\\)'),
    (b'F2-old-precision', rb'each to \\\(10\^\{-11\}\\\) or better'),
    (b'F3-strict-bound', rb'\\mu_k>0'),
    (b'universality-claim', rb'(?:for|on) every data set(?! checked)'),
]
EXTRA_CTRL = [
    rb' x channel below \(\mu=1\) y ',
    rb' x each to \(10^{-11}\) or better y ',
    rb' x \(\mu_k>0\) y ',
    rb' x on every data set y ',
]


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def cmd_multiset(b):
    return Counter(re.findall(rb'\\[A-Za-z]+', b))


def main():
    src = open(os.path.join(HERE, 'payload_241_r1.tex'), 'rb').read()
    print('R1 payload (frozen source)  sha1 %s  %d B  CRLF=%d' % (sha1(src), len(src), src.count(CRLF)))
    assert sha1(src) == 'a93ff9aea7a4571136fa7a010e98f87ac7e6a99f', 'r1 payload pin moved'
    assert len(src) == 3505

    p, total = src, 0
    for name, before, after in EDITS:
        bb, ab = before.encode('utf-8'), after.encode('utf-8')
        assert p.count(bb) == 1, '%s: before-text occurs %d times (must be exactly 1)' % (name, p.count(bb))
        assert p.count(ab) == 0, '%s: after-text already present' % name
        i = p.index(bb)
        p = p[:i] + ab + p[i + len(bb):]
        total += len(ab) - len(bb)
        assert len(p) == len(src) + total
        print('  applied %-28s  %+5d B  (cumulative %+d B)' % (name, len(ab) - len(bb), total))
    print('edits: %d applied, net %+d B, expected %d B, got %d B' % (len(EDITS), total, len(src) + total, len(p)))
    assert len(p) == len(src) + total

    # ------------------------------- byte invariants (redundant with the kit; kept explicit for the record)
    assert not p.startswith(b'\xef\xbb\xbf'), 'BOM'
    assert all(c < 128 for c in p), 'non-ascii byte present'
    assert not re.search(rb'(?<!\r)\n', p), 'bare LF'
    assert not re.search(rb'\r(?!\n)', p), 'bare CR'
    assert p.endswith(b'\r\n\r\n'), 'trailing blank line not embedded'
    assert not re.search(rb'\r\n\r\n\r\n', p), 'double blank line'
    assert not re.search(rb'[ \t]\r?\n', p), 'trailing whitespace'
    print('byte invariants: ASCII-only, CRLF-only, no BOM, trailing blank embedded, no double blank, no trailing ws')

    # -------------------------------------------------- R4/R5 payload_kit guards
    labels = kit.chapter_labels()
    assert b'eq:per-ray-bessel-sum' not in labels, 'label already defined in chapters/'
    cfg = kit.GuardConfig(
        start=b'\\paragraph{',
        closer=b'they add no closure to the missing step of Problem~B, which remains open.\r\n\r\n',
        closer_token=b'which remains open.',
        labels=labels | {b'eq:per-ray-bessel-sum'},
        cite_keys=None,
        ascii_only=True,
        allow_new_labels=True,
        max_inline=90,
        closure_check=True,
        escape_checks=True,
        allow_inline_split=False,
        extra_forbidden=EXTRA,
    )
    print('GuardConfig: distinct closer %r' % cfg.closer[-46:])
    print('             closer_token %r (payload count %d), new label allowed, +eq:per-ray-bessel-sum, max_inline=%d'
          % (cfg.closer_token, p.count(cfg.closer_token), cfg.max_inline))
    kit.check_payload(p, cfg, verbose=True)

    # the extra_forbidden teeth are not in the kit's control set: inject each one here
    dead = []
    for (name, _rx), inj in zip(EXTRA, EXTRA_CTRL):
        h = len(p) // 2
        fired = name in kit.guards(p[:h] + inj + p[h:], cfg)
        print('CTRL-%s %s' % ('FIRED' if fired else 'DEAD', name.decode()))
        if not fired:
            dead.append(name)
    assert not dead, 'dead regression guard(s): %r' % dead
    assert kit.guards(p, cfg) == [], 'canonical payload trips a regression guard'

    # -------------------------------------------------- backslash survival (R4)
    # kit.escape_survival returns ABSOLUTE counts (src, payload); compare deltas.
    cs, cp = cmd_multiset(src), cmd_multiset(p)
    diff = {k.decode(): (cs[k], cp[k], cp[k] - cs[k]) for k in set(cs) | set(cp) if cs[k] != cp[k]}
    expect = {}
    for _, before, after in EDITS:
        a, b = cmd_multiset(before.encode()), cmd_multiset(after.encode())
        for k in set(a) | set(b):
            if a[k] != b[k]:
                key = k.decode()
                expect[key] = expect.get(key, 0) + (b[k] - a[k])
    got = {k: v[2] for k, v in diff.items()}
    print('escape_survival r1 -> r2 (cmd: src, payload, delta):')
    for k in sorted(diff):
        print('    %-12s %r' % (k, diff[k]))
    print('expected deltas from the 7 raw-string edits: %r' % dict(sorted(expect.items())))
    assert got == expect, 'backslash-command change is not the documented edit set'
    assert got, 'the edit set must change the command multiset (teeth non-vacuous)'

    # -------------------------------------------------- R7 splice accounting
    pre = open(APP, 'rb').read()
    print('PRE appH sha1 %s  %d B  CRLF=%d' % (sha1(pre), len(pre), pre.count(CRLF)))
    assert pre.count(ANCHOR) == 1, 'anchor count %d (must be 1)' % pre.count(ANCHOR)
    i = pre.index(ANCHOR)
    assert pre[i - 4:i] == CRLF * 2, 'anchor not preceded by a CRLF blank line'
    assert ANCHOR.endswith(b'closure).}'), 'the period must sit outside the closing paren'
    print('anchor: count 1, byte offset %d, appH line %d, period outside the closing paren: True'
          % (i, kit.line_of(pre, i)))
    post = kit.splice_before(pre, ANCHOR, p)
    kit.splice_report(pre, p, post, ANCHOR)
    assert len(post) == len(pre) + len(p)
    post2 = pre[:i] + p + pre[i:]
    assert post2 == post and sha1(post2) == sha1(post), 'POST not reproduced by independent slicing'
    print('POST independently recomputed by slicing: identical')
    print('POST prediction for integration: sha1 %s  %d B  CRLF=%d  (= PRE %d B + payload %d B)'
          % (sha1(post), len(post), post.count(CRLF), len(pre), len(p)))

    open(OUT, 'wb').write(p)
    print('wrote %s  sha1 %s  %d B  CRLF=%d  lines=%d'
          % (os.path.basename(OUT), sha1(p), len(p), p.count(CRLF), p.count(CRLF) + 1))
    return post


if __name__ == '__main__':
    main()