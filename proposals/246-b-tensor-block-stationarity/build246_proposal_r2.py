"""Assemble proposal-r2.md from the pinned proposal-r1.md bytes.

Every record correction is an exactly-once byte replacement whose `old` side is
asserted to occur once in the round-1 document; the payload block is swapped by
line range with the bytes of the standalone payload_r2.tex (never retyped).
A positive control proves the matcher rejects a doubled haystack and an absent
needle.  Nothing in round 1 is silently rewritten: the script prints the byte
delta of every edit.
"""
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk  # noqa: E402

R1 = os.path.join(HERE, 'proposal-r1.md')
R1_SHA = '78a2563c4219f83b49570c68fcd144e350394933'
R1_LEN = 41860
RV = os.path.join(HERE, 'review-r1.md')
RV_SHA = '397b30128e92f9623d9e6db4efe99bb8189147d5'
RV_LEN = 35344
PAY = os.path.join(HERE, 'payload_r2.tex')
PAY_SHA = '17840ee15869c2f9f2175209431e4f0ac3112f08'
PAY_LEN = 4813
PAY_CRLF_SHA = '399f85cad1eaccd6a487fa9a4499e18a9f9e28df'
PAY_CRLF_LEN = 4891
POST_SHA = 'df10164ac15ceef5e7312fb83f1a888a0dc78a45'
POST_LEN = 1396124
PRE_SHA = '160d9fbb9f18f592a39de3f4d9dd7f572bae869e'
PRE_LEN = 1391233
OUT = os.path.join(HERE, 'proposal-r2.md')
LF = b'\n'

log = []


def p(s=''):
    log.append(s)
    print(s)


def rd(path, sha=None, length=None):
    d = open(path, 'rb').read()
    if sha is not None:
        assert hashlib.sha1(d).hexdigest() == sha, (path, hashlib.sha1(d).hexdigest())
    if length is not None:
        assert len(d) == length, (path, len(d))
    return d


def replace_once_checked(hay, old, new, tag):
    n = hay.count(old)
    assert n == 1, ('edit %s: old occurs %d times' % (tag, n))
    return hay.replace(old, new, 1)


def control_replace_once():
    """Injected positive control: the exactly-once matcher must refuse both controls."""
    hay = b'AAA\nBBB\n'
    assert hay.count(b'AAA\n') == 1
    doubled = hay + b'AAA\n'
    assert doubled.count(b'AAA\n') != 1, 'control: doubled haystack accepted'
    assert hay.count(b'ZZZ\n') != 1, 'control: absent needle accepted'
    p('CTRL exactly-once matcher FIRED on both controls (doubled haystack, absent needle)')


