#!/usr/bin/env python3
"""Shared payload hygiene, splice and compile-certificate kit for NAMCG-Lab proposals.

Mechanical plumbing only: it never judges mathematics and never writes outside the paths it is given.
It consolidates the guard / positive-control / canonical-splice / out-of-repo-cert pattern that every
proposal since item 108 re-implemented by hand (make_*.py, cert_*.py), and the lessons recorded for it:
  * every hygiene guard ships an injected positive control that must FIRE (vacuous-guard lesson, item 117);
  * canonical splice replace(anchor, payload+anchor) adds exactly len(payload) bytes, POST is recomputed
    independently by slicing (splice POST accounting);
  * hygiene passes != compiles: the spliced files get an out-of-repo pdflatex certificate (item 108).

Use from a proposal generator (run from the repo root):

    import sys; sys.path.insert(0, 'scripts')
    import payload_kit as pk
    pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1='<PRE sha1>', length=<PRE bytes>)
    payload = pk.to_crlf_payload(open('proposals/NNN-x/payload_src_r1.tex', 'rb').read())
    cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\\r\\n\\r\\n',
                         closer_token=b'Problem~B remains open')
    pk.check_payload(payload, cfg)          # guards + every positive control; raises on failure
    post = pk.splice_before(pre, ANCHOR, payload)
    pk.write_report('proposals/NNN-x', 'r1', pre, payload, post, ANCHOR)

Compile certificate (scratch dir must be outside the repository):

    python scripts/payload_kit.py cert <scratch_dir> chapters/appH-microscopic-proofs.tex=proposals/NNN-x/appH-spliced.tex \\
        [bib/namcg.bib=proposals/NNN-x/namcg-spliced.bib] [--probe "text that must appear in the PDF"]...

Self-test (no repository file is touched):

    python scripts/payload_kit.py selftest

Symbolic/numeric outputs and these hygiene checks are checks, not proofs.
"""
import hashlib
import os
import re
import shutil
import stat
import subprocess
import sys
from dataclasses import dataclass, field

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
CRLF = b'\r\n'


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def read(relpath, sha1=None, length=None):
    """Read repo file bytes; optionally pin its sha1 and length (anchor-critical dispatches re-hash pins)."""
    data = open(os.path.join(ROOT, relpath), 'rb').read()
    got = hashlib.sha1(data).hexdigest()
    if sha1 is not None and got != sha1:
        raise AssertionError('PRE pin mismatch for %s: sha1 %s (expected %s)' % (relpath, got, sha1))
    if length is not None and len(data) != length:
        raise AssertionError('PRE pin mismatch for %s: %d B (expected %d)' % (relpath, len(data), length))
    return data


def to_crlf_payload(src):
    """Normalize source bytes to a CRLF payload ending in exactly one blank line (closer CRLF CRLF)."""
    s = src.replace(CRLF, b'\n').rstrip(b'\n') + b'\n\n'
    return s.replace(b'\n', CRLF)


def chapter_labels(root=ROOT):
    labels = set()
    for dp, _, fs in os.walk(os.path.join(root, 'chapters')):
        for f in fs:
            if f.endswith('.tex'):
                labels.update(re.findall(rb'\\label\{([^}]*)\}', open(os.path.join(dp, f), 'rb').read()))
    return labels


def bib_keys(bib_bytes):
    return set(re.findall(rb'@\w+\{([^,\s]+),', bib_bytes))


# ---------------------------------------------------------------- guards

PROCESS_WORDS = rb'(?i)\b(researcher|gatekeeper|integrator|orchestrator|proposal|as proposed|this package|round)\b'
# Escape-eating guards (item 144 r1, 2026-11-29): a shell heredoc or a non-raw Python string turns the
# backslash of \rho, \right, \nabla, ... into CR/LF (or \t, \b, \f, \a, \v into control bytes, already
# caught by 'control-byte'). The result is valid TeX, so the compile certificate passes; these guards
# work on the payload alone, so they also catch corruption already present in the source file.
ESCAPE_TAIL = (rb'(?m)^(?:ho|ight|angle|abla|ewline|oindent|onumber|eq|eqq|abla|ightarrow|aisebox)'
               rb'(?![A-Za-z])')
