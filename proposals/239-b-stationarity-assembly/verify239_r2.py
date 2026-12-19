r"""verify239_r2.py - item 239 round 2 (certification layer + findings disposition).

Verifies the r2 record layer (no new mathematics; the r1 localisation is accepted
unchanged):
  A  Finding-1 replacement provenance and byte-diff confinement
  B  canonical payload byte pins
  C  Finding 2-3 correction anchors (live source verification)
  D  positive controls (injected-error teeth); each CTRL-* must FIRE

Every check is a check, not a proof; the reasoning is in proposal-r2.md.
Exit code 0 iff every check passes.  Dependencies: none beyond the stdlib.

Usage:  cd proposals/239-b-stationarity-assembly && python verify239_r2.py
"""
import hashlib
import io
import os
import re
import sys
from collections import Counter

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
PASS = []
FAIL = []


def check(name, cond, detail=""):
    if cond:
        PASS.append(name)
        print("PASS  %s  %s" % (name, detail))
    else:
        FAIL.append(name)
        print("FAIL  %s  %s" % (name, detail))


def expect_fire(name, fn):
    """Positive control: fn() must return False (the check must fire)."""
    fired = not fn()
    if fired:
        PASS.append(name)
        print("FIRE  %s  (injected-error control fired as required)" % name)
    else:
        FAIL.append(name)
        print("DEAD  %s  (injected-error control did NOT fire)" % name)


def read_lines(rel):
    raw = io.open(os.path.join(ROOT, rel), 'rb').read().decode('utf-8')
    return raw.replace('\r\n', '\n').replace('\r', '\n').split('\n')


def latex_fence(lines):
    starts = [i for i, ln in enumerate(lines) if ln.strip() == '```latex']
    assert len(starts) == 1, 'expected exactly one ```latex fence, got %d' % len(starts)
    s = starts[0]
    e = next(j for j in range(s + 1, len(lines)) if lines[j].strip() == '```')
    return lines[s + 1:e]


R1 = 'proposals/239-b-stationarity-assembly/proposal-r1.md'
R2 = 'proposals/239-b-stationarity-assembly/proposal-r2.md'
REVIEW = 'proposals/239-b-stationarity-assembly/review-r1.md'
CANON = 'scratch/payload239_r2_canonical.tex'

OLD = (r'The map from \(g^{(0)}\) to the emergent metric is '
       r'Assumption~\ref{ass:emergent-op}, which is assumed and not derived.')

# --------------------------------------------------------------------------
# Section A: Finding-1 replacement provenance and byte-diff confinement
# --------------------------------------------------------------------------
review_text = io.open(os.path.join(ROOT, REVIEW), 'rb').read().decode('utf-8')
i = review_text.find('The relation from')
j = review_text.find('requires that map.', i)
NEW = review_text[i:j + len('requires that map.')]

check('A1  NEW verbatim unique in review-r1.md', review_text.count(NEW) == 1,
      'count=%d' % review_text.count(NEW))

r1_fence = latex_fence(read_lines(R1))
title, r1_body = r1_fence[0], r1_fence[1:]
r1_text = ' '.join(r1_body)
check('A2  OLD unique in r1 fence body', r1_text.count(OLD) == 1,
      'count=%d' % r1_text.count(OLD))

new_text = r1_text.replace(OLD, NEW)
check('A3  reversal identity (diff confined to OLD region)',
      new_text.replace(NEW, OLD) == r1_text and OLD not in new_text
      and new_text.count(NEW) == 1)
check('A4  replacement length arithmetic',
      len(new_text) == len(r1_text) - len(OLD) + len(NEW),
      'delta=%d' % (len(new_text) - len(r1_text)))

# the fence of record in proposal-r2.md reproduces the canonical payload
r2_fence = latex_fence(read_lines(R2))
payload_r2 = ('\n'.join(r2_fence)).replace('\n', '\r\n').encode('utf-8') + b'\r\n\r\n'
canon = open(os.path.join(ROOT, CANON), 'rb').read()
check('A5  proposal-r2.md fence == canonical payload', payload_r2 == canon,
      'fence lines=%d' % len(r2_fence))


def tokenize(text):
    toks, k = [], 0
    while k < len(text):
        if text.startswith('\\(', k):
            m = text.find('\\)', k)
            toks.append(text[k:m + 2])
            k = m + 2
        elif text[k] == ' ':
            k += 1
        else:
            m = k
            while m < len(text) and text[m] != ' ' and not text.startswith('\\(', m):
                m += 1
            toks.append(text[k:m])
            k = m
    return toks


def wrap(toks, width=94):
    out, cur = [], ''
    for t in toks:
        if cur and len(cur) + 1 + len(t) > width:
            out.append(cur)
            cur = t
        else:
            cur = (cur + ' ' + t) if cur else t
    if cur:
        out.append(cur)
    return out


recon = [title] + wrap(tokenize(new_text))
check('A6  independent reconstruction == fence of record', recon == r2_fence,
      'recon lines=%d' % len(recon))

# --------------------------------------------------------------------------
# Section B: canonical payload byte pins
# --------------------------------------------------------------------------
BS = bytes([92])
CRLF = b'\r\n'
LF = b'\n'
CR = b'\r'
CLOSER = b'Problem~B remains open and\r\nPROGRAMME CONDITIONAL.\r\n\r\n'
TOKENS = {b'\\LUV': 1, b'\\Phi': 1, b'\\delta': 3, b'\\langle': 1, b'\\ln': 1,
          b'\\operatorname': 1, b'\\paragraph': 1, b'\\rangle': 1, b'\\ref': 3,
          b'\\rho': 3}

