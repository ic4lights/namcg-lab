# Surgical fixes to proposal-r1.md after the C8d root-cause finding (run bori3df54)
# and the payload translation-vector edit. Run from repo root: python -I proposals/149-a-rank4-statelevel-egorov-bridge/patch_proposal_r1.py
import io, os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'proposal-r1.md')
s = io.open(p, 'r', encoding='utf-8', newline='').read()

def rep(old, new, cnt=1):
    global s
    assert s.count(old) == cnt, ('MISS', old[:60], s.count(old))
    s = s.replace(old, new)

# 1. Step 7 shear sign and derivative (backslashes literal in this file)
rep(r'\(y=x+(-\ell\alpha,\ell n,0,0)\) (C8d) — the sign follows from',
    r'\(y=x+(\ell\alpha,-\ell n,0,0)\) (C8d) — the sign follows from')
rep(r'\(\zeta\cdot\nabla\Lambda=\alpha\), \(\zeta_1\partial_2\Lambda-\zeta_2\partial_1\Lambda=-n\) and matches C8b;',
    r'\(\zeta\cdot\nabla\Lambda=\alpha\), \(\zeta_1\partial_2\Lambda-\zeta_2\partial_1\Lambda=+n\) together with'
    r' the conjugation pullback \(p\mapsto p-\nabla\Lambda\) and \(X_k=\mathrm i\ell E_k\); consistent with C8b'
    r' (\(U^\dagger X_0U=X_0-\ell\alpha\), \(U^\dagger X_1U=X_1+\ell n\)) by re-conjugating the pair identity;')

# 2. Check-history block: real C8d root cause + payload edit disclosure
rep('**Check-history honesty (verification-side fixes found during round 1; the payload text never changed\nbecause these were never payload errors).**',
    '**Check-history honesty (verification-side fixes found during round 1).**')
rep(r'''(c) C8d's expected shear sign was \((+\ell\alpha,-\ell n)\);
the correct conjugation shift is \((-\ell\alpha,+\ell n)\) (hand-derived above; the payload already printed
\(x\mapsto x+\ell(-\alpha,n,0,0)\)), and the C8-CTRL formula had an algebra slip; both fixed, C8d passes
and C8-CTRL fires. All controls re-verified firing after the fixes.''',
    r'''(c) C8d failed twice, for two reasons, before
its math was right: first its rhs built \(W(f\circ y)\) from \(y\) still written in the \(x\)-labels without the
substitution into \((\zeta,p)\), so the Weyl symmetrizer treated \(x_0,\dots,x_3\) as \(p\)-constant and every
test failed; second an intermediate "fix" flipped the shift sign, which was itself wrong and was reverted after
re-deriving the conjugation pullback (Step 7 above: the true shear is \(+\ell\alpha\) in \(x_0\), \(-\ell n\) in
\(x_1\)). C8-CTRL additionally had an algebra slip (fixed to the lhs-minus-target form). After these fixes C8d
passes and C8-CTRL fires. All controls re-verified firing after the fixes. The payload carried one deliberate
edit in round 1: the commuting translation vector now reads \(\ell(\alpha,-n,0,0)\), the true pair-shear vector,
replacing \(\ell(-\alpha,n,0,0)\) written before the shear sign was re-derived; the statement is true for every
constant \((v_0,v_1)\) (C5l, generic), so nothing beyond this one vector symbol changed.''')

# 3. Payload LaTeX block: the edited clause
rep(r'\((x_0,x_1)\)-translations \(x\mapsto x+\ell\,(-\alpha,n,0,0)\)',
    r'\((x_0,x_1)\)-translations \(x\mapsto x+\ell\,(\alpha,-n,0,0)\)')

# 4. Pins in Proposed changes
rep(r'''INS `201775e00efbac0f8ea3139e89dadcdc145a503f` / 2992 B (CRLF, ends closer+CRLF CRLF);
  POST `296feba68e70bbeded551b75a026f634cb0c5e7f` / 982666 B''',
    r'''INS `8ff3207b8db884f76134314290aceb64d99898fe` / 2992 B (CRLF, ends closer+CRLF CRLF);
  POST `cac71c5d889c26260d99009b350ff58df38f7623` / 982666 B''')
rep(r'payload text (file `payload_src.tex`, sha1 `682371103053f4e7c5d749781d5a972c4efb3880`)',
    r'payload text (file `payload_src.tex`, sha1 `4aa6b6e294217de171df678b46660241d0e8b9ec`)')

# 5. Verification scripts section: script hashes, pins, C8d name, cert placeholder
rep(r'`s149_egorov_core.py` (sha1 `66de9eb6019e75a2fbb47cbb89f6173a34e36a60`)',
    r'`s149_egorov_core.py` (sha1 `d5ff6f942001642687fc890d06e18294995b6e9c`)')