# ------------------------------------------------------------------ edits
def edits():
    """(tag, old, new) record corrections, in document order."""
    E = []

    # F-C / title and round-2 pointer -------------------------------------
    E.append(('title', b'# Proposal 246-b-tensor-block-stationarity, round K=1\n',
              b'# Proposal 246-b-tensor-block-stationarity, round K=2\n'))

    E.append(('result-pointer',
              b'to make stationarity hold would be a fit.\n\n## Target and status\n',
              b'to make stationarity hold would be a fit.\n'
              b'\n'
              b'**Round 2** applies the eight required corrections of `review-r1.md`\n'
              b'(verdict: ACCEPT WITH REQUIRED REVISIONS) to the payload and to the\n'
              b'record locations that review names. The finding-by-finding record, the\n'
              b'round-2 pins and the recomputed POST pin are in "Round-2 record" at the\n'
              b'end of this file. No claim\'s classification is changed beyond what the\n'
              b'review specifies; no status, priority or completion label is touched.\n'
              b'\n## Target and status\n'))

    # F-A record copy: Result item 3 (and the F-E pointer inside it) --------
    E.append(('result-item3',
              b'   the family to the single ODE \\(2(a+tb)\'+b=0\\), whose general solution is\n'
              b'   \\(a=-tB(t)-\\int^t\\tfrac12 B\\) for arbitrary \\(B\\): **one free function**. This\n'
              b'   is a partial specification of the datum named at appH L2672--2679 ("a\n',
              b'   the family to the single ODE \\(2(a+tb)\'+b=0\\), whose general solution is\n'
              b'   \\(a=-tB(t)-\\int^t\\tfrac12 B+C\\) for arbitrary \\(B\\) and constant \\(C\\):\n'
              b'   **one free function together with the one-parameter constant mode**\n'
              b'   \\(a=C,\\ b=0\\) \\((c=-C)\\), the constant relative rescaling of the two\n'
              b'   blocks. This is a partial specification of the datum named at\n'
              b'   appH L2677-2681 ("a\n'))

    # Source reading: round-2 note -----------------------------------------
    E.append(('source-reading-r2',
              b'evidence of freshness; I re-pinned every anchor against the live tree instead.\n'
              b'\n**Re-pin record',
              b'evidence of freshness; I re-pinned every anchor against the live tree instead.\n'
              b'\n'
              b'**Round 2.** `review-r1.md` (sha1\n'
              b'`397b30128e92f9623d9e6db4efe99bb8189147d5` / 35,344 B) was read in full.\n'
              b'PRE was re-verified live and is unchanged:\n'
              b'`chapters/appH-microscopic-proofs.tex` `%s` / 1,391,233 B / 7,162 CRLF /\n'
              b'0 bare LF. The round-2 anchor occurs exactly once at appH L2236 and is\n'
              b'preceded by the blank line at L2235. All five F-E line-number corrections\n'
              b'were re-checked against the live tree before being applied. No full scan:\n'
              b'no trigger applies, because round 2 changes no definition, assumption,\n'
              b'scope statement or status passage.\n'
              b'\n**Re-pin record' % PRE_SHA.encode()))

    # F-E (1): L138 third form --------------------------------------------
    E.append(('fe1',
              b'*not* new: appH L2968 states the third form explicitly.\n',
              b'*not* new: appH L2668-2673 states the third form explicitly (the\n'
              b'measure-Jacobians paragraph states the second form, appH L2958, L2966).\n'))

    # F-B record copy: research (c) ----------------------------------------
    E.append(('research-c',
              b'**Consequence (established):** \\(\\delta S_D=0\\) cannot hold on the whole space\n'
              b'of state variations. The missing step is therefore exactly the identification\n'
              b'of a proper constrained subspace on which the dual of \\(H_D^{(0)}\\) vanishes,\n'
              b'together with the vanishing itself. This sharpens, but does not restate,\n',
              b'**Consequence (conditional; the rigidity is an iff):** \\(\\delta S_D=0\\) cannot\n'
              b'hold on all traceless symmetric variations unless \\(H_D^{(0)}\\) is a multiple\n'
              b'of the identity, since \\(\\operatorname{Tr}(\\delta\\rho\\,H_D^{(0)})=0\\) for every\n'
              b'traceless symmetric \\(\\delta\\rho\\) **iff** \\(H_D^{(0)}\\) is a multiple of the\n'
              b'identity. The missing step is therefore exactly the identification of a\n'
              b'proper constrained subspace on which the linear functional\n'
              b'\\(\\delta\\rho\\mapsto\\operatorname{Tr}(\\delta\\rho\\,H_D^{(0)})\\) vanishes, together with\n'
              b'the vanishing itself. Two premises are load-bearing and are recorded as\n'
              b'such: the `ass:EE` allowed class lies in the traceless-symmetric sector,\n'
              b'and \\(H_D^{(0)}\\) is **not** a scalar. The second is **not derived here**.\n'
              b'This sharpens, but does not restate,\n'))

    # F-E (2): ch06 L285--287 -> L280-283 ----------------------------------
    E.append(('fe2',
              b'ch06 L285--287 ("If a variation supported only on \\(T_{\\mu\\nu}\\) violates\n',
              b'ch06 L280-283 ("If a variation supported only on \\(T_{\\mu\\nu}\\) violates\n'))

    # F-E (4), first further occurrence: research (f) opening --------------
    E.append(('fe4a',
              b'appH L2672--2679 names the missing datum for the replica route: "Applying the\n',
              b'appH L2677-2681 names the missing datum for the replica route: "Applying the\n'))

    # F-E (3): collapse record L3094 -> L3090 ------------------------------
    E.append(('fe3a',
              b'class of appH L3074--3094, which collapses at L3094 to "the constant relative\n',
              b'class of appH L3074--3094, which collapses at L3090 to "the constant relative\n'))

    # F-A record copy: research (f) integrated family ----------------------
    E.append(('research-f',
              b'- the integrated family \\(a=-tB(t)-\\int^t\\tfrac12B\\) solves it for arbitrary\n'
              b'  \\(B\\) (verified symbolically).\n'
              b'\n'
              b'So the fixed-volume, transverse, rotation-invariant tensor-block deformation\n'
              b'space is **one free function**, not two. Positive control: a constant 34-block\n'
              b'profile is not transverse (the check fires).\n',
              b'- the integrated family \\(a=-tB(t)-\\int^t\\tfrac12B+C\\) solves it for arbitrary\n'
              b'  \\(B\\) and constant \\(C\\) (verified symbolically, T7 and T8). The integration\n'
              b'  constant is a genuine direction: at \\(B\\equiv0\\) the mode \\(a=C,\\ b=0,\n'
              b'  c=-C\\) is traceless and transverse (T8), and it is the constant relative\n'
              b'  rescaling of the two blocks recorded at appH L3090.\n'
              b'\n'
              b'So the fixed-volume, transverse, rotation-invariant tensor-block deformation\n'
              b'space is **one free function together with the one-parameter constant\n'
              b'mode**, not two free functions. Positive controls: a constant 34-block\n'
              b'profile is not transverse (T7 fires), and the round-1 formula without \\(+C\\)\n'
              b'misses the constant mode at \\(B\\equiv0\\) (T8 fires).\n'))

    # F-E (4), second further occurrence: scope limits ---------------------
    E.append(('fe4b',
              b'which is what appH L2672--2679 asks for; it does not show that candidate is the\n',
              b'which is what appH L2677-2681 asks for; it does not show that candidate is the\n'))

    # F-E (3), third occurrence: no-go evidence ----------------------------
    E.append(('fe3b',
              b'- appH L3083--3085 and L3094: the only computed \\(\\delta\\rho=0\\) class with all\n',
              b'- appH L3083--3085 and L3090: the only computed \\(\\delta\\rho=0\\) class with all\n'))

    # F-E (4), third further occurrence: Remaining open step --------------
    E.append(('fe4c',
              b'   the corresponding area variation** (appH L2672--2679, second clause). Untouched\n',
              b'   the corresponding area variation** (appH L2677-2681, second clause). Untouched\n'))

    # F-E (5): r1 L600, the (c_n) identity pointer in Decision 3 -----------
    E.append(('fe5',
              b'   text (appH L2968, ch07, appH L3072). They appear in "Research and reasoning"\n',
              b'   text (appH L2958/L2966, ch07, appH L3072). They appear in "Research and reasoning"\n'))

    # F-E (3)/(4) in the round-1 read-range annotations (same factual pointers)
    E.append(('fe3d',
              b'and the L3094 collapse). ch17 L120--140, L650--739. ch06 L28--50, L95--118,\n',
              b'and the L3090 collapse). ch17 L120--140, L650--739. ch06 L28--50, L95--118,\n'))

    E.append(('fe4d',
              b'(replica insertion identity, incl. L2672--2679), L2700--2725, L2929--2978\n',
              b'(replica insertion identity, incl. L2677-2681), L2700--2725, L2929--2978\n'))

    # F-A record copy: claim 7 ---------------------------------------------
    E.append(('claim7',
              b'| 7 | The T6/T7 deformation space: traceless in \\((a,b)\\); transversality '
              b'\\(\\iff 2(a+tb)\'+b=0\\); one free function | **established** (T6, T7, symbolic, '
              b'with positive controls); **scope-limited** to the stated rotation-invariant '
              b'Euclidean class |\n',
              b'| 7 | The T6/T7 deformation space: traceless in \\((a,b)\\); transversality '
              b'\\(\\iff 2(a+tb)\'+b=0\\); general solution \\(a=-tB-\\int^t\\tfrac12B+C\\), i.e. '
              b'one free function together with the one-parameter constant mode \\(a=C,\\ b=0\\) '
              b'\\((c=-C)\\) | **established** (T6, T7, T8, symbolic, with positive controls); '
              b'**scope-limited** to the block class with rotation-invariant profiles |\n'))

    # F-E (3), fourth occurrence: claim 9 ----------------------------------
    E.append(('fe3c',
              b'(ch07 L245--246, ch06 L109--117, appH L3094) which I verified in place |\n',
              b'(ch07 L245--246, ch06 L109--117, appH L3090) which I verified in place |\n'))

    # F-C: Anchor field and insertion point --------------------------------
    E.append(('anchor',
              b'**Anchor (verified to occur exactly once):**\n'
              b'`open, although the fixed-algebra first-law identity is established.`\n'
              b'(appH L2234, the last sentence of the `\\paragraph{Missing step.}` block.)\n'
              b'\n'
              b'**Insertion point:** immediately after that sentence and its following blank\n'
              b'line, immediately before the blank line preceding\n'
              b'`\\paragraph{The interface-deformed cone operator (model classification; not\n'
              b'closure).}` (appH L2236, verified to occur exactly once). This places the new\n'
              b'block inside the Problem B ledger section, next to its missing-step statement,\n'
              b'per the manuscript convention for new conditional paragraphs.\n',
              b'**Anchor (verified to occur exactly once, appH L2236 live):**\n'
              b'`\\paragraph{The interface-deformed cone operator (model classification; not '\
              b'closure).}`\n'
              b'It is preceded by the blank line at appH L2235, so `splice_before`\'s\n'
              b'blank-line assertion is satisfied. PRE pin `%s` / 1,391,233 B (re-verified\n'
              b'live this round); the POST pin is recomputed below for the round-2 payload.\n'
              b'\n'
              b'**Insertion point:** immediately before that `\\paragraph` line, i.e. between\n'
              b'the `\\paragraph{Missing step.}` block (appH L2225--2234) and the\n'
              b'`\\paragraph{The interface-deformed cone operator ...}` block. The payload\n'
              b'opens "The missing step above asks for...", which reads correctly against\n'
              b'the preceding Missing-step paragraph. This places the new block inside the\n'
              b'Problem B ledger section, next to its missing-step statement, per the\n'
              b'manuscript convention for new conditional paragraphs.\n'
              b'\n'
              b'*Round-2 correction (finding F-C).* The round-1 Anchor field named the\n'
              b'fragment "open, although the fixed-algebra first-law identity is\n'
              b'established." (appH L2233--2234). That fragment occurs once but\n'
              b'**mid-paragraph**: splicing before it would insert the `\\paragraph` block\n'
              b'inside a sentence, and `splice_before`\'s blank-line assertion fires, so the\n'
              b'round-1 instruction could not execute. The round-1 insertion-point\n'
              b'description was also internally inconsistent (it named both the fragment and\n'
              b'the paragraph). Replaced by the unique anchor line the gatekeeper\'s own r1\n'
              b'splice and certificate used.\n' % PRE_SHA.encode()))

    # right-margin / certificate -------------------------------------------
    E.append(('margin',
              b'**Right-margin discipline.** Every formula above 60 characters is a display;\n'
              b'the longest inline expression is\n'
              b'\\(\\operatorname{Tr}(G_1BG_1P)-\\tfrac12\\operatorname{Tr}(G_1B)\\), which is the\n'
              b'same expression already set inline at appH L2951 and so fits. Paragraph\n'
              b'prose lines are wrapped at roughly 78 columns in the source. **A scratch compile\n'
              b'certificate is required before integration** (see "Special instructions"); I\n'
              b'have not built inside the repository.\n',
              b'**Right-margin discipline (round-2 scans).** The kit\'s 90-byte inline guard is\n'
              b'satisfied on every corrected snippet and on the whole block: the longest\n'
              b'inline math body is 84 B,\n'
              b'\\(\\partial_\\varepsilon S_D=\\operatorname{Tr}(G_1BG_1P)-\\tfrac12\\operatorname{Tr}(G_1B)\\)\n'
              b'(unchanged from round 1; the same expression already set inline at appH\n'
              b'L2951), and the three multi-line corrected snippets carry maxima 29 B, 57 B\n'
              b'and 12 B. Paragraph prose lines are wrapped at roughly 78 columns in the\n'
              b'source; no corrected snippet line exceeds 81 columns.\n'
              b'\n'
              b'**Out-of-repo compile certificate: PASS on the round-2 bytes**\n'
              b'(`cert246_r2_output.txt`, `cert246_r2_probes_output.txt`). Spliced POST\n'
              b'`%s` / 1,396,124 B; sequence rc=[0,0,0,0]; 0 undefined citations,\n'
              b'0 undefined references, 0 multiply-defined, 0 bibtex warnings;\n'
              b'**Overfull \\hbox total 0, >2pt 0, max 0.000pt**; 589 pages; probes\n'
              b'"Stationarity of the tensor block" 1, "counted deformation space" 1,\n'
              b'"non-scalar-ness" 1, "a parallel collapse" 1; throwaway-repo\n'
              b'`git diff --check` rc=0 with the trailing-space control FIRED (rc=2);\n'
              b'scratch trees removed. I have not built inside the repository. The round-1\n'
              b'certificate covers the r1 bytes only and is **void** on this revision; the\n'
              b'gatekeeper re-certifies the revised spliced bytes out-of-repo before any\n'
              b'integration ACCEPT.\n' % POST_SHA.encode()))

    # verification pack: saved output, counts, T8 row ----------------------
    E.append(('pack-output',
              b'**Saved output:** `proposals/246-b-tensor-block-stationarity/verify246_output.txt`\n',
              b'**Saved output:** `proposals/246-b-tensor-block-stationarity/verify246_output_r2.txt`\n'
              b'(round 2). The round-1 output `verify246_output.txt` is kept unchanged for\n'
              b'the audit trail.\n'))

    E.append(('pack-expected',
              b'checks run: 50 ; failures: 0 []\nexit=0\n',
              b'checks run: 61 ; failures: 0 []\nexit=0\n'))

    E.append(('pack-t8row',
              b'integrated family solves for arbitrary \\(B\\) |\n',
              b'integrated family solves for arbitrary \\(B\\) |\n'
              b'| T8 | 11 | **round 2 (finding F-A):** the constant mode \\(a=C,\\ b=0,\\ '
              b'c=-C\\) is traceless for every \\(C\\), all four divergences vanish, it solves '
              b"2(a+tb)'+b=0\\), \\(C\\) is free, the two branches differ by exactly \\(C\\), and at "
              b'\\(B\\equiv0\\) the corrected general solution is \\(a=C\\); three controls fire, '
              b'including the round-1 formula without \\(+C\\) giving \\(a=0\\) |\n'))

    E.append(('pack-total',
              b'Total: **50 checks, 0 failures, exit 0** (as of the run saved in\n'
              b'`verify246_output.txt`).\n',
              b'Total: **61 checks, 0 failures, exit 0** (as of the run saved in\n'
              b'`verify246_output_r2.txt`). Round 1 ran 50 checks; nothing was weakened,\n'
              b'relabelled or removed -- T8 is purely additive (+11 checks).\n'))

    # Decisions Taken: round-2 decisions -----------------------------------
    E.append(('decisions',
              b'   used at appH L2285--2286, L2306--2307, L2328, L2370, L2399.\n'
              b'\n## Milestone assessment\n',
              b'   used at appH L2285--2286, L2306--2307, L2328, L2370, L2399.\n'
              b'\n'
              b'8. **Round 2 applies the review corrections verbatim, programmatically.**\n'
              b'   The five payload snippets were extracted byte-exactly from `review-r1.md`\n'
              b'   by `build246_payload_r2.py` (never retyped) and applied with exactly-once\n'
              b'   assertions; the corrected block was then re-normalised by\n'
              b'   `scripts/payload_kit.py` and re-spliced. **Rejected alternative:**\n'
              b'   retyping the snippets into the round-2 document, which is the recorded\n'
              b'   transcription-drift failure mode.\n'
              b'\n'
              b'9. **Declined the optional payload-label alignment of F-H.** The review makes\n'
              b'   only the special-instruction correction required and marks the payload\n'
              b'   label alignment optional. I applied the required part and left the payload\n'
              b'   wording untouched, to keep the payload delta minimal and byte-auditable.\n'
              b'   The payload\'s own scope sentence and formulas already pin the class.\n'
              b'\n'
              b'10. **Extended finding F-E item (4) to its two further occurrences.** The\n'
              b'   review names appH L262 and L662 for the missing-datum pointer; the same\n'
              b'   drifted pointer "appH L2672--2679" also occurs at Result item 3 and in\n'
              b'   the (f) scope limits. Correcting only the named locations would leave the\n'
              b'   same wrong pointer twice in one document, so all four now read\n'
              b'   "appH L2677-2681". The same extension covers the two read-range\n'
              b'   annotations in "Source reading" that carry the identical drift (the\n'
              b'   replica-insertion range and the collapse line); finding F-E item (5)\n'
              b'   is applied at **both** sites the review names (L138 and the\n'
              b'   Decision-3 copy at L600). These are consistency extensions of\n'
              b'   factual pointer corrections, not new claims, and no quoted text was\n'
              b'   altered. The gatekeeper may reject any of them and I will revert the\n'
              b'   extra sites.\n'
              b'\n'
              b'11. **Re-certified the revised bytes out-of-repo myself, without relaxing the\n'
              b'   gatekeeper\'s duty.** The round-1 certificate is void on any payload\n'
              b'   change, and researcher rule 4.9 asks for a scratch compile before\n'
              b'   submission. I ran `payload_kit.py cert` on the round-2 spliced bytes\n'
              b'   (PASS, 0 Overfull \\hbox above 2pt). This is additional evidence, not a\n'
              b'   substitute: the review assigns re-certification of the revised bytes to\n'
              b'   the gatekeeper in round 2, and that duty stands.\n'
              b'\n'
              b'12. **Added T8 rather than extending T7.** The constant-mode check is a\n'
              b'   separate block with its own controls, so the round-1 T7 checks stay\n'
              b'   byte-identical and the diff is additive (50 -> 61 checks, 0 failures).\n'
              b'\n'
              b'## Milestone assessment\n'))

    # Special instructions: F-H --------------------------------------------
    E.append(('fh',
              b'- The T6/T7 deformation space is stated only in the rotation-invariant,\n'
              b'  \\(P\\)-even, block class with vanishing mixed \\(12\\)--\\(34\\) components and\n'
              b'  profiles in \\(t=r^2\\) alone. Do not present it as exhausting the appH L3074\n',
              b'- The T6/T7 deformation space is stated only in the block class with\n'
              b'  rotation-invariant profiles (functions of \\(t=r^2\\) alone) and vanishing\n'
              b'  mixed \\(12\\)--\\(34\\) components. Do not present it as exhausting the appH L3074\n'))

    # Special instructions: certificate duty and re-run command ------------
    E.append(('cert-duty',
              b'**Required before integration.** A scratch compile certificate for the spliced\n'
              b'`chapters/appH-microscopic-proofs.tex`, built **outside** the repository, with\n'
              b'no Overfull \\hbox above 2pt added. I have not built inside the repository and\n'
              b'cannot certify the payload compiles; the integrator must run\n'
              b'`scripts/payload_kit.py cert` on an out-of-repo copy.\n'
              b'\n'
              b'**Re-run command for the whole pack.**\n'
              b'`cd C:/Users/redgi/Projects/namcg-lab@gpu/proposals/246-b-tensor-block-stationarity && python -I verify246.py`\n'
              b'\xe2\x80\x94 expected `checks run: 50 ; failures: 0 []`, exit 0.',
              b'**Required before integration.** The round-1 out-of-repo compile certificate\n'
              b'covers the r1 bytes only and is **void** on this revision. I have run\n'
              b'`scripts/payload_kit.py cert` on the round-2 spliced bytes out-of-repo\n'
              b'(PASS; see "Proposed changes"), but the gatekeeper must re-certify the\n'
              b'revised spliced bytes in round 2 and the integrator must re-run\n'
              b'`scripts/build_check.py` and `payload_kit.py cert` on the live tree at\n'
              b'integration time (245 F9 pattern), re-verifying PRE live because another\n'
              b'chain may have moved the text. The payload\'s closing status sentence must\n'
              b'not be removed.\n'
              b'\n'
              b'**Re-run command for the whole pack.**\n'
              b'`cd C:/Users/redgi/Projects/namcg-lab@gpu/proposals/246-b-tensor-block-stationarity && python -I verify246.py`\n'
              b'\xe2\x80\x94 expected `checks run: 61 ; failures: 0 []`, exit 0.\n'
              b'\n'
              b'**Re-run command for the payload build.**\n'
              b'`cd C:/Users/redgi/Projects/namcg-lab@gpu/proposals/246-b-tensor-block-stationarity && python -I -X utf8 build246_payload_r2.py`\n'
              b'-- expected `BUILD OK`, the r1 pin reproduced\n'
              b'(`8b788507a0972e3ffe1e85c0e85ec6b31853acfd` / 4,443 B), `payload guards: CLEAN`,\n'
              b'all 22 `CTRL-*` FIRED, and POST `%s` / 1,396,124 B.\n'
              b'\n'
              b'**Re-run command for the independent round-2 re-check.**\n'
              b'`cd C:/Users/redgi/Projects/namcg-lab@gpu/proposals/246-b-tensor-block-stationarity && '
              b'python -I -X utf8 final_check246_r2.py`\n'
              b'\xe2\x80\x94 expected `checks run: 95 ; failures: 0 []` and `FINAL CHECK OK`, exit 0.\n')
              )

    return E


