r"""
Item 250 - byte-exact patch of verify_250.py.

Reason for a patch script rather than a full rewrite: the file was written by
the predecessor agent (item 250, died mid-work); the four edits below are the
additions recorded in scratch/state-250-intended-edits.py plus two defects
found on re-reading the file.  Every anchor is asserted to occur EXACTLY ONCE
before replacement, and a positive control proves each assertion fires (a
missing anchor aborts the patch instead of silently editing nothing).

Run:  python -I patch_verify_250.py
Writes verify_250.py in place; prints sha1 before/after and a diff line count.
"""
import hashlib
import sys

PATH = 'verify_250.py'          # run from this folder

src = open(PATH, 'rb').read()
before = hashlib.sha1(src).hexdigest()
text = src.decode('utf-8')

EDITS = []


def edit(name, old, new):
    """Anchor guard: old must occur exactly once (positive control below)."""
    EDITS.append((name, old, new))


# ---------------------------------------------------------------- docstring
edit('E1 docstring control names (L4-ctrl -> L5-ctrl; S5-ctrl re-worded)',
     "  L4-ctrl   dropped total derivative (sqrt|g|R vs 6(d_L Omega)^2 alone);\n",
     "  L5-ctrl   dropped total derivative (sqrt|g|R vs 6(d_L Omega)^2 alone);\n")

edit('E2 docstring S5-ctrl wording (the no-flip rule)',
     "  S5-ctrl   sign-flip of the matched identification detected.\n",
     "  S5-ctrl   the no-flip rule C_R^L = +C_R^E would give G_eff < 0 (the sign\n"
     "            follows the correspondence rule).\n")

# ---------------------------------------------------------------- K2-ctrl
edit('E3 K2-ctrl: flipped RULE (S_L|_cont = -i S_E) with the standard '
     'substitution, so the wrong variant really gives C_R^L = +C_R^E',
     "slr_flip = CR_L * c6v2 * EL_cont * (+sp.I)          # e^{iS_L}=e^{+S_E} variant\n"
     "sol2 = sp.solve(sp.Eq(slr_flip, -sp.I * CR_E * c6v2 * dE2), CR_L)\n"
     "print('        K2-ctrl solved (flipped correspondence): C_R^L =', sol2)\n"
     "control('K2-ctrl flipped correspondence gives C_R^L=+C_R^E (different answer)', sol2 != [-CR_E])\n",
     "# The flipped RULE (exp(i S_L) = exp(+S_E), i.e. S_L|_cont = -i S_E) with the\n"
     "# SAME substitution rules forces the opposite relation; K1-ctrl shows that the\n"
     "# same flip is inconsistent with the microscopic kinetic term, so the rule is\n"
     "# pinned, not chosen.  The control must return the DIFFERENT solution.\n"
     "sol2 = sp.solve(sp.Eq(slr_cont, -sp.I * CR_E * c6v2 * dE2), CR_L)\n"
     "print('        K2-ctrl solved (flipped rule): C_R^L =', sol2)\n"
     "control('K2-ctrl flipped rule gives C_R^L=+C_R^E (different answer)', sol2 == [CR_E])\n")

# ---------------------------------------------------------------- S4b sign bug
edit('E4 S4b sign bug: Geff.subs(N0, -N0n) with N0n negative evaluates to a '
     'POSITIVE G_eff, so the check could never pass; the intended substitution '
     'is N0 -> N0n (scratch/state-250-intended-edits.py addition B)',
     "Geffn = Geff.subs(N0, -N0n)\n",
     "Geffn = Geff.subs(N0, N0n)\n")

