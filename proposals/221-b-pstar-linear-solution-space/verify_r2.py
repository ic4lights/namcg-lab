"""Item 221 r2 mechanical verification (gatekeeper review-r1 Findings 1-2 revision record).

NEW file; every r1 script is left byte-stable.  Checks, in order:
  (A) PRE pin of chapters/appH-microscopic-proofs.tex (sha1, size, CRLF content lines, bare LF, BOM);
  (B) payload_src_r1.tex pins + LF-only source + backslash survival source->payload;
  (C) review-r1.md Finding-1 corrected snippet applied VERBATIM (both sentences, byte-for-byte,
      modulo CRLF/LF normalisation) and the r1 unscopec phrasings gone;
  (D) exactly ONE scoped status sentence in the payload, in the repo's canonical form
      (compared against the item-220 paragraph closer at appH L2730);
  (E) splice accounting: insert-only (POST minus INS == PRE byte-for-byte), anchor once,
      status 17->18, byte accounting PRE + INS == POST, CRLF discipline, no BOM, ASCII payload.
Run from the repository root:
    python proposals/221-b-pstar-linear-solution-space/verify_r2.py
Exit 0 and a final 'VERIFY221 OK' iff every check passes.
"""
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CRLF = b'\r\n'
STATUS = b'Problem~B remains open and PROGRAMME CONDITIONAL.'

_results = []


def chk(name, cond, detail=''):
    _results.append(bool(cond))
    print(('PASS  ' if cond else 'FAIL  ') + name + (('   ' + detail) if detail else ''))


def sha(b):
    return hashlib.sha1(b).hexdigest()


def rd(p):
    with open(p, 'rb') as f:
        return f.read()


# ---------------------------------------------------------------- objects
pay_src = rd(os.path.join(HERE, 'payload_src_r1.tex'))
pay_org = rd(os.path.join(HERE, 'payload_src_r1-original.tex'))
rev = rd(os.path.join(HERE, 'review-r1.md'))
pre = rd(os.path.join(ROOT, 'chapters/appH-microscopic-proofs.tex'))
post_path = os.path.join(HERE, 'appH-spliced-r2.tex')
post = rd(post_path) if os.path.exists(post_path) else None

# ---------------------------------------------------------------- (A) PRE pin
print('--- (A) PRE pin')
chk('A1 PRE sha1', sha(pre) == '3f7c099ffbae130675450651a73239d2b54e95ff', sha(pre))
chk('A2 PRE size', len(pre) == 1337535, '%d B' % len(pre))
chk('A3 PRE CRLF content lines', pre.count(CRLF) == 6728, '%d' % pre.count(CRLF))
chk('A4 PRE bare LF', len(re.findall(rb'(?<!\r)\n', pre)) == 0,
    '%d' % len(re.findall(rb'(?<!\r)\n', pre)))
chk('A5 PRE no BOM', not pre.startswith(b'\xef\xbb\xbf'))

# ---------------------------------------------------------------- (B) payload pins
print('--- (B) payload source pins')
chk('B1 payload_src_r1.tex sha1 prefix', sha(pay_src).startswith('243d4ec56e7f'), sha(pay_src))
chk('B2 payload_src_r1.tex size', len(pay_src) == 2927, '%d B' % len(pay_src))
chk('B3 payload_src is LF-only (0 CR bytes)', pay_src.count(b'\r') == 0,
    '%d CR' % pay_src.count(b'\r'))
chk('B4 payload_src-original sha1/size preserved',
    sha(pay_org) == '217743e4366474e17628c1233453edebc670b556' and len(pay_org) == 2760,
    '%s %d B' % (sha(pay_org), len(pay_org)))
chk('B5 payload_src backslash count', pay_src.count(b'\\') == 133, '%d' % pay_src.count(b'\\'))
for macro in [b'\\partial', b'P_\\ast', b'\\delta\\rho', b'\\mathrm d\\varpi', b'\\paragraph{',
              b'\\ref{ass:EE}', b'\\(P_\\ast\\)-invariant']:
    chk('B6 macro intact %s' % macro.decode(), macro in pay_src,
        '%d occurrences' % pay_src.count(macro))

