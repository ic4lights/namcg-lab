"""final_check246_r2.py -- item 246 ROUND 2 final reproduction pack.

Independent, read-only re-check of the whole round-2 deliverable. It does NOT
trust any earlier script's output: every pin is recomputed from the bytes on
disk, PRE is re-verified against the live manuscript, POST is re-derived by
plain slicing, the payload block is re-extracted from proposal-r2.md, the five
corrected snippets are re-extracted from review-r1.md and re-matched against
the payload, and verify246.py is re-run as a subprocess.

Run:  cd proposals/246-b-tensor-block-stationarity && python -I -X utf8 final_check246_r2.py
Expected last line: FINAL CHECK OK   (exit 0)
"""
import hashlib
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
LF = b'\n'
CRLF = b'\r\n'

# ---- pins (recomputed; the script fails on any drift) -----------------------
P_R1 = ('proposal-r1.md', '78a2563c4219f83b49570c68fcd144e350394933', 41860)
P_RV = ('review-r1.md', '397b30128e92f9623d9e6db4efe99bb8189147d5', 35344)
P_PAY = ('payload_r2.tex', '17840ee15869c2f9f2175209431e4f0ac3112f08', 4813)
P_VER = ('verify246.py', '745dde00e08beec0eaddb12b74a7327553d7ecb4', 18488)
P_OUT = ('verify246_output_r2.txt', 'c599971ab29dca1d357083c15fd6e387537822bd', 5068)
P_PRE = ('chapters/appH-microscopic-proofs.tex',
         '160d9fbb9f18f592a39de3f4d9dd7f572bae869e', 1391233)
PAY_CRLF_SHA = '399f85cad1eaccd6a487fa9a4499e18a9f9e28df'
PAY_CRLF_LEN = 4891
POST_SHA = 'df10164ac15ceef5e7312fb83f1a888a0dc78a45'
POST_LEN = 1396124
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'

fails = []
checks = [0]


def ck(cond, msg):
    checks[0] += 1
    if not cond:
        fails.append(msg)
        print('  FAIL:', msg)
    return cond


def rd(name, sha, length, root=HERE):
    path = os.path.join(root, name) if root is HERE else os.path.join(REPO, name)
    d = open(path, 'rb').read()
    ck(hashlib.sha1(d).hexdigest() == sha, '%s sha1 drift' % name)
    ck(len(d) == length, '%s length drift' % name)
    return d


def shas(b):
    return hashlib.sha1(b).hexdigest()


print('=== (1) input pins ===')
r1 = rd(*P_R1)
rv = rd(*P_RV)
pay = rd(*P_PAY)
ver = rd(*P_VER)
out = rd(*P_OUT)
pre = rd(*P_PRE, root=REPO)
doc = open(os.path.join(HERE, 'proposal-r2.md'), 'rb').read()
print('  proposal-r2.md  sha1 %s  %d B  %d lines' % (shas(doc), len(doc), doc.count(LF) + 1))
ck(not doc.startswith(b'\xef\xbb\xbf'), 'proposal-r2.md has a BOM')
ck(doc.count(b'\r') == 0, 'proposal-r2.md contains CR (markdown record must be LF)')
doc.decode('utf-8')

print('=== (2) PRE re-verified live, anchor unique, blank line before ===')
ck(pre.count(LF) > 0 and b'\n' not in pre.replace(CRLF, b''), 'PRE has bare LF')
idxs = [m.start() for m in re.finditer(re.escape(ANCHOR), pre)]
ck(len(idxs) == 1, 'anchor occurs %d times in live PRE' % len(idxs))
i = idxs[0]
ck(pre[i - 2:i] == CRLF, 'anchor not preceded by a blank line')
pre_line = pre[:i].count(CRLF) + 1
print('  anchor at PRE line %d (byte %d)' % (pre_line, i))
ck(pre_line == 2236, 'anchor moved off appH L2236 (now %d)' % pre_line)

print('=== (3) POST re-derived by independent slicing ===')
sys.path.insert(0, os.path.join(REPO, 'scripts'))
import payload_kit as pk  # noqa: E402

