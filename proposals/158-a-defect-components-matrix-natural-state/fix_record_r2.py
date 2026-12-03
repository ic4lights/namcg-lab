#!/usr/bin/env python3
"""fix_record_r2.py -- one-shot audited record fix for proposals/158 round 2
(review-r1 findings 1-3, recommended disposition R1), following the item-157 r2 convention.

Applies EXACTLY the four gatekeeper-authorized replacements from review-r1.md
"## Corrected snippet" to proposal-r1.md (record text only; no manuscript, payload or
script touched):
  (a) L66-71 scope-note paragraph  -> fenced block 1 (the t->-inf paragraph is replaced
      from its start string through "is the same profile fact."; the "Verified
      numerically:" sentence that follows is kept and is true as stated);
  (b) L126 tier row               -> inline backticked replacement (M1 sourcing fix);
  (c) L133-136 "Decisions taken" first bullet -> fenced block 2;
  (d) L123 tier-row parenthetical -> inline double-quoted replacement (M2 sourcing fix).
Replacement strings are EXTRACTED from review-r1.md at runtime (byte-identity by
construction) with expectation asserts. EOL convention: the record markdown is LF-only
(verified: all 210 newlines of the pinned pre-bytes are bare LF; review-r1.md likewise)
and is written back LF-only -- the .tex CRLF rule does not apply here, and converting
the whole record would be a non-minimal change to gatekeeper-read text. Guards reject
any CR (stray or converted) and any BOM. The superseded bytes are preserved first:
proposal-r1.md is copied unchanged to proposal-r1-submitted.md before any edit, and both
endpoints are pinned (item-118 convention). The fixer refuses to run unless the live
target equals the pre-fix pin and the live chapters/appH-microscopic-proofs.tex equals
its pin, so a second application cannot silently double-apply. Every guard has a
self-injected positive control (--selftest, no writes).

Run:  python -I fix_record_r2.py --selftest   (guard positive controls; NO file writes)
      python -I fix_record_r2.py              (apply once; refuses unless pins match)
"""
import difflib
import hashlib
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
TARGET = os.path.join(HERE, 'proposal-r1.md')
SUBMITTED = os.path.join(HERE, 'proposal-r1-submitted.md')
REVIEW = os.path.join(HERE, 'review-r1.md')
APPH = os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex')

PIN_SHA1 = '97a6e5b28bd17d88121ea3a83636683cd8a8d10d'
PIN_SIZE = 13547
APPH_SHA = 'b0758af7d08b0fcbb16a76c39fcfa8729378a971'
APPH_SIZE = 1008344

NL = '\n'
START_A = 'Scope note (why the statement is restricted to extension domains):'
END_A_MARK = 'Verified numerically: profile ODE'
START_C = '- Subject of D1 restricted to'
END_C_MARK = '- Vocabulary taken from the record:'
WITHDRAWN = ['W#', 'W\\#', 'CWC', 'even in sigma', 'even in \\sigma', 'theta even in sigma']


class GuardFail(Exception):
    pass


def sha1(b):
    return hashlib.sha1(b).hexdigest()


class Pin(object):
    """Mutable pin so controls can exercise guards_pre past G1/G2; apply uses real pin."""
    sha1, size = PIN_SHA1, PIN_SIZE


# ---------------------------------------------------------------- extraction