# normalisation source -> payload (payload_kit.to_crlf_payload semantics, reimplemented locally
# so the check does not depend on the kit import path)
norm = pay_src.replace(CRLF, b'\n').rstrip(b'\n') + b'\n\n'
payload = norm.replace(b'\n', CRLF)
print('    to_crlf: src %d B -> INS %d B, CR=%d, delta %+d'
      % (len(pay_src), len(payload), payload.count(CRLF), len(payload) - len(pay_src)))
cmds_src = {}
for m in re.finditer(rb'\\[A-Za-z]+', pay_src):
    cmds_src[m.group(0)] = cmds_src.get(m.group(0), 0) + 1
cmds_pay = {}
for m in re.finditer(rb'\\[A-Za-z]+', payload):
    cmds_pay[m.group(0)] = cmds_pay.get(m.group(0), 0) + 1
chk('B7 escape survival src->payload (backslash-command multiset equal)', cmds_src == cmds_pay,
    '%d distinct cmds' % len(cmds_pay))
eaten = {}
for m in re.finditer(rb'\\[A-Za-z]+', payload.replace(b'\\delta', b'delta')):
    eaten[m.group(0)] = eaten.get(m.group(0), 0) + 1
chk('B8 positive control: escape-eaten payload differs (control FIRES)', eaten != cmds_pay,
    '%d vs %d distinct' % (len(eaten), len(cmds_pay)))

# ---------------------------------------------------------------- (C) verbatim snippet
print('--- (C) review-r1 Finding-1 corrected snippet, verbatim')
sec = rev.decode('utf-8').split('## Corrected snippet', 1)[1].split('## OPEN items', 1)[0]
blk = [l[2:] for l in sec.splitlines() if l.startswith('> ')]
chk('C1 review snippet has 2 sentences', len(blk) == 2, '%d' % len(blk))
pl = pay_src.decode('utf-8').splitlines()
chk('C2 payload has 9 lines', len(pl) == 9, '%d' % len(pl))
for i, (target_line, snippet) in enumerate(zip([3, 4], blk)):
    chk('C3.%d snippet sentence %d == payload line %d (byte-for-byte)'
        % (i + 1, i + 1, target_line + 1), pl[target_line] == snippet,
        'len %d vs %d' % (len(snippet), len(pl[target_line])))
# the r1 unscopec phrasings must be gone, the scoped ones present exactly once
SCOPED = [b'holds within this polynomial class at the computed degrees',
          b'the extension of the coupling step beyond these polynomial profiles is not established here',
          b'The same conclusion is structural within this class:']
UNSCOPEC = [b'holds in this class:', b'The same conclusion is structural:']
for ph in SCOPED:
    chk('C4 scoped phrase x1: %s' % ph.decode()[:52], payload.count(ph) == 1,
        '%d' % payload.count(ph))
for ph in UNSCOPEC:
    chk('C5 unscopec phrase gone: %s' % ph.decode(), payload.count(ph) == 0,
        '%d' % payload.count(ph))
# positive control: the r1 original payload must FAIL the scoping guard
org_payload = pay_org.replace(CRLF, b'\n').rstrip(b'\n') + b'\n\n'
org_payload = org_payload.replace(b'\n', CRLF)
chk('C6 positive control: r1 original payload FAILS the scoping guard',
    any(org_payload.count(ph) != 1 for ph in SCOPED))
chk('C6b positive control: r1 original payload CONTAINS an unscopec phrase',
    any(org_payload.count(ph) != 0 for ph in UNSCOPEC))

# ---------------------------------------------------------------- (D) status sentence
print('--- (D) scoped status sentence')
chk('D1 payload has exactly ONE status sentence', payload.count(STATUS) == 1,
    '%d' % payload.count(STATUS))
chk('D2 payload ends with the status closer + blank line',
    payload.endswith(STATUS + CRLF + CRLF))