ROUND2_RECORD = b'''
## Round-2 record

Round 2 applies the eight required corrections of `review-r1.md` (verdict:
ACCEPT WITH REQUIRED REVISIONS). No new mathematics is originated here: every
payload change is the gatekeeper\'s verbatim snippet, extracted programmatically
from `review-r1.md` by `build246_payload_r2.py` and applied with exactly-once
assertions. The payload text was never retyped.

### Findings and the exact edit applied

| finding | severity | where | edit applied |
|---|---|---|---|
| F-A | major | payload general-solution sentence; record copies at Result item 3, claim 7, research (f) | Corrected snippet 1 applied verbatim: the general solution now carries `+C`, and the counted space is "one free function together with the one-parameter constant mode \\(a=C,\\ b=0\\) \\((c=-C)\\), the constant relative rescaling of the two blocks". The three record copies are aligned to the same statement. New check block **T8** verifies the mode is traceless and transverse and that the round-1 formula without `+C` misses it. |
| F-B | major | payload localization consequence; record copy at research (c) | Corrected snippet 2 applied verbatim: the consequence is now conditional, the rigidity is stated as the iff it is, "the dual of \\(H_D^{(0)}\\)" is replaced by the linear functional \\(\\delta\\rho\\mapsto\\operatorname{Tr}(\\delta\\rho\\,H_D^{(0)})\\), and the non-scalar-ness of \\(H_D^{(0)}\\) is recorded as **not derived here**. Research (c) is aligned, including the two load-bearing premises. |
| F-C | minor (required before integration) | Anchor field and insertion-point description | Re-anchored to the unique line `\\paragraph{The interface-deformed cone operator (model classification; not closure).}` (appH L2236 live, preceded by the blank line at L2235), with the PRE pin and the recomputed POST pin. The round-1 fragment anchor and the inconsistent insertion-point description are replaced; the replacement is recorded in place. |
| F-D | minor | payload "nonempty and countable" | Corrected snippet 3 applied verbatim: `countable` -> `counted`. |
| F-E | minor | five record line-number pointers | All five applied: third form -> appH L2668-2673 (second form L2958, L2966); ch06 L285--287 -> ch06 L280-283; collapse record L3094 -> L3090 (three sites); missing datum L2672--2679 -> L2677-2681 (the review's "L262" is the pointer-bearing line appH L261 in the pinned r1 bytes, corrected there; plus two further occurrences of the same pointer, Decision 10); \\(c_n\\) identity appH L2968 -> L2958/L2966 at **both** sites the review names (L138 and the Decision-3 copy at L600). Every quoted *text* is unchanged; only pointers moved. |
| F-F | minor | payload "the same collapse" | Corrected snippet 4 applied verbatim: `the same collapse` -> `a parallel collapse`. |
| F-G | minor | payload rotation-covariant-directions sentence | Corrected snippet 5 applied verbatim: the sentence now records the first-order \\(\\delta\\rho=0\\) directions as the variations at fixed \\(G\\)-volume density, on which \\(\\delta G\\) is traceless -- faithful to appH L3083, which states the iff and *then* the fixed-volume consequence. |
| F-H | minor | Special instructions | Corrected snippet 8 applied verbatim: "block class with rotation-invariant profiles (functions of \\(t=r^2\\) alone) and vanishing mixed \\(12\\)--\\(34\\) components". The optional payload-label alignment was **declined** (Decision 9). |

### Round-2 pins

| object | sha1 | bytes |
|---|---|---|
| `proposal-r1.md` (input, unchanged, audit trail) | `78a2563c4219f83b49570c68fcd144e350394933` | 41,860 |
| `review-r1.md` (input, unchanged) | `397b30128e92f9623d9e6db4efe99bb8189147d5` | 35,344 |
| PRE `chapters/appH-microscopic-proofs.tex` (re-verified LIVE) | `160d9fbb9f18f592a39de3f4d9dd7f572bae869e` | 1,391,233 |
| r1 CRLF payload (reproduced from the r1 block, gatekeeper-certified) | `8b788507a0972e3ffe1e85c0e85ec6b31853acfd` | 4,443 |
| `payload_r2.tex` (standalone LF source, 75 lines) | `17840ee15869c2f9f2175209431e4f0ac3112f08` | 4,813 |
| round-2 CRLF payload (kit normalisation, spliced bytes) | `399f85cad1eaccd6a487fa9a4499e18a9f9e28df` | 4,891 |
| POST spliced appH (= PRE + payload, independently sliced) | `df10164ac15ceef5e7312fb83f1a888a0dc78a45` | 1,396,124 |
| `verify246.py` (round 2, T8 added) | `745dde00e08beec0eaddb12b74a7327553d7ecb4` | 18,488 |
| `verify246_output_r2.txt` | `c599971ab29dca1d357083c15fd6e387537822bd` | 5,068 |
| `build246_payload_r2.py` | `f3520b0452366b989a2c55e8190b95a4581365e6` | 18,895 |
| `build246_payload_r2_output.txt` | `b9a3b6feba90eeb12cafca5899d19f925fd3deaa` | 5,685 |
| `mk_splice246_r2.py` | `04470909de30a923ddd25e039d54d1c987114b14` | 1,943 |
| `patch_verify_t8.py` (adds check block T8) | `de2fe1b3fd5e3a4d21dcbbccd9be0e6123dad8be` | 5,479 |
| `patch_closer.py` (fixes the kit closer guard) | `f21240514c84d56c1a2d96ec9c094c7538e34d56` | 1,550 |
| `cert246_r2_output.txt` (out-of-repo CERT PASS) | `76e625db354f6b9e3a1db249b08bd7c24291b8f1` | 654 |
| `cert246_r2_probes_output.txt` (CERT PASS + probes) | `ab494cf18e8358e760f2bb6042c87439efc341e4` | 837 |
| `verify246_output.txt` (round 1, kept unchanged) | `a3a5544185100bf3f4866a4aef7b6cdafc0bf167` | 4,231 |
| `final_check246_r2.py` (independent round-2 re-check) | `ba50d57556858d4cce51e2e3d0aac7011f6f7b79` | 14,027 |
| `build246_proposal_r2.py` (this document's generator) | not self-pinned; reported in the hand-off | -- |

POST accounting: 1,391,233 + 4,891 = 1,396,124, and the kit splice equals the
independent slicing `PRE[:i] + payload + PRE[i:]` at the unique anchor index
`i` (appH L2236). The payload occupies POST lines 2236-2311; the anchor moves
from PRE line 2236 to POST line 2312.

### Verification

`python -I verify246.py` -> `checks run: 61 ; failures: 0 []`, exit 0 (round 1:
50 checks, 0 failures; nothing weakened or removed). Out-of-repo compile
certificate on the round-2 spliced bytes: **CERT PASS**, 0 Overfull \\hbox
(total 0, >2pt 0, max 0.000pt), 589 pages, probes 1/1 on "Stationarity of the
tensor block", "counted deformation space", "non-scalar-ness" and "a parallel
collapse". Kit guards on the round-2 CRLF payload: **CLEAN**, all 22 positive
controls FIRED.

The gatekeeper's round-1 out-of-repo compile certificate covers the **r1 bytes
only** and is **void** on this revision. My own out-of-repo certificate above is
additional evidence, not a substitute: the gatekeeper must re-certify the revised
spliced bytes (`df10164ac15ceef5e7312fb83f1a888a0dc78a45` / 1,396,124 B) out-of-repo
before any integration ACCEPT, and the integrator must re-verify PRE live and re-run
`scripts/build_check.py` at integration time.

An independent re-check of the whole round-2 deliverable, `final_check246_r2.py`,
recomputes every pin from the bytes on disk, re-verifies PRE live, re-derives POST
by plain slicing and compares it with the kit splice, re-extracts the payload block
from this document and matches it byte-for-byte against `payload_r2.tex`,
re-extracts all five corrected snippets from `review-r1.md` and re-matches them in
the payload, re-runs `verify246.py` as a subprocess and compares with the saved
output, and confirms no manuscript byte was written this round. Expected last lines:
`checks run: 95 ; failures: 0 []` and `FINAL CHECK OK`, exit 0.

### Status

**No status, priority or completion-classification label was touched anywhere in
this round.** Problem B remains `OPEN` / `CRITICAL PATH` / `PROGRAMME CONDITIONAL`
(appH L2202--2205, re-verified live). The payload\'s closing status sentence is
byte-identical to round 1 and was not removed. Round 2 changes no claim\'s
classification beyond what the review specifies: the localization consequence
moves from "established" to "conditional" in the *record* exactly as finding
F-B requires, and the counted deformation space gains the constant mode exactly
as finding F-A requires. Nothing is derived that closes Problem B.
'''