def extract():
    """Pull the four authorized replacements out of review-r1.md (LF-normalized)."""
    rv = open(REVIEW, 'rb').read().decode('utf-8').replace('\r\n', NL)
    idx = rv.index('## Corrected snippet')
    seg = rv[idx:]
    blocks = re.findall(r'```[ \t]*\n(.*?)```', seg, re.S)
    if len(blocks) != 2:
        raise GuardFail('fenced-blocks=%d (expected 2)' % len(blocks))
    new_a = blocks[0].rstrip('\n')
    new_c = blocks[1].rstrip('\n')
    rb = seg[seg.index('**(b)**'):seg.index('**(c)**')]
    mb = re.findall(r'`([^`\n]+)`', rb)
    if len(mb) != 2:
        raise GuardFail('b-backticks=%d (expected 2)' % len(mb))
    rd = seg[seg.index('**(d)**'):]
    md = re.findall(r'"([^"]+)"', rd)
    if len(md) != 4:
        raise GuardFail('d-quotes=%d (expected 4: d-old, d-new, e-old-word, e-new-word)' % len(md))
    if not new_a.startswith('Scope note (corrected at r2):'):
        raise GuardFail('blockA-identity')
    if not new_c.startswith('- Subject of D1 kept as'):
        raise GuardFail('blockC-identity')
    if not (mb[0].startswith('| Dom(S*) tails can fail')
            and mb[0].endswith('| established counterexample |')):
        raise GuardFail('b-old-identity')
    if not (mb[1].startswith('| C(') and 'gk158_math_a' in mb[1] and 'finding 2' in mb[1]):
        raise GuardFail('b-new-identity')
    if md[0] != '(numeric check on full grid)':
        raise GuardFail('d-old-identity')
    if not (md[1].startswith('(full-grid patch by gatekeeper math pass gk158_math_a')
            and 'finding 3' in md[1]):
        raise GuardFail('d-new-identity')
    if md[2] != 'Chart-regular states' or md[3] != 'Chart-Schwartz states':
        raise GuardFail('e-words-identity')
    return dict(new_a=new_a, old_b=mb[0], new_b=mb[1], new_c=new_c,
                old_d=md[0], new_d=md[1])


def ranges(text, X):
    """Locate the four OLD ranges in LF-normalized target text; return dict."""
    for s, nm in ((START_A, 'start-a'), (END_A_MARK, 'end-a'),
                  (START_C, 'start-c'), (END_C_MARK, 'end-c')):
        if text.count(s) != 1:
            raise GuardFail('anchor-not-unique:%s count=%d' % (nm, text.count(s)))
    i, k = text.find(START_A), text.find(END_A_MARK)
    old_a = text[i:k]
    if not old_a.endswith('fact. '):
        raise GuardFail('old-a-end:%r' % old_a[-12:])
    if text[k - 1] != ' ':
        raise GuardFail('old-a-join-space')
    i2, k2 = text.find(START_C), text.find(END_C_MARK)
    old_c = text[i2:k2]
    if not old_c.endswith('stated and kept.\n'):
        raise GuardFail('old-c-end:%r' % old_c[-20:])
    for s, nm in ((old_a, 'old-a'), (X['old_b'], 'old-b'), (old_c, 'old-c'),
                  (X['old_d'], 'old-d')):
        if text.count(s) != 1:
            raise GuardFail('G5 old-count:%s=%d (expected 1)' % (nm, text.count(s)))
    return dict(old_a=old_a, old_c=old_c)


# ---------------------------------------------------------------- guards

def check_apph(apph):
    if sha1(apph) != APPH_SHA or len(apph) != APPH_SIZE:
        raise GuardFail('G4 wrong-appH-pin: sha1=%s size=%d (expected %s / %d)'
                        % (sha1(apph), len(apph), APPH_SHA, APPH_SIZE))
    return apph


