r"""Item 243 r2 -- canonical payload generator (fail-closed).

Source: the authored payload_243_r2.tex built by mk243_r2_payload.py from
payload_243_r1.tex (LF, no trailing blank).  This script
normalises it to the canonical form (CRLF-only, trailing blank line EMBEDDED so
the file ends \r\n\r\n, pure ASCII, no BOM) and emits
payload_243_r2_canonical.tex, then runs the fail-closed checks:

  G1  byte invariants (ASCII-only, CRLF-only, no BOM, trailing blank embedded,
      no double blank, no trailing whitespace);
  G2  payload_kit guards with the chapter label set, the closer and the
      no-new-label / max-inline pins, plus the kit's own injected positive controls;
  G3  six PROJECT regression guards inherited from r1, each with an injected
      positive control that must fire;
  G3b THIRTEEN r2 guards: the five corrections S1, S2, S3a, S3b and the Finding 4
      wording must each occur exactly once, and the four r1 false strings must
      each be absent.  Every one has an injected positive control (needle
      removed for a REQUIRED, needle inserted for a FORBIDDEN) that must fire;
  G4  backslash-escape survival against the authored source (command multiset);
  G5  splice accounting against the LIVE appH: anchor uniqueness, anchor line,
      the byte-exact POST recomputed independently, and the line/byte deltas.

Writes ONLY payload_243_r2_canonical.tex.   Run:  python -I gen243_r2.py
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

SRC = os.path.join(HERE, 'payload_243_r2.tex')
OUT = os.path.join(HERE, 'payload_243_r2_canonical.tex')
APP = os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex')
ANCHOR = b"\\paragraph{Which first law is established (conditional; not closure).}"

PRE_SHA1 = 'f0d6b98e7e0618f5b42179f0f29d88ea112405c5'
PRE_LEN = 1379493
ANCHOR_LINE = 2503

CLOSER_TOKEN = b'which remains open.'

# ---- G3: project regression guards.  This package must NOT say any of these.
EXTRA = [
    (b'no-criterion-theorem-general', rb'criterion is (?:a )?(?:theorem|proved) in general'),
    (b'no-cray-finiteness-generic', rb'generic certified data[^.]*converges'),
    (b'no-namcg-occupies-cell', rb'doubling[- ]gluing[^.]*occup(?:y|ies|ied) the zero cell'),
    (b'no-criterion-extends', rb'criterion extends'),
    (b'no-quarantined-artifacts', rb'628\.8|1\.25e13'),
    (b'no-status-label-change', rb'(?:Status|Priority|Completion):[^.]*\b(?:CLOSED|RESOLVED|SOLVED)\b'),
]
EXTRA_CTRL = [
    rb' x the criterion is proved in general y ',
    rb' x on generic certified data the sum converges y ',
    rb' x the NAMCG doubling gluing occupies the zero cell y ',
    rb' x the criterion extends to the per-ray class y ',
    rb' x the energy is 628.8 and 1.25e13 y ',
    rb' x Status: CLOSED and Priority: RESOLVED y ',
]

# ---- G3b: r2 corrections must be present, r1 falsehoods must be gone ----
REQUIRED = [
    ('req-s1-coefficient', b'whose \\(\\sin^2(\\pi\\mu)\\) coefficient is negative for positive \\(\\tau_0,\\tau_1\\)', 'req'),
    ('req-s1-endpoint', b'to \\(2-(\\tau_0+\\tau_1)^2/T\\) at \\(\\mu=1/2\\)', 'req'),
    ('req-s1-sum', b'sum to \\((\\tau_0^2+1)(\\tau_1^2+1)/T\\)', 'req'),
    ('req-s2-positivity', b'when every \\(\\tau_j\\) is positive it cannot fall below \\(2\\)', 'req'),
    ('req-s2-missing', b'the bottom channel can still be missing on this sub-class whenever \\(T\\neq1\\)', 'req'),
    ('req-s3a-qualifier', b'so for \\(\\eta\\neq0\\) the certified roots solve', 'req'),
    ('req-s3b-qualifier', b'For \\(\\eta\\neq0\\) the zero cell \\((0,1/(2n))\\) is occupied exactly when', 'req'),
    ('req-s3b-exception', b'while at \\(\\eta=0\\) the certified set is the free lattice \\(\\mu\\in\\tfrac1n\\mathbb{Z}\\) recorded above and the open cell is empty', 'req'),
    ('req-f4-wording', b'the scalar vanishing-jump transmission data together with the recorded gluings', 'req'),
    ('forbid-s1-false-coef', b'second coefficient equals', 'forbid'),
    ('forbid-s1-false-end', b'to \\(-(\\tau_0+\\tau_1)^2/T\\)', 'forbid'),
    ('forbid-s2-false-clause', b'is not available to them', 'forbid'),
    ('forbid-s3b-unqualified', b'The zero cell \\((0,1/(2n))\\) is occupied exactly when', 'forbid'),
]


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def cmd_multiset(b):
    return Counter(re.findall(rb'\\[A-Za-z]+', b))


def main():
    src = open(SRC, 'rb').read()
    print('authored source        sha1 %s  %d B  CRLF=%d  LF=%d'
          % (sha1(src), len(src), src.count(CRLF), src.count(b'\n')))
    assert src.count(CRLF) == 0, 'authored source must be LF-only before normalisation'
    assert all(c < 128 for c in src), 'authored source is not pure ASCII'
    assert not src.endswith(b'\n\n'), 'authored source already has a trailing blank line'

    # ------------------------------- G1 normalisation + byte invariants
    body = src.rstrip(b'\r\n')
    p = body.replace(b'\n', CRLF) + CRLF + CRLF
    assert not p.startswith(b'\xef\xbb\xbf'), 'BOM'
    assert all(c < 128 for c in p), 'non-ascii byte present'
    assert not re.search(rb'(?<!\r)\n', p), 'bare LF'
    assert not re.search(rb'\r(?!\n)', p), 'bare CR'
    assert p.endswith(b'\r\n\r\n'), 'trailing blank line not embedded'
    assert not re.search(rb'\r\n\r\n\r\n', p), 'double blank line'
    assert not re.search(rb'[ \t]\r?\n', p), 'trailing whitespace'
    print('G1 byte invariants: ASCII-only, CRLF-only, no BOM, trailing blank embedded,'
          ' no double blank, no trailing ws')
    print('   PRE-build payload sha1 %s  %d B  CRLF=%d  lines=%d'
          % (sha1(p), len(p), p.count(CRLF), p.count(CRLF) + 1))

    # ------------------------------- G2 payload_kit guards
    labels = kit.chapter_labels()
    cfg = kit.GuardConfig(
        start=b'\\paragraph{',
        closer=CLOSER_TOKEN + b'\r\n\r\n',
        closer_token=CLOSER_TOKEN,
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
    print('G2 GuardConfig: closer %r ; closer_token count %d ; NO new label ; max_inline=%d'
          % (cfg.closer, p.count(cfg.closer_token), cfg.max_inline))
    kit.check_payload(p, cfg, verbose=True)
    assert kit.guards(p, cfg) == [], 'canonical payload trips a kit guard'

    print('   (check_payload above already ran every kit positive control and asserted it FIRED)')

    # ------------------------------- G3 project guards + injected controls
    dead = []
    for (name, _rx), inj in zip(EXTRA, EXTRA_CTRL):
        h = len(p) // 2
        fired = name in kit.guards(p[:h] + inj + p[h:], cfg)
        print('   CTRL-%s  %s' % ('FIRED' if fired else 'DEAD', name.decode()))
        if not fired:
            dead.append(name)
    assert not dead, 'dead project guard(s): %r' % dead
    assert kit.guards(p, cfg) == [], 'canonical payload trips a project guard'

    # ------------------------------- G3b r2 REQUIRED / FORBIDDEN guards
    def req_guards(q, cfg_):
        v = []
        for nm, nd, kind in REQUIRED:
            c = q.count(nd)
            if kind == 'req' and c != 1:
                v.append(nm)
            if kind == 'forbid' and c != 0:
                v.append(nm)
        return v

    print('G3b r2 correction guards: %d REQUIRED + %d FORBIDDEN'
          % (sum(1 for r in REQUIRED if r[2] == 'req'),
             sum(1 for r in REQUIRED if r[2] == 'forbid')))
    assert req_guards(p, cfg) == [], 'r2 payload misses a required correction'
    dead = []
    for nm, nd, kind in REQUIRED:
        if kind == 'req':
            inj_bad = p.replace(nd, b'', 1)
        else:
            h = len(p) // 2
            inj_bad = p[:h] + nd + p[h:]
        fired = nm in req_guards(inj_bad, cfg)
        print('   CTRL-%-26s %s' % (('FIRED' if fired else 'DEAD'), nm))
        if not fired:
            dead.append(nm)
    assert not dead, 'dead r2 correction guard(s): %r' % dead

    # ------------------------------- G4 backslash-escape survival
    cs, cp = cmd_multiset(src), cmd_multiset(p)
    diff = {k.decode(): (cs[k], cp[k], cp[k] - cs[k])
            for k in set(cs) | set(cp) if cs[k] != cp[k]}
    ncmd = sum(cp.values())
    print('G4 escape survival: %d command tokens over %d distinct; deltas %r'
          % (ncmd, len(cp), dict(sorted(diff.items()))))
    assert ncmd > 40, 'too few backslash commands (escape-eating suspect)'
    for probe in (rb'\tau', rb'\mu', rb'\cosh', rb'\operatorname', rb'\begin', rb'\paragraph'):
        assert cp[probe] >= cs[probe], 'command %r lost tokens in normalisation' % probe
    # a deliberate escape-eating control: a non-raw string would turn \rho into CR
    probe_b = p.replace(rb'\tau_0', rb'\rho_0')
    assert rb'\rho_0' in probe_b and probe_b.count(b'\r\r') == 0, 'escape control malformed'
    print('   escape control: \\tau_0 -> \\rho_0 survives as 5 literal bytes (no CR eating)')

    # ------------------------------- G5 splice accounting against the LIVE appH
    pre = open(APP, 'rb').read()
    print('G5 PRE appH sha1 %s  %d B  CRLF=%d' % (sha1(pre), len(pre), pre.count(CRLF)))
    assert sha1(pre) == PRE_SHA1, 'appH pin moved'
    assert len(pre) == PRE_LEN, 'appH length pin moved'
    assert pre.count(ANCHOR) == 1, 'anchor count %d (must be 1)' % pre.count(ANCHOR)
    i = pre.index(ANCHOR)
    assert pre[i - 4:i] == CRLF * 2, 'anchor not preceded by a CRLF blank line'
    assert pre[:i].count(CRLF) + 1 == ANCHOR_LINE, 'anchor not at line %d' % ANCHOR_LINE
    print('   anchor unique, at line %d, byte offset %d, preceded by a blank line'
          % (ANCHOR_LINE, i))

    post = pre[:i] + p + pre[i:]
    assert len(post) == len(pre) + len(p), 'POST length mismatch'
    assert post.count(ANCHOR) == 1, 'POST anchor count moved'
    j = post.index(ANCHOR)
    assert j == i + len(p), 'anchor moved by more than the payload'
    assert post[:i] == pre[:i] and post[i + len(p):] == pre[i:], 'POST is not a pure insertion'
    assert post.count(b'\n') - post.count(b'\r\n') == 0, 'POST has a bare LF'
    print('   INS  payload %d B / %d CRLF lines' % (len(p), p.count(CRLF)))
    print('   POST sha1 %s  %d B  CRLF=%d  (anchor -> line %d)'
          % (sha1(post), len(post), post.count(CRLF), post[:j].count(CRLF) + 1))
    print('   deltas: %+d B, %+d lines, 0 deletions' % (len(p), p.count(CRLF)))

    open(OUT, 'wb').write(p)
    print('WROTE %s  sha1 %s  %d B' % (os.path.basename(OUT), sha1(p), len(p)))


if __name__ == '__main__':
    main()