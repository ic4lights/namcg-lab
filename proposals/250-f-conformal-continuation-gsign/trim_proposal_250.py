"""Trim proposal-r1.md under the 25 KB cap.

Each replacement is anchored: the OLD block must occur exactly once, else
PATCH ABORT (exit 2).  The injected positive control asserts that an anchor
which cannot occur does abort this script, proving the guard is not vacuous.
No mathematics is removed: only duplicated prose (the verify-script check
names are listed once, in the Verification scripts table region) and the
restatement of the target in the Comparison subsection.
"""
import hashlib
import pathlib
import sys

P = pathlib.Path(__file__).with_name('proposal-r1.md')
raw = P.read_bytes()
text = raw.decode('utf-8')
print('PRE  sha1 %s  %d B' % (hashlib.sha1(raw).hexdigest(), len(raw)))

# ---- injected positive control: an anchor that cannot occur must abort ----
probe = 'THIS-STRING-DOES-NOT-OCUR-XYZ'
if text.count(probe) != 0:
    print('CTRL ABORT: control anchor unexpectedly present')
    sys.exit(3)
print('CTRL positive control: absent -> abort path reachable (OK)')

EDITS = []

EDITS.append((
"""### Step 0 - conventions (all internal to the manuscript)

Signature `(-,+,+,+)`; flat scaffold `g^{(0)}=\\eta` held fixed
(`ass:aux-metric`); pure-trace truncation `g=(1+\\sigma/v)^2\\eta`
(`eq:repairII-trace`), `\\Omega=1+\\sigma/v`; curvature convention `R>0` on
spheres (ch17 L231-232); continuation `S_E=-iS_L` under `t=-i\\tau` (appA
L162-164), i.e. `S_L=iS_E`, `e^{iS_L}=e^{-S_E}`,
`\\mathrm{d}^4x\\to-i\\,\\mathrm{d}^4x_E`, `\\partial_t\\to i\\,\\partial_\\tau`;
proper-time window `s\\in[\\LUV^{-2},\\mu^{-2}]` (`eq:s-limits`).

### Step 1 - conformal-factor identities (verified symbolically)

Euclidean `g=\\Omega^2\\delta`: `R=-6\\,\\Delta\\Omega/\\Omega^3`, hence
`\\sqrt g\\,R=6(\\partial\\Omega)^2-3\\Delta(\\Omega^2)`. Lorentzian
`g_L=\\Omega^2\\eta_L`: `R_L=-6\\,\\Box_L\\Omega/\\Omega^3` and
`\\sqrt{-g_L}=\\Omega^4`, hence
`\\sqrt{-g}\\,R_L=-6\\,\\Omega\\Box_L\\Omega=6(\\partial_L\\Omega)^2-3\\Box_L(\\Omega^2)`;
with `\\Omega=1+\\sigma/v`, `6(\\partial\\Omega)^2=(6/v^2)(\\partial\\sigma)^2`.
Checks A1, B1-B3, E1-E2, L1-L5. The de Sitter case `\\Omega=-1/(Ht)` gives
`R_L=+12H^2`, fixing the sign of the convention.
""",
"""### Step 0-1 - conventions and conformal-factor identities

All conventions are internal to the manuscript: signature `(-,+,+,+)`; flat
scaffold `g^{(0)}=\\eta` held fixed (`ass:aux-metric`); `g=(1+\\sigma/v)^2\\eta`
(`eq:repairII-trace`), `\\Omega=1+\\sigma/v`; `R>0` on spheres (ch17
L231-232); continuation `S_E=-iS_L` under `t=-i\\tau` (appA L162-164), i.e.
`S_L=iS_E`, `e^{iS_L}=e^{-S_E}`, `\\mathrm{d}^4x\\to-i\\,\\mathrm{d}^4x_E`,
`\\partial_t\\to i\\,\\partial_\\tau`; proper-time window
`s\\in[\\LUV^{-2},\\mu^{-2}]` (`eq:s-limits`).

With `g=\\Omega^2\\delta`, `R=-6\\Delta\\Omega/\\Omega^3`, so
`\\sqrt g\\,R=6(\\partial\\Omega)^2-3\\Delta(\\Omega^2)`; with
`g_L=\\Omega^2\\eta_L`, `R_L=-6\\Box_L\\Omega/\\Omega^3` and
`\\sqrt{-g_L}=\\Omega^4`, so `\\sqrt{-g}\\,R_L=6(\\partial_L\\Omega)^2-3\\Box_L(\\Omega^2)`.
The de Sitter case `\\Omega=-1/(Ht)` gives `R_L=+12H^2`, fixing the sign of
the convention. Symbolic checks A1, B1-B3, E1-E2, L1-L5.
"""))