def guards_pre(data, apph, X):
    """data: proposal-r1.md bytes from disk. Returns (LF text, ranges dict)."""
    if data.startswith(b'\xef\xbb\xbf'):
        raise GuardFail('G3 BOM present')
    if sha1(data) != Pin.sha1 or len(data) != Pin.size:
        raise GuardFail('G1 wrong-pre-pin: sha1=%s size=%d (expected %s / %d)'
                        % (sha1(data), len(data), Pin.sha1, Pin.size))
    if b'\r' in data:
        raise GuardFail('G2 CR present (pinned record is LF-only; all %d breaks are bare LF)'
                        % data.count(b'\n'))
    check_apph(apph)
    text = data.decode('utf-8').replace('\r\n', NL)
    R = ranges(text, X)
    for s, nm in ((R['old_a'], 'old-a'), (X['old_b'], 'old-b'), (R['old_c'], 'old-c'),
                  (X['old_d'], 'old-d')):
        if text.count(s) != 1:
            raise GuardFail('G5 old-count:%s=%d (expected 1)' % (nm, text.count(s)))
    for s, nm in ((X['new_a'], 'new-a'), (X['new_b'], 'new-b'), (X['new_c'], 'new-c'),
                  (X['new_d'], 'new-d')):
        if text.count(s) != 0:
            raise GuardFail('G6 new-count:%s=%d pre-fix (expected 0)' % (nm, text.count(s)))
    for s, nm in ((X['new_a'], 'new-a'), (X['new_b'], 'new-b'), (X['new_c'], 'new-c'),
                  (X['new_d'], 'new-d')):
        for f in WITHDRAWN:
            if f in s:
                raise GuardFail('G7 forbidden form in authorized replacement %s: %r' % (nm, f))
    return text, R


def apply_fix(text, R, X):
    for s in (R['old_a'], X['old_b'], R['old_c'], X['old_d']):
        if text.count(s) != 1:
            raise GuardFail('apply: old range count != 1')
    new = text.replace(R['old_a'], X['new_a'] + ' ', 1)
    new = new.replace(X['old_b'], X['new_b'], 1)
    new = new.replace(R['old_c'], X['new_c'] + '\n', 1)
    new = new.replace(X['old_d'], X['new_d'], 1)
    return new


def guards_post(old_bytes, old_text, new_bytes):
    if b'\r' in new_bytes:
        raise GuardFail('P3 EOL corruption post-write (CR found; record must stay LF-only)')
    if new_bytes.count(b'\n') == 0:
        raise GuardFail('P3 no LF post-write')
    if new_bytes.startswith(b'\xef\xbb\xbf'):
        raise GuardFail('P3 BOM post-write')
    t = new_bytes.decode('utf-8').replace('\r\n', NL)
    X = extract()
    for s, nm in ((R_global['old_a'], 'old-a'), (X['old_b'], 'old-b'),
                  (R_global['old_c'], 'old-c'), (X['old_d'], 'old-d')):
        if t.count(s) != 0:
            raise GuardFail('P1 old range still present post-write: %s count=%d'
                            % (nm, t.count(s)))
    for s, nm in ((X['new_a'], 'new-a'), (X['new_b'], 'new-b'), (X['new_c'], 'new-c'),
                  (X['new_d'], 'new-d')):
        if t.count(s) != 1:
            raise GuardFail('P2 authorized replacement count != 1 post-write: %s count=%d'
                            % (nm, t.count(s)))
    if new_bytes.count(b'\\') != old_bytes.count(b'\\'):
        raise GuardFail('P5 backslash-survival: total backslash count changed')
    ops = difflib.SequenceMatcher(None, old_text.split(NL), t.split(NL)).get_opcodes()
    nrep = sum(1 for op in ops if op[0] == 'replace')
    if nrep != 4:
        raise GuardFail('P4 delta not exactly four replaces: %d replace blocks' % nrep)
    return nrep


def check_size_post(base_len, new_bytes, expected_len):
    if len(new_bytes) != expected_len:
        raise GuardFail('P6 size post: %d != expected %d' % (len(new_bytes), expected_len))


# ---------------------------------------------------------------- one-shot

def refuse_if_submitted(exists):
    if exists:
        raise GuardFail('submitted-copy-exists: one-shot fixer; refusing to re-apply')