rep('`C9 iteration spot ...`), every `CTRL` control line reports FIRING',
    '`C9 iteration spot ...`, `C8d U W(f o x) U^dag = W(f o y), y = x + (l a, -l n, 0, 0), deg f<=2`), every `CTRL` control line reports FIRING')
rep(r'''`POST 296feba68e70bbeded551b75a026f634cb0c5e7f / 982666 B`; `SLICE-CHECK OK`; `anchor line 210 (PRE)`;''',
    r'''`POST cac71c5d889c26260d99009b350ff58df38f7623 / 982666 B`; `SLICE-CHECK OK`; `anchor line 210 (PRE)`;''')
rep(r'''`INS 201775e00efbac0f8ea3139e89dadcdc145a503f / 2992 B`;
   `POST 296feba68e70bbeded551b75a026f634cb0c5e7f / 982666 B`''',
    r'''`INS 8ff3207b8db884f76134314290aceb64d99898fe / 2992 B`;
   `POST cac71c5d889c26260d99009b350ff58df38f7623 / 982666 B`''')
rep(r'`make_cert.py` (`cb3ea986d860c773865e4dfe508d0a365b5d2c14`)',
    r'`make_cert.py` (`1f087f75bc0838268b2ec31228c9d16d31011c2c`)')
rep(r'''`exact finite-time Egorov identity` each 1; scratch in %TEMP% removed at exit. Recorded certificate
   (same payload/appH bytes): rc `[0,0,0,0]`, `undefined ... 0`, `Overfull hbox: total 0, > 2.0pt 0, max
   0.000pt`, 477 pages, probes 1/1/1, throwaway `git diff --check` clean with injected control firing.''',
    r'''`exact finite-time Egorov identity` each 1; scratch in %TEMP% removed at exit. Recorded certificate
   for these exact payload bytes: <<CERT-SUMMARY>>.''')
# also fix the duplicate old-pin line in the earlier (reproduce) sentence if present
rep('(Re-run live in this round: all reproduced.)', '(Re-run live in this round after the payload edit: all reproduced.)')

# 6. Decisions Taken: C8d bullet and cert bullet
rep(r'''- Fixed the three verification-side defects ((a) sequential subs, (b) C6 coverage, (c) C8d sign/CTRL slip)
  rather than weakening the payload claims, because in each case the claim is true and the check, not the
  claim, was wrong; every fix was followed by a full battery re-run with controls re-firing. Rejected:
  narrowing C6/C7 to the sample class (would understate a verifiable fact).''',
    r'''- Fixed the verification-side defects ((a) sequential subs, (b) C6 coverage, (c) C8d missing
  label substitution in the rhs plus an intermediate wrong-sign detour, (d) C8-CTRL algebra slip) rather than
  weakening the payload claims: in each case the claim was true and the check, not the claim, was wrong; every
  fix was followed by a full battery re-run with controls re-firing. Rejected: narrowing C6/C7 to the sample
  class (would understate a verifiable fact), and keeping the guessed \((-\ell\alpha,+\ell n)\) shear after the
  re-derivation showed \(p\mapsto p-\nabla\Lambda\) gives \((+\ell\alpha,-\ell n)\).''')
rep(r'''- Did not re-certify with new numbers: the payload bytes and PRE are unchanged since the recorded
  certificate; `make_cert.py` ships so the gatekeeper regenerates the certificate mechanically.''',
    r'''- Edited the payload's commuting-translation vector to the true pair-shear \(\ell(\alpha,-n,0,0)\)
  (the claim is C5l-generic, so no other sentence depends on it), re-ran the guards/splice for new pins, and
  re-ran the compile certificate for the new bytes; `make_cert.py` ships so the gatekeeper regenerates it.''')

# 7. Gatekeeper instructions: correct hand-derivation target
rep(r'''the C8d shear sign \((-\ell\alpha,+\ell n)\) by the hand computation
  \(\zeta\cdot\nabla\Lambda=\alpha,\ \zeta_1\partial_2\Lambda-\zeta_2\partial_1\Lambda=-n\); and confirm
  `simultaneous=True` is used at the five composition sites.''',
    r'''the C8d shear sign \((+\ell\alpha,-\ell n)\) from \(\zeta\cdot\nabla\Lambda=\alpha\),
  \(\zeta_1\partial_2\Lambda-\zeta_2\partial_1\Lambda=+n\), the pullback \(p\mapsto p-\nabla\Lambda\), and
  \(X_0=+\mathrm i\ell(\zeta\cdot\nabla+1)\); confirm `simultaneous=True` is used at the five composition sites
  and that C8d's rhs applies `.subs(subx)` to \(f\circ y\) before Weyl symmetrization.''')

io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('PATCH-OK', len(s))