DOUBLE_BACKSLASH_CMD = rb'(?<!\\)\\\\[A-Za-z]'
ORPHAN_NAMES = (rb'(?<![\\A-Za-z])(?:rho|theta|Theta|alpha|beta|gamma|delta|Delta|epsilon|varepsilon|'
                rb'tau|nabla|varpi|partial|frac|sigma|Sigma|omega|Omega|ell|kappa|lambda|mu|nu|zeta|'
                rb'operatorname|mathrm|mathbb|mathcal|sqrt)(?![A-Za-z])')
# Ported from the (currently unwired) .claude/hooks/guard.py closure check.
CLOSURE_CLAIM = rb'(?i)Problems?~?\s*[A-Z][0-9A-Za-z-]*\b[^.]{0,40}\b(is|are)\s+(now\s+)?(closed|solved|derived|complete)\b'


@dataclass
class GuardConfig:
    start: bytes = b'\\paragraph{'      # payload must start with this (None to skip)
    closer: bytes = None                # payload must end with this, e.g. b'... PROGRAMME CONDITIONAL.\r\n\r\n'
    closer_token: bytes = None          # must occur exactly once
    labels: set = None                  # allowed \ref/\eqref targets (default: all chapter labels)
    cite_keys: set = None               # allowed \cite keys (None: cite guard skipped)
    ascii_only: bool = True
    allow_new_labels: bool = False
    max_inline: int = 90                # longest inline math body, bytes (right-margin discipline)
    process_words: bytes = PROCESS_WORDS
    closure_check: bool = True          # off only for text quoting the Chapter 17 criterion; say why in the pack
    escape_checks: bool = True          # escape-tail / inline-split / double-backslash-cmd / orphan-name
    allow_inline_split: bool = False    # True only for payloads that wrap \( ... \) across lines on purpose
                                        # (older appH style); say why in the pack
    token_counts: dict = None           # optional pins {b'\\rho': n, ...}: exact counts in the payload
    extra_forbidden: list = field(default_factory=list)  # list of (name, regex bytes)


def guards(p, cfg):
    """Return the list of failed guard names for payload bytes p."""
    labels = cfg.labels if cfg.labels is not None else set()
    bad = []
    if p.startswith(b'\xef\xbb\xbf'): bad.append('bom')
    if cfg.ascii_only and any(c > 127 for c in p): bad.append('non-ascii')
    if re.search(rb'(?<!\r)\n', p): bad.append('bare-lf')
    if re.search(rb'\r(?!\n)', p): bad.append('bare-cr')
    if any((c < 32 and c not in (10, 13)) or c == 127 for c in p): bad.append('control-byte')
    if cfg.start is not None and not p.startswith(cfg.start): bad.append('start')
    if cfg.closer is not None and not p.endswith(cfg.closer): bad.append('closer')
    if cfg.closer_token is not None and p.count(cfg.closer_token) != 1: bad.append('closer-count')
    if re.search(rb'\r\n\r\n\r\n', p): bad.append('double-blank')
    if re.search(rb'[ \t]\r?\n', p): bad.append('trailing-ws')
    if cfg.process_words and re.search(cfg.process_words, p): bad.append('process-language')
    if cfg.closure_check and re.search(CLOSURE_CLAIM, p): bad.append('closure-claim')
    for lab in re.findall(rb'\\(?:ref|eqref|autoref|cref)\{([^}]*)\}', p):
        if lab not in labels: bad.append('label:' + lab.decode('latin-1'))
    if cfg.cite_keys is not None:
        for grp in re.findall(rb'\\cite[tp]?\*?(?:\[[^\]]*\])*\{([^}]*)\}', p):
            for key in grp.split(b','):
                if key.strip() not in cfg.cite_keys: bad.append('cite:' + key.strip().decode('latin-1'))
    if p.count(b'\\[') != p.count(b'\\]'): bad.append('display-balance')
    if p.count(b'\\(') != p.count(b'\\)'): bad.append('inline-balance')
    if p.count(b'{') - p.count(b'\\{') != p.count(b'}') - p.count(b'\\}'): bad.append('brace-balance')
    if not cfg.allow_new_labels and b'\\label{' in p: bad.append('new-label')
    for mth in re.findall(rb'\\\((.*?)\\\)', p, re.S):
        if len(mth) > cfg.max_inline:
            bad.append('long-inline'); break
    if cfg.escape_checks:
        if re.search(ESCAPE_TAIL, p): bad.append('escape-tail')
        if not cfg.allow_inline_split and any(ln.count(b'\\(') != ln.count(b'\\)') for ln in p.split(CRLF)):
            bad.append('inline-split')
        if re.search(DOUBLE_BACKSLASH_CMD, p): bad.append('double-backslash-cmd')
        for mth in re.findall(rb'\\\((.*?)\\\)', p, re.S) + re.findall(rb'\\\[(.*?)\\\]', p, re.S):
            body = re.sub(rb'\\(?:text|mbox|textrm|emph)\{[^}]*\}', b'', mth)
            if re.search(ORPHAN_NAMES, body):
                bad.append('orphan-name'); break
    if cfg.token_counts:
        for tok, n in cfg.token_counts.items():
            got = len(re.findall(re.escape(tok) + rb'(?![A-Za-z])', p))
            if got != n: bad.append('token-count:' + tok.decode('latin-1'))
    for name, rx in cfg.extra_forbidden:
        if re.search(rx, p): bad.append(name)
    return bad


