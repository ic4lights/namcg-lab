# -*- coding: utf-8 -*-
"""Generator for the 321 round-3 payload: kit guards + kit positive controls +
round-3 content guards with their own positive controls + escape survival +
canonical splice + out-of-repo compile certificate.

Usage (from the repository root):
    python -I proposals/321-a-c2-spectral-bound/make_payload_r3.py

Touches no repository file.  The compile certificate is built in a throwaway
directory OUTSIDE the repository and removed afterwards (CLAUDE.md: no builds
inside the repository).  The spliced candidate is written into the proposal
folder only; chapters/ is never edited by this script.
"""
import hashlib
import os
import re
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk  # noqa: E402

TARGET = 'chapters/appH-microscopic-proofs.tex'
# PRE pins re-verified against the live tree at the start of round 3 (this
# session), from live bytes, not from the digest: 1804399 B, sha1
# 7f8eb7e16ceaa95ea97631bae9e01908091c1a23, sha256
# ca2732c748b4580af5df33ccd8143958d9c2dbd923dd78c1994b98da58f97aa4, CRLF 10795,
# bare LF 0, bare CR 0, no BOM.  Identical to the round-2 pin, i.e. appH has not
# moved since round 2.
PRE_SHA1 = '7f8eb7e16ceaa95ea97631bae9e01908091c1a23'
PRE_LEN = 1804399
ANCHOR = (r'\paragraph{Overall sign of the tree-level transfer of the quartic term '
          r'on a constant background (not closure).}').encode('ascii')
CLOSER = b'PROGRAMME CONDITIONAL.\r\n\r\n'

# ---------------------------------------------------------------------------
# Scoped override of the kit's process-language word list.
#
# The kit default is
#   (?i)\b(researcher|gatekeeper|integrator|orchestrator|proposal|as proposed|
#          this package|round)\b
# and it fires on this payload at byte 552, on the token "round" inside
# \operatorname{round}(bn) -- the separation rule prescribed verbatim by
# review-r2 snippet 3 (finding m-a) and used by the pack's own m_of.  That is a
# mathematics function name, not process language; the guard is a blunt byte
# regex and cannot see the difference.
#
# The override is the kit default with the single token `round` narrowed by a
# lookbehind so that it is not matched when immediately preceded by `{` (i.e.
# only inside a braced TeX argument).  Every other word, the case-insensitivity,
# the word boundaries and the trailing \b are unchanged, and the kit's own
# positive control for this guard injects b' as proposed ', which still fires.
# r3_controls proves: prose "round" still fires; each of the other seven words
# still fires; \operatorname{round} does not.
# ---------------------------------------------------------------------------
PROCESS_WORDS_R3 = (rb'(?i)\b(researcher|gatekeeper|integrator|orchestrator|proposal'
                    rb'|as proposed|this package|(?<!\{)round)\b')

# ---------------------------------------------------------------------------
# Round-3 content guards.  The kit's guards check mechanics; these check that
# the round-3 corrections are actually IN the payload and that each round-2
# defect is NOT.  Each entry is (guard name, correct bytes, wrong bytes): the
# forbidden regex is re.escape(wrong), and the positive control mutates
# correct -> wrong and asserts the guard fires.
# ---------------------------------------------------------------------------
FORBIDDEN = [
    # m-b: the round-2 payload asserted TV(chi) = 2; the bound is <= 2 TV(chi).
    ('mb-tv-equality',
     rb'\|Dh\|_1\le2\,\mathrm{TV}(\chi)\le2',
     rb'\|Dh\|_1\le2\,\mathrm{TV}(\chi)=2'),
    # M-C: the round-2 fourth bound ||D^2h||_1 <= 2 M_2/delta_s is false.
    ('mc-false-fourth-bound',
     rb'\|D^2h\|_1\le2(M_2+8M_1)/\delta_s',
     rb'\|D^2h\|_1\le2M_2/\delta_s'),
    # M-C: the round-2 constant 8 M_1 + 4 M_2 omits the collar-end term.
    ('mc-old-constant',
     rb'\(K=40M_1+4M_2\)',
     rb'\((8M_1+4M_2)/\delta_s=:K/\delta_s\)'),
    # M-A: the reflection fold replaces the argument q, not the box size n.
    ('ma-fold-n',
     rb'with \(q\) replaced by \(r(q)\)',
     rb'with \(n\) replaced by \(r(q)\)'),
    # M-B: delta_s is a width in lattice sites; "physical collar width" is wrong.
    ('mb-physical-width',
     rb'Let the collar width in lattice sites be',
     rb'Let the physical collar width be'),
    # m-a: the pack's separation rule uses round(bn), not floor(bn).
    ('ma-floor-separation',
     rb'\operatorname{round}(bn)',
     rb'\lfloor bn\rfloor'),
    # m-c: the round-2 sentence cited the convergent second-order Psi_p.
    ('mc-second-order-citation',
     rb'the constant the resulting envelope produces is infinite',
     rb'it produces the envelope \(|G(q)|\lesssim1/q\), and '
     rb'\(\sum_p\pi H_p/p^3\) converges'),
]

# Exact-count pins.  Each must occur once; the positive control removes it.
TOKENS = [
    b'40M_1+4M_2',
    b'2(M_2+8M_1)/\\delta_s',
    b'\\operatorname{round}(bn)',
    b'collar width in lattice sites',
    b'The bound is a statement about the compactly supported family',
]

PROBES = [
    'Exact lattice reduction of the first-order mean number',
    'compactly supported cuts (not closure)',
    'collar width in lattice sites',
    'smooth profile of the preceding paragraph',
    'is provably insufficient for this argument',
]


