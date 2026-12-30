# -*- coding: utf-8 -*-
"""Generator for the 322 round-1 payload: kit guards + kit positive controls +
round-1 content guards with their own positive controls + escape survival +
canonical splice + out-of-repo compile certificate.

Usage (from the repository root):
    python -I proposals/322-a-smooth-cut-c2-subpoly-bound/make_payload_r1.py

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
# PRE pin re-verified against the live tree this session, from live bytes:
# 1811292 B, sha1 f4f130e1afbcb35ac0be1d6b03c934ebee9630f4, sha256
# 21f9e9562a6068368bf5aae228d3f5394356c1634b52a67d861bd0d1a3e70083, CRLF 10836,
# bare LF 0, bare CR 0, no BOM.  Identical to the item-231 POST pin in the
# ledger (reports/ledger.md ## 231), i.e. appH has not moved since ordinal 231.
PRE_SHA1 = 'f4f130e1afbcb35ac0be1d6b03c934ebee9630f4'
PRE_LEN = 1811292
ANCHOR = (r'\paragraph{Overall sign of the tree-level transfer of the quartic term '
          r'on a constant background (not closure).}').encode('ascii')
CLOSER = b'PROGRAMME CONDITIONAL.\r\n\r\n'

# ---------------------------------------------------------------------------
# Scoped override of the kit's process-language word list (identical to the
# 321 r3 override): the payload uses \operatorname{round}(bn), the separation
# rule prescribed verbatim by the item-231 payload (appH L3168) and used by the
# pack's own m_of.  `round` is a mathematics function name there, not process
# language.  The override narrows ONLY the braced form via a lookbehind; the
# kit's own positive control (inject b' as proposed ') still fires, and the
# r1_controls below prove prose "round" still fires while \operatorname{round}
# does not.
# ---------------------------------------------------------------------------
PROCESS_WORDS_R1 = (rb'(?i)\b(researcher|gatekeeper|integrator|orchestrator|proposal'
                    rb'|as proposed|this package|(?<!\{)round)\b')

# ---------------------------------------------------------------------------
# Round-1 content guards.  Each extra_forbidden entry is a plausible defect
# (arithmetic slip, overclaim, bound confusion); the positive control mutates
# the payload correct -> wrong and asserts the named guard FIRES (item-117:
# a guard that cannot fire is a decoration).
# ---------------------------------------------------------------------------
FORBIDDEN = [
    # arithmetic: the log^2 coefficient is 35 pi^2/48 = (pi^2/16 + 2 pi^2/3);
    # 35 pi^2/24 is the pre-half value (forgetting the 1/2 from (a+b)^2<=2a^2+2b^2).
    ('wrong-log2-coefficient',
     rb'35\pi^2}{48}',
     rb'35\pi^2}{24}'),
    # overclaim: the paragraph states it is NOT a proof of convergence.
    ('convergence-overclaim',
     rb'not a proof of convergence',
     rb'is a proof of convergence'),
    # bound confusion: ||D^2 g||_1 <= 12/(cn) but R = E_Dg + ||D^2 g||_1 <= 16/(cn);
    # attributing 16 to ||D^2 g||_1 confuses the two.
    ('wrong-R-bound',
     rb'\|D^2g\|_1\le12/(cn)',
     rb'\|D^2g\|_1\le16/(cn)'),
]

# Exact-count presence pins (each must occur once; control removes it).
TOKENS = [
    b'35\\pi^2}{48}',
    b'R\\le16/(cn)',
    b'E_g=g[0]+g[N-1]',
    b'sub-polynomial growth result for the smooth cut',
    b'not a proof of convergence',
    b'two-fold Abel identity',
    b'\\operatorname{round}(bn)',
    b'lattice-end data of \\(g\\)',
]

PROBES = [
    'uniform sub-polynomial bound for the tanh smooth-cut family',
    'sub-polynomial growth result for the smooth cut',
    'lattice-end data',
]


def r1_controls(pay, cfg):
    """Positive controls: every forbidden regex must FIRE on a payload mutated
    to the defect it names; every token pin must FIRE when removed; the narrowed
    process-language override must still fire on prose while passing
    \operatorname{round}."""
    dead = []

    def chk(ok, label):
        print('CTRL322-%s %s' % ('FIRED' if ok else 'DEAD', label))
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
    neg = 'process-language' not in pk.guards(pay + b' {round ', cfg)
    print('CTRL322-%s braced round exempt (negative control: must NOT fire)'
          % ('PASS' if neg else 'FAIL'))
    if not neg:
        dead.append('braced-round-exempt')

    assert not dead, 'dead round-1 guard(s): %r' % dead
    print('CTRL322 all round-1 controls fired')
    return True


def main():
    pre = pk.read(TARGET, sha1=PRE_SHA1, length=PRE_LEN)
    print('PRE   %s  sha1 %s  %d B' % (TARGET, pk.sha1(pre), len(pre)))
    assert pre.count(ANCHOR) == 1, 'anchor occurs %d times' % pre.count(ANCHOR)
    i = pre.index(ANCHOR)
    assert pre[i - 4:i] == b'\r\n\r\n', 'anchor not preceded by a CRLF blank line'
    print('anchor unique at byte %d (line %d), preceded by a blank line'
          % (i, pk.line_of(pre, i)))

    src = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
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
        process_words=PROCESS_WORDS_R1,
        token_counts={t: 1 for t in TOKENS},
        extra_forbidden=[(n, re.escape(w)) for n, _c, w in FORBIDDEN],
    )
    pk.check_payload(pay, cfg, verbose=True)
    r1_controls(pay, cfg)

    diff = pk.escape_survival(src, pay)
    assert not diff, ('backslash-command multiset differs between source and '
                      'payload: %r' % diff)
    assert src.count(b'\\') == pay.count(b'\\'), 'backslash count changed'
    print('escape-survival: identical backslash-command multiset and count '
          '(%d backslashes, item-144 guard)' % src.count(b'\\'))

    post = pk.splice_before(pre, ANCHOR, pay)
    pk.splice_report(pre, pay, post, ANCHOR)
    assert len(post) == len(pre) + len(pay), 'POST != PRE + payload bytes'
    out = os.path.join(HERE, 'appH-spliced-r1.tex')
    open(out, 'wb').write(post)
    print('wrote spliced candidate (proposal folder, not the manuscript): %s' % out)

    scratch = tempfile.mkdtemp(prefix='payload-cert-322r1-')
    try:
        ok, _ = pk.compile_cert(scratch, {TARGET: post}, probes=PROBES,
                                fail_pt=2.0, tag='cert322r1')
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