check('B1  byte count', len(canon) == 2450, 'len=%d' % len(canon))
check('B2  backslash count', canon.count(BS) == 34, 'bs=%d' % canon.count(BS))
check('B3  CRLF pairs', canon.count(CRLF) == 29, 'crlf=%d' % canon.count(CRLF))
check('B4  sha1 pin',
      hashlib.sha1(canon).hexdigest() == 'bf6ba5318e0facd2853c209c8368c952bbb4f8b0',
      hashlib.sha1(canon).hexdigest())
check('B5  wrapped closer present', canon.endswith(CLOSER))
check('B6  no bare LF/CR',
      canon.count(LF) - canon.count(CRLF) == 0 and canon.count(CR) - canon.count(CRLF) == 0)
check('B7  no double blank', b'\r\n\r\n\r\n' not in canon)
check('B8  ASCII only', not any(c > 127 for c in canon))
check('B9  no BOM', not canon.startswith(b'\xef\xbb\xbf'))
check('B10 starts with \\paragraph{', canon.startswith(b'\\paragraph{'))
check('B11  inline balance 9/9 overall',
      canon.count(b'\\(') == canon.count(b'\\)') == 9)
check('B12  inline balance per line',
      all(ln.count(b'\\(') == ln.count(b'\\)') for ln in canon.split(CRLF)))
check('B13  no trailing whitespace',
      not any(ln.endswith(b' ') or ln.endswith(b'\t') for ln in canon.split(CRLF)))
check('B14  token multiset equals pinned table',
      Counter(re.findall(rb'\\[A-Za-z]+', canon)) == Counter(TOKENS),
      '%d tokens, %d occurrences' % (len(TOKENS), sum(TOKENS.values())))
check('B15  closer token unique', canon.count(b'Problem~B remains open') == 1)
check('B16  no closure claim',
      not re.search(rb'(?i)Problems?~?\s*[A-Z][0-9A-Za-z-]*\b[^.]{0,40}\b(is|are)\s+(now\s+)?(closed|solved|derived|complete)\b', canon))
check('B17  no process language',
      not re.search(rb'(?i)\b(researcher|gatekeeper|integrator|orchestrator|proposal|as proposed|this package|round)\b', canon))
check('B18  no \\cite (cite_keys=set())', b'\\cite' not in canon)

# --------------------------------------------------------------------------
# Section C: Finding 2-3 correction anchors (live source verification)
# --------------------------------------------------------------------------
frontier = io.open(os.path.join(ROOT, 'reports/graph/frontier.yaml'), 'rb').read().decode('utf-8')
flines = frontier.split('\n')
check('C1  frontier L3362 attributes the record to item-227',
      'item-227 dependency record' in flines[3361],
      'line 3362: %s...' % flines[3361].strip()[:60])
check('C2  frontier L3362 carries the quoted dependency content',
      'would deliver the B area clause' in flines[3361]
      and 'NOT' in flines[3361] and 'DERIVED status for B' in flines[3361])

appH_lines = read_lines('chapters/appH-microscopic-proofs.tex')
check('C3  appH L2445 starts with the independence phrase',
      appH_lines[2444].startswith('independent of the connection and of the endomorphism'),
      'L2445: %s...' % appH_lines[2444][:60])
check('C4  appH L2441-2444 carries the displayed flat-cone term',
      'A_G(\\Sigma)' in appH_lines[2442] and '12' in appH_lines[2442],
      'L2443: %s...' % appH_lines[2442].strip()[:60])

# --------------------------------------------------------------------------
# Section D: positive controls (injected-error teeth)
# --------------------------------------------------------------------------
# D-CTRL: a corrupted replacement string must break the provenance check (A1).
bad_NEW = NEW.replace('coframe', 'cofram')
expect_fire('D-CTRL  corrupted NEW not found in review',
            lambda: review_text.count(bad_NEW) == 1)

# D-CTRL2: a corrupted canonical must break the byte pins (B1/B4).
bad_canon = canon[:-1] + bytes([canon[-1] ^ 0x01])
expect_fire('D-CTRL2  corrupted canonical breaks sha1 pin',
            lambda: hashlib.sha1(bad_canon).hexdigest()
            == 'bf6ba5318e0facd2853c209c8368c952bbb4f8b0')

# D-CTRL3: an OLD sentence absent from a wrong r1 body must break A2.
expect_fire('D-CTRL3  OLD absent from unrelated body',
            lambda: 'unrelated body text'.count(OLD) == 1)

# D-CTRL4: a mis-wrapped fence must break the reconstruction (A6).
miswrapped = [title] + wrap(tokenize(new_text), width=80)
expect_fire('D-CTRL4  wrong wrap width breaks reconstruction',
            lambda: miswrapped == r2_fence)

# D-CTRL5: a corrupted token count must break B14.
bad_tokens = dict(TOKENS)
bad_tokens[b'\\delta'] = 4
expect_fire('D-CTRL5  wrong token pin breaks multiset check',
            lambda: Counter(re.findall(rb'\\[A-Za-z]+', canon)) == Counter(bad_tokens))

print()
print("TOTAL: %d checks, %d failures" % (len(PASS) + len(FAIL), len(FAIL)))
if FAIL:
    print("FAILURES:", FAIL)
    sys.exit(1)
print("ALL CHECKS PASS")
sys.exit(0)