def escape_survival(src, payload):
    """Backslash-command multiset of src (LF or CRLF) must equal that of payload; return the differences.
    Catches corruption introduced between source and payload (e.g. a non-raw generator string); corruption
    already in src is the job of the escape guards above."""
    from collections import Counter
    rx = rb'\\[A-Za-z]+'
    a, b = Counter(re.findall(rx, src)), Counter(re.findall(rx, payload))
    return {k.decode('latin-1'): (a[k], b[k]) for k in set(a) | set(b) if a[k] != b[k]}


def _inject(p, s):
    """Insert s at the first space after byte 12 (inside the paragraph body)."""
    i = p.find(b' ', min(12, max(len(p) - 1, 0)))
    if i < 0:
        i = len(p) // 2
    return p[:i] + s + p[i:]


def positive_controls(p, cfg):
    """Mutations of p, each of which must make the named guard fire."""
    c = {
        'bom': b'\xef\xbb\xbf' + p,
        'bare-lf': p.replace(CRLF, b'\n', 1),
        'bare-cr': _inject(p, b'\r'),
        'control-byte': _inject(p, b'\x07'),
        'double-blank': _inject(p, b'\r\n\r\n\r\n'),
        'trailing-ws': _inject(p, b' \t\r\nx'),
        'label:no-such-label-kit': _inject(p, b' \\ref{no-such-label-kit} '),
        'display-balance': _inject(p, b'\\['),
        'inline-balance': _inject(p, b'\\('),
        'brace-balance': _inject(p, b'{'),
        'long-inline': _inject(p, b' \\(' + b'a+' * (cfg.max_inline // 2 + 1) + b'a\\) '),
    }
    if cfg.ascii_only: c['non-ascii'] = _inject(p, b'\xc3\xa9')
    if cfg.start is not None: c['start'] = b'x' + p
    if cfg.closer is not None: c['closer'] = p[:-2] if p.endswith(cfg.closer) else p
    if cfg.closer_token is not None: c['closer-count'] = _inject(p, b' ' + cfg.closer_token + b'. ')
    if cfg.closure_check: c['closure-claim'] = _inject(p, b' Problem~B is now solved. ')
    if cfg.process_words: c['process-language'] = _inject(p, b' as proposed ')
    if cfg.cite_keys is not None: c['cite:NoSuchKeyKit1999'] = _inject(p, b' \\cite{NoSuchKeyKit1999} ')
    if not cfg.allow_new_labels: c['new-label'] = _inject(p, b'\\label{kit-x}')
    if cfg.escape_checks:
        c['escape-tail'] = _inject(p, b' \\(\\delta\r\nho=0\\) ')        # the item-144 corruption
        if not cfg.allow_inline_split:
            c['inline-split'] = _inject(p, b' \\(a+\r\nb\\) ')
        c['double-backslash-cmd'] = _inject(p, b' \\\\rho ')
        c['orphan-name'] = _inject(p, b' \\(x+rho\\) ')
    if cfg.token_counts:
        tok = next(iter(cfg.token_counts))
        c['token-count:' + tok.decode('latin-1')] = _inject(p, b' \\(' + tok + b'\\) ')
    return c


def check_payload(p, cfg, verbose=True):
    """Run all guards on p, then every positive control; raise AssertionError unless clean and all FIRE."""
    if cfg.labels is None:
        cfg.labels = chapter_labels()
    bad = guards(p, cfg)
    if verbose:
        print('payload guards: ' + ('CLEAN' if not bad else repr(bad)))
    if bad:
        raise AssertionError('payload guards failed: %r' % bad)
    dead = []
    for name, mut in positive_controls(p, cfg).items():
        fired = name in guards(mut, cfg)
        if verbose:
            print('CTRL-%s %s' % ('FIRED' if fired else 'DEAD', name))
        if not fired:
            dead.append(name)
    if dead:
        raise AssertionError('dead guard(s), positive control did not fire: %r' % dead)
    return True


def bib_guards(e, keys_pre):
    bad = []
    if any(c > 127 for c in e): bad.append('bib-non-ascii')
    if re.search(rb'(?<!\r)\n', e): bad.append('bib-bare-lf')
    if re.search(rb'[ \t]\r?\n', e): bad.append('bib-trailing-ws')
    if not e.endswith(b'}\r\n'): bad.append('bib-end')
    k = re.findall(rb'@\w+\{([^,]+),', e)
    if len(k) != 1 or k[0] in keys_pre: bad.append('bib-key')
    if e.count(b'{') != e.count(b'}'): bad.append('bib-brace')
    return bad


def check_bib_entry(e, keys_pre, verbose=True):
    bad = bib_guards(e, keys_pre)
    if verbose:
        print('bib guards: ' + ('CLEAN' if not bad else repr(bad)))
    if bad:
        raise AssertionError('bib guards failed: %r' % bad)
    key = re.findall(rb'@\w+\{([^,]+),', e)[0]
    i = e.index(b',\r\n') + 3 if b',\r\n' in e else len(e) // 2
    controls = {
        'bib-non-ascii': e[:i] + b'\xc3\xa9' + e[i:],
        'bib-bare-lf': e.replace(CRLF, b'\n', 1),
        'bib-trailing-ws': e.replace(b',\r\n', b', \r\n', 1),
        'bib-end': e[:-2],
        'bib-key': e.replace(key, next(iter(keys_pre)), 1) if keys_pre else e.replace(key, b'', 1),
        'bib-brace': e[:i] + b'{' + e[i:],
    }
    dead = [n for n, m in controls.items() if n not in bib_guards(m, keys_pre)]
    if verbose:
        for n in controls:
            print('BCTRL-%s %s' % ('DEAD' if n in dead else 'FIRED', n))
    if dead:
        raise AssertionError('dead bib guard(s): %r' % dead)
    return True


# ---------------------------------------------------------------- splices

def splice_before(pre, anchor, payload, require_blank_before=True):
    """Canonical splice: insert payload immediately before the unique anchor. POST recomputed by slicing."""
    assert pre.count(anchor) == 1, 'anchor occurs %d times (must be exactly once)' % pre.count(anchor)
    i = pre.index(anchor)
    if require_blank_before:
        assert pre[i - 4:i] == b'\r\n\r\n', 'anchor not preceded by a CRLF blank line'
    assert payload.endswith(b'\r\n\r\n'), 'payload must end with closer CRLF CRLF to keep the blank-line join'
    assert pre.count(payload) == 0, 'payload already present in PRE'
    post = pre.replace(anchor, payload + anchor, 1)
    assert post == pre[:i] + payload + pre[i:], 'replace/slice disagreement'
    assert len(post) == len(pre) + len(payload)
    assert post.count(anchor) == 1 and post.count(payload) == 1
    return post


def replace_once(pre, old, new):
    """In-line correction: old must occur exactly once; byte accounting asserted."""
    assert pre.count(old) == 1, 'old text occurs %d times (must be exactly once)' % pre.count(old)
    i = pre.index(old)
    post = pre[:i] + new + pre[i + len(old):]
    assert len(post) == len(pre) - len(old) + len(new)
    assert post == pre.replace(old, new, 1)
    return post


def append_bib(bib, entry):
    assert bib.endswith(b'}\r\n'), 'bib must end with }CRLF'
    post = bib + CRLF + entry
    assert len(post) == len(bib) + 2 + len(entry)
    return post


def line_of(data, i):
    return data[:i].count(b'\n') + 1


def splice_report(pre, payload, post, anchor):
    i = pre.index(anchor)
    lines = [
        'PRE   sha1 %s  %d B' % (sha1(pre), len(pre)),
        'INS   sha1 %s  %d B  CRLF=%d' % (sha1(payload), len(payload), payload.count(CRLF)),
        'POST  sha1 %s  %d B' % (sha1(post), len(post)),
        'anchor PRE line %d, POST line %d' % (line_of(pre, i), line_of(post, post.index(anchor))),
        'payload POST lines %d-%d' % (line_of(pre, i), line_of(pre, i) + payload.count(b'\n') - 1),
    ]
    for l in lines:
        print(l)
    return lines


# ---------------------------------------------------------------- compile certificate

def _onerr(func, path, exc):
    os.chmod(path, stat.S_IWRITE)
    func(path)


def _rm(d):
    if os.path.exists(d):
        shutil.rmtree(d, onerror=_onerr)


def compile_cert(scratch, replacements, probes=(), fail_pt=2.0, tag='cert', keep=False):
    """Out-of-repo compile certificate.

    replacements: {repo-relative path: bytes} written over the copied sources. Runs
    pdflatex; bibtex; pdflatex; pdflatex, scans the log (undefined/multiply-defined, Overfull \\hbox > fail_pt),
    probes the PDF text, and runs git diff --check (PRE vs POST of each replaced file) in a throwaway repository
    with core.autocrlf=input plus an injected trailing-space control that must fail. Returns (ok, lines).
    """
    scratch = os.path.abspath(scratch)
    assert not os.path.normcase(scratch).startswith(os.path.normcase(ROOT)), 'scratch dir must be outside the repository'
    D = os.path.join(scratch, tag + '-src')
    G = os.path.join(scratch, tag + '-git')
    _rm(D); _rm(G)
    os.makedirs(D)
    out = []
    say = lambda s: (out.append(s), print(s))
    for f in ['namcg-book7.tex', 'namcg-book.jpg', 'namcg-cover2.pdf'] + [
            x for x in os.listdir(ROOT) if x.startswith('graphic-') and x.endswith('.png')]:
        if os.path.exists(os.path.join(ROOT, f)):
            shutil.copy2(os.path.join(ROOT, f), D)
    for sub in ['chapters', 'bib', 'figs', 'frontmatter']:
        if os.path.isdir(os.path.join(ROOT, sub)):
            shutil.copytree(os.path.join(ROOT, sub), os.path.join(D, sub))
    say('compile certificate (%s): out-of-repo copy of namcg-book7.tex, chapters/, bib/, figs/, frontmatter/, graphics' % tag)
    for rp, data in replacements.items():
        assert os.path.exists(os.path.join(D, rp)), 'replacement target not in source copy: ' + rp
        open(os.path.join(D, rp), 'wb').write(data)
        say('%s %s (%d B)' % (sha1(data), rp, len(data)))
    run = lambda cmd, cwd=D: subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, errors='replace', timeout=900)
    tex = ['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'namcg-book7.tex']
    rcs = [run(c).returncode for c in (tex, ['bibtex', 'namcg-book7'], tex, tex)]
    say('sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=%s' % rcs)
    log = open(os.path.join(D, 'namcg-book7.log'), 'rb').read().decode('latin-1') if os.path.exists(os.path.join(D, 'namcg-book7.log')) else ''
    blg = open(os.path.join(D, 'namcg-book7.blg'), 'rb').read().decode('latin-1') if os.path.exists(os.path.join(D, 'namcg-book7.blg')) else ''
    ucit = len(re.findall(r"Citation `.*' on page .* undefined", log))
    uref = len(re.findall(r"Reference `.*' on page .* undefined", log))
    mult = len(re.findall(r'multiply[- ]defined', log))
    say('undefined citations: %d, undefined references: %d, multiply defined: %d, "There were undefined": %d'
        % (ucit, uref, mult, log.count('There were undefined')))
    say('bibtex Warning--: %d' % blg.count('Warning--'))
    boxes = [float(m.group(1)) for m in re.finditer(r'Overfull \\hbox \(([\d.]+)pt too wide\)', log)]
    big = [b for b in boxes if b > fail_pt]
    say('Overfull hbox: total %d, > %.1fpt %d, max %.3fpt' % (len(boxes), fail_pt, len(big), max(boxes) if boxes else 0.0))
    m = re.search(r'Output written on .*?\((\d+) pages, (\d+) bytes\)', log)
    say('Output written: %s pages, %s bytes' % (m.group(1), m.group(2)) if m else 'NO OUTPUT')
    probe_ok = True
    if probes:
        if shutil.which('pdftotext') and m:
            txt = subprocess.run(['pdftotext', '-enc', 'UTF-8', os.path.join(D, 'namcg-book7.pdf'), '-'],
                                 capture_output=True).stdout.decode('utf-8', 'replace')
            flat = re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', txt))
            for pr in probes:
                n = flat.count(pr)
                say('probe %r: %d' % (pr, n))
                probe_ok = probe_ok and n > 0
        else:
            say('probes SKIPPED (pdftotext missing or no PDF)')
            probe_ok = False
    # build_check-form whitespace check in a throwaway repository
    os.makedirs(G)
    g = lambda *a: run(['git'] + list(a), cwd=G)
    g('init', '-q'); g('config', 'core.autocrlf', 'input'); g('config', 'user.email', 'cert@localhost'); g('config', 'user.name', 'cert')
    names = {}
    for k, rp in enumerate(replacements):
        names[rp] = 'f%d_%s' % (k, os.path.basename(rp))
        open(os.path.join(G, names[rp]), 'wb').write(open(os.path.join(ROOT, rp), 'rb').read())
    g('add', '.'); g('commit', '-qm', 'pre')
    for rp, data in replacements.items():
        open(os.path.join(G, names[rp]), 'wb').write(data)
    r = g('diff', '--check')
    say('throwaway repo (core.autocrlf=input): git diff --check rc=%d, %d lines' % (r.returncode, len(r.stdout.splitlines())))
    ctrl_ok = True
    if replacements:
        rp0, d0 = next(iter(replacements.items()))
        open(os.path.join(G, names[rp0]), 'wb').write(d0 + b'kit-control \r\n')
        r2 = g('diff', '--check')
        ctrl_ok = r2.returncode != 0
        say('control (trailing space injected): git diff --check rc=%d -> %s' % (r2.returncode, 'FIRED' if ctrl_ok else 'DEAD'))
    if not keep:
        _rm(D); _rm(G)
        say('scratch trees removed: %s' % (not os.path.exists(D) and not os.path.exists(G)))
    ok = (rcs[0] == 0 and rcs[2] == 0 and rcs[3] == 0 and ucit == 0 and uref == 0 and mult == 0
          and not big and m is not None and r.returncode == 0 and ctrl_ok and probe_ok)
    say('CERT ' + ('PASS' if ok else 'FAIL'))
    return ok, out


# ---------------------------------------------------------------- self-test

def selftest():
    """Exercise every guard, control and splice invariant on synthetic bytes. Touches no repository file."""
    closer = b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n'
    src = (b'\\paragraph{Kit test.} Keep the \\(x+y\\) relation of Section~\\ref{sec:a}, see \\cite{K1}.\n'
           b'\\[ a=b \\]\nProblem~B remains open and PROGRAMME CONDITIONAL.\n')
    p = to_crlf_payload(src)
    assert p.endswith(closer) and b'\n' not in p.replace(CRLF, b'')
    cfg = GuardConfig(closer=closer, closer_token=b'Problem~B remains open', labels={b'sec:a'}, cite_keys={b'K1'})
    check_payload(p, cfg, verbose=False)
    # negative teeth: each listed defect must be reported on a real-looking payload
    assert 'trailing-ws' in guards(b'x \r\n', GuardConfig(start=None))
    assert 'trailing-ws' in guards(b'x\t\n', GuardConfig(start=None))
    assert 'trailing-ws' not in guards(b'x\r\n', GuardConfig(start=None))
    assert 'closure-claim' in guards(b'Problem~D1 is now derived.', GuardConfig(start=None))
    assert 'closure-claim' not in guards(b'Problem~B remains open.', GuardConfig(start=None))
    assert 'brace-balance' not in guards(b'\\{a\\} {b}', GuardConfig(start=None))
    # escape-eating teeth (item 144 r1): the literal corrupted bytes, and clean look-alikes that must pass
    g0 = GuardConfig(start=None)
    assert 'escape-tail' in guards(b'with \\(\\delta\r\nho=0\\) here', g0)
    assert 'inline-split' in guards(b'with \\(\\delta\r\nho=0\\) here', g0)
    assert 'orphan-name' in guards(b'\\(\\delta rho\\)', g0)
    assert 'double-backslash-cmd' in guards(b'a \\\\theta b', g0)
    clean = b'\\(\\delta\\rho=0\\) and \\(\\operatorname{tr}\\nabla\\) hold.\r\nhold the line \\(x\\).'
    assert not [b_ for b_ in guards(clean, g0) if b_ in
                ('escape-tail', 'inline-split', 'double-backslash-cmd', 'orphan-name')], guards(clean, g0)
    assert escape_survival(b'\\rho \\delta', b'\\delta\r\nho') == {'\\rho': (1, 0)}
    assert escape_survival(b'\\rho\n\\delta', b'\\rho\r\n\\delta') == {}
    gp = GuardConfig(start=None, token_counts={b'\\rho': 1})
    assert 'token-count:\\rho' not in guards(b'\\(\\rho\\)', gp)
    assert 'token-count:\\rho' in guards(b'\\(\\rho\\rho\\)', gp)
    assert 'token-count:\\rho' not in guards(b'\\(\\rho\\rhohat\\)', gp)
    try:
        check_payload(p.replace(b'sec:a', b'sec:zz'), cfg, verbose=False)
        raise RuntimeError('unknown label not caught')
    except AssertionError:
        pass
    # splice invariants
    anchor = b'\\paragraph{Next.}'
    pre = b'A.\r\n\r\n' + anchor + b' B.\r\n'
    post = splice_before(pre, anchor, p)
    assert post == b'A.\r\n\r\n' + p + anchor + b' B.\r\n'
    for badpre in (pre + anchor, b'A.\r\n' + anchor):
        try:
            splice_before(badpre, anchor, p)
            raise RuntimeError('bad anchor context not caught')
        except AssertionError:
            pass
    assert replace_once(b'abcab_', b'ca', b'XY') == b'abXYb_'
    try:
        replace_once(b'abab', b'ab', b'x')
        raise RuntimeError('duplicate old text not caught')
    except AssertionError:
        pass
    e = b'@article{K2,\r\n  title = {T},\r\n  year  = {2000}\r\n}\r\n'
    check_bib_entry(e, {b'K1'}, verbose=False)
    assert append_bib(b'@misc{K1,\r\n}\r\n', e).endswith(e)
    print('SELFTEST PASS (%d positive controls fired; splice/replace/bib invariants hold)'
          % len(positive_controls(p, cfg)))
    return True


def main(argv):
    if len(argv) < 2 or argv[1] in ('-h', '--help'):
        print(__doc__)
        return 0
    if argv[1] == 'selftest':
        selftest()
        return 0
    if argv[1] == 'cert':
        scratch = argv[2]
        reps, probes, keep, k = {}, [], False, 3
        while k < len(argv):
            a = argv[k]
            if a == '--probe':
                probes.append(argv[k + 1]); k += 2; continue
            if a == '--keep':
                keep = True; k += 1; continue
            rp, src = a.split('=', 1)
            reps[rp.replace('\\', '/')] = open(src, 'rb').read()
            k += 1
        ok, _ = compile_cert(scratch, reps, probes=probes, keep=keep)
        return 0 if ok else 1
    print('unknown command: ' + argv[1])
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv))