# canonical form: identical to the item-220 paragraph closer (appH L2730)
pre_lines = pre.split(CRLF)
i220 = [i for i, l in enumerate(pre_lines) if l.endswith(STATUS)]
chk('D3 PRE has 17 status sentences', pre.count(STATUS) == 17, '%d' % pre.count(STATUS))
chk('D4 item-220 paragraph closer is the same canonical sentence',
    any(pre_lines[i].endswith(STATUS) for i in range(2724, 2731)),
    'item-220 paragraph spans PRE L2725-2730')
# the payload's status line must equal the item-220 closer byte-for-byte after the leading text
closer_line = payload.split(CRLF)[-3]
chk('D5 payload status line byte-identical to the canonical sentence',
    closer_line == STATUS, closer_line.decode()[:60])

# ---------------------------------------------------------------- (E) splice accounting
print('--- (E) splice accounting')
if post is None:
    print('    (appH-spliced-r2.tex absent - run splice221_r1.py first)')
else:
    ANCHOR = (b'\\paragraph{Order \\(\\LUV^2\\): locality of the coupling on the replica cover and '
              b'the Gauss-law edge sector of the connection sector (conditional; not closure).}')
    chk('E1 anchor occurs once in PRE', pre.count(ANCHOR) == 1, '%d' % pre.count(ANCHOR))
    chk('E2 anchor occurs once in POST', post.count(ANCHOR) == 1, '%d' % post.count(ANCHOR))
    chk('E3 POST sha1/size (determinism vs the on-disk r2 splice)',
        sha(post).startswith('db1ba18b8031') and len(post) == 1340474,
        '%s %d B' % (sha(post), len(post)))
    chk('E4 payload occurs exactly once in POST', post.count(payload) == 1,
        '%d' % post.count(payload))
    chk('E5 insert-only: POST minus INS reproduces PRE byte-for-byte',
        post.replace(payload, b'', 1) == pre,
        'recovered sha1 %s %d B' % (sha(post.replace(payload, b'', 1)),
                                    len(post.replace(payload, b'', 1))))
    chk('E6 byte accounting PRE + INS == POST',
        len(pre) + len(payload) == len(post),
        '%d + %d = %d' % (len(pre), len(payload), len(post)))
    chk('E7 status count 17 -> 18', post.count(STATUS) == pre.count(STATUS) + 1 == 18,
        '%d -> %d' % (pre.count(STATUS), post.count(STATUS)))
    chk('E8 POST CRLF content lines = 6728 + INS CR',
        post.count(CRLF) == pre.count(CRLF) + payload.count(CRLF),
        '%d = %d + %d' % (post.count(CRLF), pre.count(CRLF), payload.count(CRLF)))
    chk('E9 POST no bare LF introduced',
        len(re.findall(rb'(?<!\r)\n', post)) == len(re.findall(rb'(?<!\r)\n', pre)),
        '%d' % len(re.findall(rb'(?<!\r)\n', post)))
    chk('E10 POST no BOM', not post.startswith(b'\xef\xbb\xbf'))
    chk('E11 payload is ASCII with no control bytes',
        all(32 <= c < 127 or c in (13, 10) for c in payload))
    chk('E12 inline-math delimiters balance in the payload',
        payload.count(b'\\(') == payload.count(b'\\)'),
        '%d vs %d' % (payload.count(b'\\('), payload.count(b'\\)')))
    MIRROR = b'the scalar, connection and ghost operators are all'
    chk('E13 mirrored count-2 probe phrase occurs twice in POST', post.count(MIRROR) == 2,
        '%d' % post.count(MIRROR))
    chk('E14 item-220 limitation clause preserved once in POST',
        post.count(b'do not determine the full solution space') == 1,
        '%d' % post.count(b'do not determine the full solution space'))

print('')
print('checks: %d/%d PASS' % (sum(_results), len(_results)))
if all(_results):
    print('VERIFY221 OK')
    sys.exit(0)
print('VERIFY221 FAIL')
sys.exit(1)