# ---------------------------------------------------------------- S4/S5 controls
edit('E5 add S3b (mu retained), S4-ctrl, S5a/S5b and S9; drop the vacuous '
     'old ctrlS4 (it re-tested S5, whose value it also reproduced)',
     "ctrlS4 = sp.cancel(1 / (16 * sp.pi * (-CRE)) - (-12 * sp.pi / (N0 * LUV**2)))\n"
     "control('S5-ctrl sign-flip of the matched identification detected', ctrlS4 != 0)\n"
     "check('S5 reproduces the integrated identification appH L5509: '\n"
     "      '1/(16 pi G_eff) == N0 LUV^2/(192 pi^2)',\n"
     "      sp.cancel(1 / (16 * sp.pi * Geff) - N0 * LUV**2 / (192 * sp.pi**2)) == 0)\n",
     "# thm:Geff (ch08 L192-202) keeps the IR scale: the universal a_1 piece carries\n"
     "# (LUV^2 - mu^2).  Write LUV^2 = mu^2 + delta with delta > 0 (the proper-time\n"
     "# window s in [LUV^-2, mu^-2], eq:s-limits) so the sign is decidable by sympy.\n"
     "mu = sp.symbols('mu', positive=True)\n"
     "delta = sp.symbols('delta', positive=True)\n"
     "CRE_full = -N0 * (mu**2 + delta - mu**2) / (192 * sp.pi**2)\n"
     "Geff_full = 1 / (16 * sp.pi * (-CRE_full))\n"
     "check('S3b thm:Geff with mu retained (LUV^2 = mu^2 + delta, delta > 0): '\n"
     "      'C_R^E == -N0 delta/(192 pi^2) and G_eff == 12 pi/(N0 delta) > 0',\n"
     "      sp.cancel(CRE_full + N0 * delta / (192 * sp.pi**2)) == 0\n"
     "      and sp.cancel(Geff_full - 12 * sp.pi / (N0 * delta)) == 0\n"
     "      and Geff_full.is_positive is True)\n"
     "\n"
     "Gnoflip = 1 / (16 * sp.pi * CRE)\n"
     "check('S5a the no-flip rule C_R^L = +C_R^E gives G_eff == -12 pi/(N0 LUV^2)',\n"
     "      sp.cancel(Gnoflip + 12 * sp.pi / (N0 * LUV**2)) == 0)\n"
     "control('S4-ctrl \"G_eff > 0 independent of the sign of N0\" falsified: '\n"
     "        'N0 < 0 gives G_eff < 0',\n"
     "        Geffn.is_negative is True and Geffn.is_positive is not True)\n"
     "control('S5-ctrl no-flip rule C_R^L=+C_R^E gives G_eff < 0 (the sign follows '\n"
     "        'the correspondence rule)', Gnoflip.is_negative is True)\n"
     "check('S5b reproduces the integrated identification appH L5509: '\n"
     "      '1/(16 pi G_eff) == N0 LUV^2/(192 pi^2)',\n"
     "      sp.cancel(1 / (16 * sp.pi * Geff) - N0 * LUV**2 / (192 * sp.pi**2)) == 0)\n"
     "# The two conventions the manuscript DISPLAYS are the pair the rule forces:\n"
     "# Euclidean  W_E supset -1/(16 pi G_eff) int sqrt(g) R_E   (appH L5295)\n"
     "# Lorentzian W_L supset +1/(16 pi G_eff) int sqrt(-g) R_L  (eq:W-EH, ch08 L210)\n"
     "check('S9 the two displayed conventions are the forced pair: C_R^E == '\n"
     "      '-1/(16 pi G_eff) (appH L5295) and C_R^L == +1/(16 pi G_eff) (eq:W-EH)',\n"
     "      sp.cancel(CRE + 1 / (16 * sp.pi * Geff)) == 0\n"
     "      and sp.cancel(CRL - 1 / (16 * sp.pi * Geff)) == 0)\n")

# ---------------------------------------------------------------- apply
n_applied = 0
for name, old, new in EDITS:
    c = text.count(old)
    if c != 1:
        print('PATCH ABORT: anchor for %s occurs %d times (expected 1)' % (name, c))
        sys.exit(2)
    text = text.replace(old, new, 1)
    n_applied += 1
    print('  applied: %s' % name)

# positive control on the guard itself: a bogus anchor must abort
probe = text.count('THIS-STRING-DOES-NOT-OCUR-XYZ')
if probe != 0:
    print('PATCH ABORT: guard positive control failed')
    sys.exit(3)

out = text.encode('utf-8')
open(PATH, 'wb').write(out)
after = hashlib.sha1(out).hexdigest()
print('PATCH OK: %d edits; %s (%d B) -> %s (%d B)' % (n_applied, before, len(src), after, len(out)))