pay_crlf = pk.to_crlf_payload(pay)
ck(shas(pay_crlf) == PAY_CRLF_SHA, 'kit-normalised payload sha1 drift')
ck(len(pay_crlf) == PAY_CRLF_LEN, 'kit-normalised payload length drift')
post = pre[:i] + pay_crlf + pre[i:]
ck(shas(post) == POST_SHA, 'independent-slicing POST sha1 drift')
ck(len(post) == POST_LEN, 'independent-slicing POST length drift')
ck(len(post) == len(pre) + len(pay_crlf), 'POST != PRE + payload')
kit_post = pk.splice_before(pre, ANCHOR, pay_crlf)
ck(kit_post == post, 'kit splice != independent slicing')
# the payload occupies the 76 CRLF lines ending just before the anchor
ck(post.count(b'Stationarity of the tensor block') >= 1, 'payload heading missing from POST')
# pay_crlf ends with a CRLF, so it holds exactly count(CRLF) complete lines
n_pl = pay_crlf.count(CRLF)
ck(n_pl == 76, 'kit payload is %d lines, expected 76 (75 content + 1 blank)' % n_pl)
anchor_post_line = post[:i + len(pay_crlf)].count(CRLF) + 1
ck(anchor_post_line == pre_line + n_pl,
   'anchor POST line %d != PRE line + payload lines %d' % (anchor_post_line, pre_line + n_pl))
print('  payload occupies POST lines %d-%d; anchor moves to POST line %d'
      % (pre_line, pre_line + n_pl - 1, anchor_post_line))
rec = doc[doc.index(b'## Round-2 record'):]
ck(('POST lines %d-%d' % (pre_line, pre_line + n_pl - 1)).encode() in rec,
   'the record states a different POST line range than the live computation')
ck(('POST line %d' % anchor_post_line).encode() in rec,
   'the record states a different POST anchor line than the live computation')

print('=== (4) payload block inside proposal-r2.md is byte-identical ===')
lines = doc.split(LF)
lead = [k for k, l in enumerate(lines) if l.startswith(b'**Payload** (CRLF;')]
ck(len(lead) == 1, 'exactly one payload lead line expected, got %d' % len(lead))
a = lead[0] + 2
ck(lines[a] == b'```latex', 'payload opening fence not at lead+2')
b = a + 1
while lines[b] != b'```':
    b += 1
block = LF.join(lines[a + 1:b])
ck(block == pay, 'payload block in proposal-r2.md != payload_r2.tex bytes')
ck(doc.count(pay) == 1, 'payload_r2.tex bytes appear %d times in the document' % doc.count(pay))
print('  payload block: lines %d-%d, %d lines, sha1 %s'
      % (a + 2, b, block.count(LF) + 1, shas(block)))

print('=== (5) the five corrected snippets, re-extracted from review-r1.md ===')
rv_lines = rv.split(LF)


def fences(ls):
    """(header_line_index, [content lines]) for every ``` fenced block."""
    res = []
    k = 0
    while k < len(ls):
        if ls[k].startswith(b'```'):
            j = k + 1
            body = []
            while j < len(ls) and not ls[j].startswith(b'```'):
                body.append(ls[j])
                j += 1
            res.append((k, body))
            k = j + 1
        else:
            k += 1
    return res


snips = {}
for k, body in fences(rv_lines):
    head = rv_lines[k - 1] if k >= 1 else b''
    m = re.search(rb'\*\*(\d) \((F-[A-H])\)', head)
    if m:
        snips[m.group(2).decode()] = (m.group(1).decode(), body)
ck(sorted(snips) == ['F-A', 'F-B', 'F-G'], 'fenced snippets found: %s' % sorted(snips))

pay_norm = pay.replace(LF, b' ')
rv_norm = rv.replace(LF, b' ')
for fid, (num, body) in sorted(snips.items()):
    txt = LF.join(body).replace(LF, b' ')
    ck(len(txt.strip()) > 40, 'snippet %s empty' % fid)
    ck(txt in pay_norm, 'snippet %s (F-%s) not present verbatim in the payload' % (num, fid))
    print('  snippet %s (%s): %d B matched verbatim in the payload' % (num, fid, len(txt.strip())))