def r3_controls(pay, cfg):
    """Positive controls for the round-3 guards: every forbidden regex must FIRE
    on a payload mutated back to the round-2 defect it names, every token pin must
    FIRE when the pinned token is removed, and the narrowed process-language
    override must still fire on prose while passing the mathematics function name.
    A guard that cannot fire is a decoration, not a guard (item-117 lesson)."""
    dead = []

    def chk(ok, label):
        print('CTRL321-%s %s' % ('FIRED' if ok else 'DEAD', label))
        if not ok:
            dead.append(label)

    for name, correct, wrong in FORBIDDEN:
        n = pay.count(correct)
        assert n == 1, '%s: correct text occurs %d times (need 1)' % (name, n)
        assert not re.search(re.escape(wrong), pay), \
            '%s: the forbidden text is already present' % name
        chk(name in pk.guards(pay.replace(correct, wrong, 1), cfg), name)
    for tok in cfg.token_counts:
        g = 'token-count:' + tok.decode('latin-1')
        chk(g in pk.guards(pay.replace(tok, b'XREMOVEDX', 1), cfg), g)

    # process-language override teeth
    pw = cfg.process_words
    chk(not re.search(pw, pay), 'override passes \\operatorname{round} (no false positive)')
    chk(b'round' in pay, 'payload really contains the token round')
    for w in (b'researcher', b'gatekeeper', b'integrator', b'orchestrator',
              b'proposal', b'as proposed', b'this package', b'round'):
        chk('process-language' in pk.guards(pay + b' ' + w + b' ', cfg),
            'prose %r still fires' % w.decode())
    chk('process-language' in pk.guards(pay + b' ROUND ', cfg),
        "prose 'ROUND' (case-insensitive) still fires")
    # Negative control documenting the exact scope of the narrowing: only the
    # braced form is exempt, so the exemption cannot be used for prose.
    neg = 'process-language' not in pk.guards(pay + b' {round ', cfg)
    print('CTRL321-%s braced round exempt (negative control: must NOT fire)'
          % ('PASS' if neg else 'FAIL'))
    if not neg:
        dead.append('braced-round-exempt')

    assert not dead, 'dead round-3 guard(s): %r' % dead
    print('CTRL321 all round-3 controls fired')
    return True


def main():
    pre = pk.read(TARGET, sha1=PRE_SHA1, length=PRE_LEN)
    print('PRE   %s  sha1 %s  %d B' % (TARGET, pk.sha1(pre), len(pre)))
    assert pre.count(ANCHOR) == 1, 'anchor occurs %d times' % pre.count(ANCHOR)
    i = pre.index(ANCHOR)
    assert pre[i - 4:i] == b'\r\n\r\n', 'anchor not preceded by a CRLF blank line'
    print('anchor unique at byte %d (line %d), preceded by a blank line'
          % (i, pk.line_of(pre, i)))

    src = open(os.path.join(HERE, 'payload_src_r3.tex'), 'rb').read()
    assert b'\r' not in src and not src.startswith(b'\xef\xbb\xbf')
    assert all(c < 128 for c in src)
    pay = pk.to_crlf_payload(src)
    print('SRC   sha1 %s  %d B  (LF, ASCII, no BOM)' % (pk.sha1(src), len(src)))
    print('INS   sha1 %s  %d B  CRLF=%d' % (pk.sha1(pay), len(pay), pay.count(pk.CRLF)))

    cfg = pk.GuardConfig(
        start=b'\\paragraph{',
        closer=CLOSER,
        closer_token=b'PROGRAMME CONDITIONAL',
        ascii_only=True,
        max_inline=90,
        closure_check=True,
        escape_checks=True,
        allow_inline_split=False,
        process_words=PROCESS_WORDS_R3,
        token_counts={t: 1 for t in TOKENS},
        extra_forbidden=[(n, re.escape(w)) for n, _c, w in FORBIDDEN],
    )
    pk.check_payload(pay, cfg, verbose=True)
    r3_controls(pay, cfg)

    diff = pk.escape_survival(src, pay)
    assert not diff, ('backslash-command multiset differs between source and '
                      'payload: %r' % diff)
    assert src.count(b'\\') == pay.count(b'\\'), 'backslash count changed'
    print('escape-survival: identical backslash-command multiset and count '
          '(%d backslashes, item-144 guard)' % src.count(b'\\'))

    post = pk.splice_before(pre, ANCHOR, pay)
    pk.splice_report(pre, pay, post, ANCHOR)
    assert len(post) == len(pre) + len(pay), 'POST != PRE + payload bytes'
    out = os.path.join(HERE, 'appH-spliced-r3.tex')
    open(out, 'wb').write(post)
    print('wrote spliced candidate (proposal folder, not the manuscript): %s' % out)

    scratch = tempfile.mkdtemp(prefix='payload-cert-321r3-')
    try:
        ok, _ = pk.compile_cert(scratch, {TARGET: post}, probes=PROBES,
                                fail_pt=2.0, tag='cert321r3')
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
    print('CERT ' + ('PASS' if ok else 'FAIL'))
    print('PAYLOAD sha1 %s  %d B' % (pk.sha1(pay), len(pay)))
    print('PAYLOAD sha256 %s' % hashlib.sha256(pay).hexdigest())
    print('SPLICE  sha1 %s  %d B' % (pk.sha1(post), len(post)))
    print('SPLICE  sha256 %s' % hashlib.sha256(post).hexdigest())
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())