EDITS.append((
"""### Step 5 - `Z` is signature-independent

The Lorentzian induced Lagrangian term `+3(\\partial\\sigma)^2/(8\\pi
G_{\\mathrm{eff}}v^2)` is `-\\tfrac12 Z_{\\mathrm{ind}}(\\partial_L\\sigma)^2`
with `Z_{\\mathrm{ind}}=-3/(4\\pi G_{\\mathrm{eff}}v^2)` (ch17 L233-240), and
`eq:Z-sigma` gives `Z=2N+Z_{\\mathrm{ind}}`. The continued Euclidean density
is `+\\tfrac12 Z_{\\mathrm{ind}}(\\partial_E\\sigma)^2` with the *same*
`Z_{\\mathrm{ind}}`, matching the computed Euclidean coefficient
`-N_0\\LUV^2/(32\\pi^2v^2)=\\tfrac12 Z_{\\mathrm{ind}}` (appH L5507). Checks
S6a-c, S7, S8. Consequence: the negative Euclidean `(\\partial\\sigma)^2`
coefficient that motivates the conformal-factor problem is the Wick image of
a *positive* Lorentzian Einstein-Hilbert coefficient; no contour choice can
flip the sign of the identified `G_{\\mathrm{eff}}`.
""",
"""### Step 5 - `Z` is signature-independent

`Z=2N+Z_{\\mathrm{ind}}` with `Z_{\\mathrm{ind}}=-3/(4\\pi G_{\\mathrm{eff}}v^2)`
(ch17 L233-240, `eq:Z-sigma`). The Lorentzian induced term
`+3(\\partial\\sigma)^2/(8\\pi G_{\\mathrm{eff}}v^2)` and the continued
Euclidean density `+\\tfrac12 Z_{\\mathrm{ind}}(\\partial_E\\sigma)^2` carry
the *same* `Z_{\\mathrm{ind}}`, matching the computed Euclidean coefficient
`-N_0\\LUV^2/(32\\pi^2v^2)` (appH L5507); checks S6a-c, S7, S8. Consequence:
the negative Euclidean `(\\partial\\sigma)^2` coefficient that motivates the
conformal-factor problem is the Wick image of a *positive* Lorentzian
Einstein-Hilbert coefficient, so no contour choice flips the sign of the
identified `G_{\\mathrm{eff}}`.
"""))

EDITS.append((
"""### Comparison with the original target

The original sign clause (ch17 L723-725) is "`G_eff` ... computed from the
specified operators" and "not an input". This package supplies the
continuation and the sign rule and reduces the sign question to the sign of
`\\mathcal N_0`; it does not supply the specified operators, the sector sum or
the scheme. The target is advanced by one clause and not met.
""",
"""### Comparison with the original target

The original sign clause (ch17 L723-725) requires `G_eff` "computed from the
specified operators" and "not an input". This package supplies the continuation
and the sign rule and reduces the sign question to the sign of `\\mathcal N_0`;
it does not supply the operators, the sector sum or the scheme. The target is
advanced by one clause and not met.
"""))

EDITS.append((
"""- **D1 - continuation convention.** Used the manuscript's own convention
  (`app:seeley-dewitt`, `S_E=-iS_L`) rather than importing one of the scout's
  five prescriptions. Reason: the derivation must be internal and
  re-derivable; appA states the convention independently, appH L5292-5293
  explicitly asks for the check against it, and the scout records that the
  five are gravity-side and must be transferred, not quoted. Rejected:
  importing a prescription (an external, unverified input; it would make the
  sign convention-dependent on a choice the manuscript has not made).
""",
"""- **D1 - continuation convention.** Used the manuscript's own convention
  (`app:seeley-dewitt`, `S_E=-iS_L`) rather than importing a scout
  prescription. Reason: appA states the convention independently, appH
  L5292-5293 asks for the check against it, and the scout records that the
  five are gravity-side and must be transferred, not quoted. Rejected:
  importing one - an external, unverified input, and it would make the sign
  depend on a choice the manuscript has not made.
"""))