def inline_pair(marker):
    """The two backticked tokens of the review's inline corrected-snippet line."""
    hits = [l for l in rv_lines if l.startswith(marker)]
    ck(len(hits) == 1, 'inline snippet marker %r found %d times' % (marker, len(hits)))
    if len(hits) != 1:
        return None, None
    toks = re.findall(rb'`([^`]*)`', hits[0])
    ck(len(toks) == 2, 'inline snippet %r has %d backticked tokens' % (marker, len(toks)))
    if len(toks) == 2:
        return toks[0], toks[1]
    return None, None


s3o, s3n = inline_pair(b'**3 (F-D)')
s4o, s4n = inline_pair(b'**4 (F-F)')
if s3o is not None:
    ck(s3o not in pay, 'F-D old text %r still in the payload' % s3o)
    ck(s3n.replace(b' ', b'') in pay_norm.replace(b' ', b'') or s3n in pay_norm,
       'F-D corrected text %r not in the payload' % s3n)
    print('  snippet 3 (F-D): %r -> %r applied' % (s3o.decode(), s3n.decode()))
if s4o is not None:
    ck(s4o not in pay, 'F-F old text %r still in the payload' % s4o)
    ck(s4n in pay_norm, 'F-F corrected text %r not in the payload' % s4n)
    print('  snippet 4 (F-F): %r -> %r applied' % (s4o.decode(), s4n.decode()))

print('=== (6) F-A: the constant mode is in the payload and the record ===')
ck(b'+C' in pay, 'F-A "+C" missing from the payload')
ck(b'a=C' in pay and b'c=-C' in pay, 'F-A constant-mode statement missing from the payload')
ck(pay.count(b'constant relative rescaling') >= 1, 'F-A descriptor missing from the payload')
ck(doc.count(b'constant relative rescaling') >= 3,
   'F-A record copies not aligned (Result item 3 / claim 7 / research)')

print('=== (7) F-B: the localization consequence is conditional ===')
ck(b'not derived here' in pay, 'F-B "not derived here" missing from the payload')
ck(pay_norm.count(b'if and only if') >= 2,
   'F-B biconditional wording missing from the payload')
lf = b'\\delta\\rho\\mapsto\\operatorname{Tr}(\\delta\\rho\\,H_D^{(0)})'
ck(lf in pay_norm, 'F-B linear-functional replacement missing from the payload')
ck(b'dual' not in pay_norm, 'F-B "dual" wording survived in the payload')

print('=== (8) F-C: the anchor field names the unique paragraph line ===')
body_part = doc[:doc.index(b'## Round-2 record')]
ck(ANCHOR in body_part, 'F-C: the corrected anchor line is not in the record body')
ck(b'appH L2236' in body_part, 'F-C: appH L2236 not cited')
frag = b'open, although the fixed-algebra first-law identity is'
ai = body_part.index(b'**Anchor')
ck(ANCHOR in body_part[ai:ai + 400], 'F-C: the Anchor field does not name the paragraph line')
ck(body_part.count(frag) == 1,
   'F-C: the round-1 fragment occurs %d times (expected 1, the correction-note quotation)'
   % body_part.count(frag))
ck(frag in body_part[body_part.index(b'Round-2 correction (finding F-C)'):],
   'F-C: the correction note does not record the replaced fragment')
ck(shas(pre) == P_PRE[1] and len(pre) == P_PRE[2], 'F-C: PRE pin not the live one')

print('=== (9) F-E: the five record pointers ===')
for stale in (b'appH L2672--2679', b'appH L3094', b'ch06 L285--287', b'appH L2968',
              b'L3094 collapse', b'checks run: 50', b'round K=1'):
    n = body_part.count(stale)
    lim = 1 if stale == b'appH L2672--2679' else 0
    ck(n == lim, 'stale pointer %r occurs %d times in the body (limit %d)' % (stale, n, lim))
for good in (b'appH L2668-2673', b'appH L2677-2681', b'appH L3090', b'ch06 L280-283',
             b'appH L2958/L2966', b'appH L2958, L2966'):
    ck(good in body_part, 'corrected pointer %r missing from the body' % good)