def main():
    control_replace_once()
    r1 = rd(R1, R1_SHA, R1_LEN)
    rd(RV, RV_SHA, RV_LEN)
    pay_src = rd(PAY, PAY_SHA, PAY_LEN)
    p('pins confirmed: proposal-r1.md, review-r1.md, payload_r2.tex, PRE (live)')
    pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA, length=PRE_LEN)
    pay = pk.to_crlf_payload(pay_src)
    assert hashlib.sha1(pay).hexdigest() == PAY_CRLF_SHA and len(pay) == PAY_CRLF_LEN
    post = pk.splice_before(pre,
                            b'\\paragraph{The interface-deformed cone operator '
                            b'(model classification; not closure).}', pay)
    assert hashlib.sha1(post).hexdigest() == POST_SHA and len(post) == POST_LEN
    p('PRE/POST re-derived: POST %s / %d B (= PRE %d + payload %d)'
      % (POST_SHA, POST_LEN, PRE_LEN, PAY_CRLF_LEN))

    doc = r1
    total = 0
    for tag, old, new in edits():
        n0 = len(doc)
        doc = replace_once_checked(doc, old, new, tag)
        d = len(doc) - n0
        total += d
        p('  edit %-16s %+6d B' % (tag, d))
    p('record edits applied: %d ; net %+d B' % (len(edits()), total))

    # payload block swap by line range (never retyped)
    lines = doc.split(LF)
    lead = [i for i, l in enumerate(lines) if l.startswith(b'**Payload** (CRLF;')]
    assert len(lead) == 1, ('payload lead line', lead)
    a = lead[0] + 2
    assert lines[a] == b'```latex', lines[a][:40]
    b = a + 1
    while lines[b] != b'```':
        b += 1
    assert lines[a + 1].startswith(b'\\paragraph{Stationarity of the tensor block'), lines[a + 1][:60]
    n_r1 = b - a - 1
    new_lines = lines[:a + 1] + pay_src.split(LF) + lines[b:]
    doc = LF.join(new_lines)
    p('payload block swapped at line %d: r1 %d lines -> r2 %d lines'
      % (a + 1, n_r1, len(pay_src.split(LF))))
    assert doc.count(pay_src) == 1, 'payload block not present exactly once'

    # append the round-2 record
    doc = doc.rstrip(LF) + LF + ROUND2_RECORD
    assert not doc.endswith(b'\n\n'), 'trailing blank lines'

    # ---- invariants on the finished document -------------------------------
    # The round-2 record quotes the findings it corrects, so the stale-pointer
    # invariants are applied to the proposal body (everything before the record);
    # the record itself is checked separately for the corrected pointers.
    rk = doc.index(b'## Round-2 record')
    body, rec = doc[:rk], doc[rk:]
    assert doc.count(b'## Round-2 record') == 1

    # F-D: the payload block carries 'counted', not 'countable'
    pay_norm = pay_src.replace(LF, b' ')
    assert body.count(pay_src) == 1 and doc.count(pay_src) == 1
    assert b'countable' not in pay_src
    assert b'nonempty and counted' in pay_norm, 'F-D snippet 3 not applied verbatim'
    assert pay_src.count(b'counted') == 2, 'counted count changed'
    assert body.count(b'countable') == 0, 'F-D not applied in the document body'
    assert rec.count(b'countable') == 2, 'record quotation count changed'

    # stale round-1 pointers and counts, checked in the body
    for stale in (b'appH L3094', b'appH L2968', b'ch06 L285--287', b'L3094 collapse',
                  b'incl. L2672--2679', b'checks run: 50', b'round K=1'):
        assert stale not in body, 'stale round-1 text left in the body: %r' % stale
    # the single permitted occurrence in the body is Decision 10's quotation of
    # the drift it corrects
    assert body.count(b'appH L2672--2679') == 1, 'drifted-pointer quotation count'

    # the corrected pointers are present
    for good in (b'appH L2677-2681', b'appH L3090', b'ch06 L280-283',
                 b'checks run: 61 ; failures: 0 []', b'round K=2'):
        assert good in body, 'corrected pointer missing from the body: %r' % good
    assert doc.count(b'checks run: 61 ; failures: 0 []') == 3

    # F-H: the rotation-covariance descriptor
    assert b'P\\)-even, block class' not in doc, 'F-H not applied'
    refs = sorted(set(re.findall(rb'\\(?:ref|eqref)\{([^}]*)\}', doc)))
    p('refs named in the document: %s' % ', '.join(x.decode() for x in refs))
    assert not doc.startswith(b'\xef\xbb\xbf'), 'BOM'
    doc.decode('utf-8')

    open(OUT, 'wb').write(doc)
    back = open(OUT, 'rb').read()
    assert back == doc
    p('')
    p('wrote %s' % OUT)
    p('proposal-r2.md  sha1 %s  %d B  %d lines'
      % (hashlib.sha1(back).hexdigest(), len(back), back.count(LF) + 1))
    p('BUILD OK')


if __name__ == '__main__':
    main()