def fixed_bytes():
    X = extract()
    data = open(TARGET, 'rb').read()
    apph = open(APPH, 'rb').read()
    text, R = guards_pre(data, apph, X)
    new = apply_fix(text, R, X)
    global R_global
    R_global = R
    new_bytes = new.encode('utf-8')
    nrep = guards_post(data, text, new_bytes)
    expected = len(data)
    for old_s, new_s in ((R['old_a'], X['new_a'] + ' '), (X['old_b'], X['new_b']),
                         (R['old_c'], X['new_c'] + '\n'), (X['old_d'], X['new_d'])):
        expected += len(new_s.encode('utf-8')) - len(old_s.encode('utf-8'))
    check_size_post(len(data), new_bytes, expected)
    return data, new_bytes, nrep


def main():
    refuse_if_submitted(os.path.exists(SUBMITTED))
    data, new_bytes, nrep = fixed_bytes()
    open(SUBMITTED, 'wb').write(data)
    sub = open(SUBMITTED, 'rb').read()
    if sha1(sub) != PIN_SHA1 or len(sub) != PIN_SIZE or sub != data:
        raise GuardFail('submitted-copy-verify-failed')
    open(TARGET, 'wb').write(new_bytes)
    out = open(TARGET, 'rb').read()
    if out != new_bytes:
        raise GuardFail('write-verify-failed')
    print('superseded copy: proposal-r1-submitted.md sha1 %s size %d (byte-identical)'
          % (sha1(sub), len(sub)))
    print('old proposal-r1.md sha1 %s size %d' % (sha1(data), len(data)))
    print('new proposal-r1.md sha1 %s size %d (net %+d B, %d replace blocks)'
          % (sha1(out), len(out), len(out) - len(data), nrep))
    X = extract()
    print('authorized blocks (LF bytes): new_a %d, new_b %d, new_c %d, new_d %d'
          % (len(X['new_a'].encode('utf-8')), len(X['new_b'].encode('utf-8')),
             len(X['new_c'].encode('utf-8')), len(X['new_d'].encode('utf-8'))))
    print('FIX-RECORD-R2 OK')
    return 0


# ---------------------------------------------------------------- controls

R_global = None


def with_pin(data_bytes, fn, *a):
    saved = (Pin.sha1, Pin.size)
    Pin.sha1, Pin.size = sha1(data_bytes), len(data_bytes)
    try:
        return fn(data_bytes, *a)
    finally:
        Pin.sha1, Pin.size = saved