print('=== (10) F-F / F-G / F-H ===')
ck(b'a parallel collapse' in pay_norm, 'F-F corrected phrase missing from the payload')
ck(b'the same collapse' not in pay_norm, 'F-F old phrase survived')
ck(b'fixed' in pay_norm and b'volume density' in pay_norm,
   'F-G fixed-volume-directions wording missing from the payload')
fh_new = b'block class with rotation-invariant profiles'
ck(fh_new in doc, 'F-H corrected descriptor missing')
ck(b'rotation-invariant, P-even, block class' not in doc, 'F-H old descriptor survived')

print('=== (11) no new labels, refs unchanged, status untouched ===')
refs = sorted(set(re.findall(rb'\\(?:ref|eqref)\{([^}]*)\}', doc)))
ck(refs == [b'ass:EE', b'def:allowed', b'eq:Smatrix', b'lem:arbitrary'],
   'ref set changed: %s' % refs)
ck(not re.search(rb'\\label\{', doc), 'a \\label appears in the proposal (payload defines none)')
for lab in (b'ass:EE', b'def:allowed', b'lem:arbitrary', b'eq:Smatrix'):
    hits = subprocess.run([sys.executable, '-I', os.path.join(REPO, 'scripts', 'label_index.py'),
                           lab.decode()], capture_output=True, cwd=REPO)
    ck(hits.returncode == 0, 'label_index.py failed for %s' % lab.decode())
closer = b'Problem~B remains open' + CRLF + b'and PROGRAMME CONDITIONAL.'
ck(closer in pay_crlf, 'the payload closing status sentence was removed')
ck(b'OPEN' in doc and b'CRITICAL PATH' in doc and b'PROGRAMME CONDITIONAL' in doc,
   'status statement missing from the record')
ck(b'No status, priority or completion-classification label was touched' in doc,
   'the explicit no-label-change statement is missing')
ck(b'void' in doc, 'the void-round-1-certificate statement is missing')

print('=== (12) verify246.py re-run ===')
proc = subprocess.run([sys.executable, '-I', os.path.join(HERE, 'verify246.py')],
                      capture_output=True, cwd=HERE)
tail = proc.stdout.decode('utf-8', 'replace').strip().splitlines()[-1]
ck(proc.returncode == 0, 'verify246.py exit %d' % proc.returncode)
ck('checks run: 61 ; failures: 0 []' in tail, 'verify246.py invariant line: %r' % tail)
saved = out.decode('utf-8', 'replace').strip().splitlines()[-1]
ck(saved == tail, 'saved round-2 output differs from a fresh run: %r vs %r' % (saved, tail))
print('  fresh run: %r (exit %d)' % (tail, proc.returncode))

print('=== (13) nothing outside the proposal folder was changed ===')
st = subprocess.run(['git', 'status', '--porcelain'], capture_output=True, cwd=REPO)
ck(st.returncode == 0, 'git status failed')
entries = [l for l in st.stdout.decode('utf-8', 'replace').splitlines() if l.strip()]
mine = [l for l in entries if 'proposals/246-b-tensor-block-stationarity' in l]
other = [l for l in entries if l not in mine]
for l in other:
    print('  (working tree, not touched by me this round):', l)
# this round wrote only inside the proposal folder: appH is still at the live PRE
# pin (step 2), and no untracked path outside proposals/246-.../ was created
modified = [l.split()[1] for l in other if not l.startswith('??')]
ck(sorted(modified) == sorted(['chapters/appH-microscopic-proofs.tex',
                               'reports/graph/frontier.yaml',
                               'reports/ledger.md']),
   'tracked files modified beyond the three pre-existing ones: %s' % modified)
# appH is still at the live PRE pin checked in step (2): this round wrote no
# manuscript byte. The untracked folders above belong to other chains and to
# the advisory scout; this round created nothing outside proposals/246-.../.

print('')
print('checks run: %d ; failures: %d %s' % (checks[0], len(fails), fails))
if fails:
    print('FINAL CHECK FAIL')
    sys.exit(1)
print('FINAL CHECK OK')