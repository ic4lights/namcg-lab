"""Third trim pass: record the actual compile-certificate result and the
size-trim helpers, and shorten the Source reading list, keeping the file
under the 25 KB cap.  Anchored; each OLD block must occur exactly once.
No mathematics is touched.
"""
import hashlib
import pathlib
import sys

P = pathlib.Path(__file__).with_name('proposal-r1.md')
raw = P.read_bytes()
text = raw.decode('utf-8')
print('PRE  sha1 %s  %d B' % (hashlib.sha1(raw).hexdigest(), len(raw)))

if text.count('THIS-STRING-DOES-NOT-OCUR-XYZ') != 0:
    print('CTRL ABORT: control anchor unexpectedly present')
    sys.exit(3)

EDITS = [
(
"""   FIRED, `CERT OK`. Result of this round's run: `cert_250_output.txt`.
""",
"""   FIRED, `CERT OK`. This round's run (`cert_250_output.txt`): 591 pages,
   undefined refs and citations 0, multiply defined 0, Overfull total 0 and
   >2.0pt 0, probe 1, `git diff --check` rc=0 with its control FIRED,
   scratch trees removed, `CERT PASS`, exit 0.
"""
),
(
"""### Reproduction pack
""",
"""Size-trim helpers `trim_proposal_250.py` and `trim_proposal_250_b.py`
(anchored, self-guarded) only compressed this file under the 25 KB cap; they
change no mathematics and no payload text.

### Reproduction pack
"""
),
(
"""**Digest + targeted reads**; no full scan (the package changes no definition,
assumption, scope statement or status passage, so the CLAUDE.md rule 3
triggers do not apply). Read in full: `CLAUDE.md`, `verify_250.py`,
`scratch/state-250-intended-edits.py`, the ledger item 249 block, the
frontier chain-5 notes, the scout report (header, N-facts, R10, ranking),
`MILESTONE.md` L6-29. Targeted: ch17 L100-260 and L640-744; appH L5060-5560;
ch08 L150-330; appA L155-178; item 249 `proposal-r2.md` L215-330.
`scratch/digest.md` was not relied on for any anchor; every anchor below was
re-counted in the current tree. No unreadable file.
""",
"""**Digest + targeted reads**; no full scan (the package changes no definition,
assumption, scope statement or status passage, so the CLAUDE.md rule 3
triggers do not apply). Read in full: `CLAUDE.md`, `verify_250.py`,
`scratch/state-250-intended-edits.py`, ledger item 249, the frontier chain-5
notes, the scout report (R10, N-facts, ranking), `MILESTONE.md` L6-29.
Targeted: ch17 L100-260 and L640-744; appH L5060-5560; ch08 L150-330; appA
L155-178; item 249 `proposal-r2.md` L215-330. No anchor was taken from
`scratch/digest.md`; every anchor below was re-counted in the current tree.
No unreadable file.
"""
),
]

for i, (old, new) in enumerate(EDITS, 1):
    n = text.count(old)
    if n != 1:
        print('PATCH ABORT: edit R%d anchor occurs %d times (need 1)' % (i, n))
        sys.exit(2)
    text = text.replace(old, new)
    print('R%d applied: %+d B' % (i, len(new) - len(old)))

out = text.encode('utf-8')
assert out.count(b'\r') == 0, 'CR found: markdown must be LF'
for probe in (b'C_R^L=-C_R^E', b'G_{\\mathrm{eff}}=\\frac{12\\pi',
              b'payload_src_r1.tex', b'Problem~F remains open and PROGRAMME CONDITIONAL.'):
    assert probe in out, 'damaged: %r' % probe
P.write_bytes(out)
print('POST sha1 %s  %d B  (= %.2f KB)  %s' % (
    hashlib.sha1(out).hexdigest(), len(out), len(out) / 1024,
    'UNDER 25 KB' if len(out) < 25600 else 'STILL OVER'))
sys.exit(0 if len(out) < 25600 else 1)