def selftest():
    global R_global
    fired = 0
    total = 0
    X = extract()
    base = open(TARGET, 'rb').read()
    apph = open(APPH, 'rb').read()
    text, R = guards_pre(base, apph, X)
    R_global = R
    new = apply_fix(text, R, X)
    fixed = new.encode('utf-8')

    def expect_fire(name, fn, want=None):
        nonlocal fired, total
        total += 1
        try:
            fn()
        except GuardFail as e:
            if want and want not in str(e):
                print('CTRL-%s FIRED-WRONG-GUARD: %s (wanted %s)  <-- FINDING' % (name, e, want))
                return
            fired += 1
            print('CTRL-%s FIRED: %s' % (name, e))
        else:
            print('CTRL-%s DID NOT FIRE  <-- DEAD GUARD, FINDING' % name)

    expect_fire('C1-wrong-pre-pin', lambda: guards_pre(base[:-1] + bytes([base[-1] ^ 1]), apph, X), 'G1')

    def c2():
        with_pin(base.replace(b'\n', b'\r\n', 1), guards_pre, apph, X)
    expect_fire('C2-CR-injected', c2, 'G2')

    def c3():
        guards_pre(b'\xef\xbb\xbf' + base, apph, X)
    expect_fire('C3-BOM', c3, 'G3')

    def c4():
        guards_pre(base, apph[:-1] + bytes([apph[-1] ^ 1]), X)
    expect_fire('C4-wrong-appH-pin', c4, 'G4')

    def c5():
        dup = base + (X['old_b'] + '\n').encode('utf-8')
        with_pin(dup, guards_pre, apph, X)
    expect_fire('C5-old-b-twice', c5, 'G5')

    # An already-fixed file cannot re-apply: the start anchor of (a) is gone. This is the
    # genuine double-application refusal; it fires before the G5/G6 branches.
    def c6():
        with_pin(fixed, guards_pre, apph, X)
    expect_fire('C6-already-fixed-anchor-gone', c6, 'anchor-not-unique')

    # G5 old-a / old-c count branches are SUBSUMED: old_a and old_c begin with their start
    # anchors, so count>=2 forces count(START_*)>=2 and ranges() fires anchor-not-unique
    # first. No control is claimed for them (reachability discipline); G5 itself is proven
    # live by C5 (old-b=2). C5 remains the G5 positive control.
    def c7():
        b7 = base + X['new_a'].encode('utf-8') + b'\n'
        with_pin(b7, guards_pre, apph, X)
    expect_fire('C7-new-a-present-pre-fix', c7, 'G6')

    def c8():
        X8 = dict(X)
        X8['new_a'] = X['new_a'] + ' even in sigma'
        guards_pre(base, apph, X8)
    expect_fire('C8-forbidden-in-authorized-block', c8, 'G7')

    def c9():
        b9 = base.replace(b'fact. Verified', b'fact.Verified', 1)
        with_pin(b9, guards_pre, apph, X)
    expect_fire('C9-join-space-lost', c9, 'old-a-end')

    def c10():
        guards_post(base, text, base)
    expect_fire('C10-old-present-post', c10, 'P1')

    def c11():
        guards_post(base, text, fixed.replace(X['new_a'].encode('utf-8'), b'', 1))
    expect_fire('C11-new-missing-post', c11, 'P2')

    def c12():
        guards_post(base, text, fixed.replace(b'\n', b'\r\n', 1))
    expect_fire('C12-stray-CR-post', c12, 'P3')

    def c13():
        guards_post(base, text, fixed.replace(b'\n', b'\r\n'))
    expect_fire('C13-CRLF-converted-post', c13, 'P3')

    def c14():
        guards_post(base, text, fixed.replace(b'\\cite', b'cite', 1))
    expect_fire('C14-backslash-eaten-post', c14, 'P5')

    def c15():
        guards_post(base, text, fixed + b'| stray row | x |\n')
    expect_fire('C15-stray-fifth-change', c15, 'P4')

    def c16():
        check_size_post(len(base), fixed + b'x', len(fixed))
    expect_fire('C16-wrong-size-post', c16, 'P6')

    def c17():
        refuse_if_submitted(True)
    expect_fire('C17-submitted-exists-refusal', c17, 'submitted-copy-exists')

    # clean control: real bytes pass everything and yield the exact expected bytes
    data, new_bytes, nrep = fixed_bytes()
    total += 1
    manual = base
    for old_s, new_s in ((R['old_a'], X['new_a'] + ' '), (X['old_b'], X['new_b']),
                         (R['old_c'], X['new_c'] + '\n'), (X['old_d'], X['new_d'])):
        manual = manual.replace(old_s.encode('utf-8'), new_s.encode('utf-8'), 1)
    assert new_bytes == manual, 'clean-pass byte mismatch'
    assert nrep == 4 and data == base
    fired += 1
    print('CTRL-C18-clean-pass FIRED-as-required (real input passes all guards; '
          'byte delta = exactly the four authorized replacements)')
    print('FIRED=%d/%d' % (fired, total))
    print('FIX-RECORD-R2 CONTROLS ' + ('ALL OK' if fired == total else 'FAILURES PRESENT'))
    sys.exit(0 if fired == total else 1)


if __name__ == '__main__':
    R_global = None
    if '--selftest' in sys.argv:
        selftest()
    else:
        try:
            sys.exit(main())
        except (GuardFail, AssertionError) as e:
            print('ABORT: %s' % e)
            sys.exit(1)