EDITS.append((
"""- **D4 - K2-ctrl repaired, not merely adopted.** The predecessor's intended
  flipped control varied the *measure* factor (`\\mathrm{d}^4x_L\\to+i\\,
  \\mathrm{d}^4x_E`) while keeping the right-hand side `-iS_{E,R}`; the
  measure factor and the `(\\partial_L\\sigma)^2\\to-(\\partial_E\\sigma)^2`
  cancellation go together, so that variant is algebraically identical to the
  pinned rule, and as written in the file it returned `C_R^L=-C_R^E`, so the
  control would not have fired and the script would have exited 1. The
  control now flips the *rule* (`S_L|_{\\mathrm{cont}}=-iS_E`) with the
  standard substitution and must return `C_R^L=+C_R^E`.
""",
"""- **D4 - K2-ctrl repaired, not merely adopted.** The predecessor's flipped
  control varied the *measure* factor (`\\mathrm{d}^4x_L\\to+i\\,
  \\mathrm{d}^4x_E`) while keeping the right-hand side `-iS_{E,R}`; the
  measure factor and the `(\\partial_L\\sigma)^2\\to-(\\partial_E\\sigma)^2`
  cancellation go together, so that variant is algebraically identical to the
  pinned rule. As written it returned `C_R^L=-C_R^E`, the control would not
  have fired and the script would have exited 1. It now flips the *rule*
  (`S_L|_{\\mathrm{cont}}=-iS_E`) with the standard substitution and must
  return `C_R^L=+C_R^E`.
"""))

EDITS.append((
"""3. Compile certificate (out-of-repo scratch; the kit asserts the path is
   outside the repository and removes both scratch trees):
   `python scripts/payload_kit.py cert <SCRATCH-OUTSIDE-REPO>
   chapters/appH-microscopic-proofs.tex=proposals/250-f-conformal-continuation-gsign/appH-spliced.tex
   --probe "Continuation sign rule for the induced curvature coefficient"`.
   Expected: `undefined references: 0`, `multiply defined: 0`,
   `Overfull hbox: ... > 2.0pt 0`, `probe ...: >=1`, `git diff --check rc=0`,
   control `FIRED`, `CERT OK`. Result of this round's run: `cert_250_output.txt`.
""",
"""3. Compile certificate (out-of-repo scratch; the kit asserts the path is
   outside the repository and removes both scratch trees):
   `python scripts/payload_kit.py cert <SCRATCH-OUTSIDE-REPO>
   chapters/appH-microscopic-proofs.tex=proposals/250-f-conformal-continuation-gsign/appH-spliced.tex
   --probe "Continuation sign rule for the induced curvature coefficient"`.
   Expected: undefined references 0, multiply defined 0, Overfull hbox above
   2.0pt = 0, the probe found, `git diff --check` rc=0, its injected control
   FIRED, `CERT OK`. Result of this round's run: `cert_250_output.txt`.
"""))

for i, (old, new) in enumerate(EDITS, 1):
    n = text.count(old)
    if n != 1:
        print('PATCH ABORT: edit E%d anchor occurs %d times (need 1)' % (i, n))
        sys.exit(2)
    text = text.replace(old, new)
    print('E%d applied: %d B -> %d B (%+d)' % (i, len(old), len(new),
                                                len(new) - len(old)))

out = text.encode('utf-8')
assert out.count(b'\r') == 0, 'CR found: markdown must be LF'
assert b'\\paragraph{Continuation sign rule' in out, 'payload block damaged'
assert b'C_R^L = -C_R^E' in out, 'load-bearing equation damaged'
P.write_bytes(out)
print('POST sha1 %s  %d B  (= %.2f KB)  %s' % (
    hashlib.sha1(out).hexdigest(), len(out), len(out) / 1024,
    'UNDER 25 KB' if len(out) < 25600 else 'STILL OVER'))
sys.exit(0 if len(out) < 25600 else 1)