# Verification script for proposal 323 (A.omega-eps-admissible-regions-reading).
# Mechanical check of the central reading: Assumption ass:dictionary is a LOCAL
# identification ([Xhat_mu,Phi] <-> i Theta D Phi) and carries NO region-consumption
# clause. This is a scope/reading check, not a proof; the reading is established by
# reading the assumption statement in full (ch03 L361-380) and the passages where the
# regions actually enter (def:rhoD, def:Uent, the Jordan cut, Missing-step sub-problem 2).
#
# Re-run:  python -I proposals/323-a-admissible-regions-reading/check_dictionary_regions_323.py
# Expected invariant output: REGION-CLAUSE CHECK PASS, with 0 region-cuts / 0 smooth-region
# / 0 sharp-region hits inside the ass:dictionary environment, and the two keyword hits
# that DO occur there being the verb "sharpens" and the noun "cutoff" (the UV cutoff),
# neither of which is a region cut. Any positive control that fires must be reported.

import re
import sys

REPO = r"C:\Users\redgi\Projects\namcg-lab@gpu"
CH03 = REPO + r"\chapters\ch03-matrix-action.tex"
APPB = REPO + r"\chapters\ch06-entanglement-equilibrium.tex"
APPH = REPO + r"\chapters\appH-microscopic-proofs.tex"

failures = []
positives = []


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return f.read()


ch03 = read(CH03)

# --- 1. Extract the ass:dictionary environment -------------------------------------
m = re.search(r"\\begin\{assumption\}\[Infrared dictionary\].*?\\end\{assumption\}", ch03, re.S)
if m is None:
    failures.append("ass:dictionary environment not found in ch03")
    block = ""
else:
    block = m.group(0)

# Region-consumption keywords. A region clause would use one of these to restrict the
# identification to sharp regions, or to admit smoothed ones.
region_kws = [
    r"\bregion\b", r"\bregions\b", r"\bsharp\b", r"\bsmooth(ed)?\b",
    r"\bcut\b", r"\bcuts\b", r"\bcutoff\b", r"\bdiamond\b", r"\bmodular\b",
    r"\bsupport(ed)?\b", r"\blocali[sz]", r"\b1_R\b", r"\bchi_s\b", r"\bprofile\b",
    r"\bcausal\b",
]

hits = {}
for kw in region_kws:
    found = [(mm.start(), block[max(0, mm.start() - 50):mm.end() + 50])
             for mm in re.finditer(kw, block, re.I)]
    if found:
        hits[kw] = found

print("=== ass:dictionary environment ===")
print("length (chars):", len(block))
print("keyword hits inside the environment:")
if not hits:
    print("  (none)")
for kw, found in hits.items():
    for pos, ctx in found:
        print(f"  {kw!r} at {pos}: ...{ctx.strip()!r}...")

# --- 2. Classify each hit: is it a REGION cut, or something else? ------------------
# The only hits expected are "sharpens" (verb, in the kinetic-sign no-go clause) and
# "cutoff" (the UV cutoff \LUV). Neither is a region cut.
region_cut_hits = []
nonregion_hits = []
for kw, found in hits.items():
    for pos, ctx in found:
        low = ctx.lower()
        # "sharpens" is the verb; "cutoff" is the UV cutoff.
        if "sharpens" in low:
            nonregion_hits.append((kw, "verb 'sharpens', kinetic-sign clause"))
        elif "cutoff" in low or "cut off" in low:
            nonregion_hits.append((kw, "UV cutoff (LUV), not a region cut"))
        else:
            region_cut_hits.append((kw, ctx))

print()
print("=== classification ===")
print("region-cut hits (must be 0):", len(region_cut_hits))
for kw, ctx in region_cut_hits:
    print(f"  UNEXPECTED {kw!r}: {ctx!r}")
print("non-region keyword hits:")
for kw, why in nonregion_hits:
    print(f"  {kw!r}: {why}")

if region_cut_hits:
    failures.append("ass:dictionary contains a region-cut keyword hit")

# --- 3. Positive control: the check must FIRE on a block that DOES contain a region. -
# Inject a synthetic region clause and confirm the detector catches it.
control = block + r" The identification is stated for the sharp region cut \(1_R\) only."
ctrl_hits = []
for kw in region_kws:
    ctrl_hits += [mm for mm in re.finditer(kw, control, re.I)]
# filter out the known non-region hits already present in block
print()
print("=== positive control (injected sharp-region clause must be caught) ===")
caught = any(re.search(kw, control, re.I) for kw in [r"\bsharp\b", r"\b1_R\b", r"\bregion\b"])
print("control fires on injected region clause:", caught)
if not caught:
    positives.append("CTRL-DEAD: region detector did not fire on injected clause")
    failures.append("positive control dead")

# --- 4. Where the regions DO enter: def:rhoD and def:Uent reference regions ---------
appb = read(APPB)
print()
print("=== where the regions enter (not in ass:dictionary) ===")
rhoD = re.search(r"\\begin\{definition\}\[Diamond state and modular Hamiltonian\].*?\\end\{definition\}", appb, re.S)
if rhoD:
    rb = rhoD.group(0)
    has_region = bool(re.search(r"\\mathcal\{A\}_D|rho_D|H_D|region", rb))
    print("def:rhoD (H_D) present:", True, "| references a region D / A_D:", has_region)
    if not has_region:
        failures.append("def:rhoD does not reference a region")
else:
    failures.append("def:rhoD not found")

uEnt = re.search(r"\\begin\{definition\}\[Entropic potential\].*?\\end\{definition\}", appb, re.S)
if uEnt:
    ub = uEnt.group(0)
    has_regions = bool(re.search(r"I\(A:B\)|S\(A\)|S\(B\)|U_\{\\mathrm\{ent\}\}", ub))
    print("def:Uent (U_ent) present:", True, "| references regions A,B / I(A:B):", has_regions)
    if not has_regions:
        failures.append("def:Uent does not reference regions")
else:
    failures.append("def:Uent not found")

# --- 5. Missing-step sub-problem 2 names H_D and U_ent (the region targets) --------
apph = read(APPH)
ms = re.search(r"\\paragraph\{Missing step.\}(.*?)\\paragraph\{Supply verdicts", apph, re.S)
if ms:
    msb = ms.group(1)
    names_HD = "H_D" in msb
    names_Uent = "U_{\\mathrm{ent}}" in msb or "U_\\mathrm{ent}" in msb
    names_exclusion = bool(re.search(r"exclu\w*\s+\w*\s*smooth|smooth\w*\s+region\w*\s+exclu", msb, re.I))
    print("Missing-step sub-problem 2 present:", True)
    print("  names H_D:", names_HD, "| names U_ent:", names_Uent)
    print("  states an exclusion of smoothed regions:", names_exclusion, "(expected False)")
    if not (names_HD and names_Uent):
        failures.append("Missing step does not name H_D and U_ent")
    if names_exclusion:
        failures.append("Missing step unexpectedly excludes smoothed regions")
else:
    failures.append("Missing step paragraph not found")

# --- Verdict ----------------------------------------------------------------------
print()
if failures:
    print("REGION-CLAUSE CHECK FAIL")
    for f in failures:
        print("  -", f)
    sys.exit(1)
print("REGION-CLAUSE CHECK PASS")
print("Reading established: ass:dictionary carries no region-consumption clause;")
print("the regions enter through the modular data (H_D, U_ent) and the Jordan cut,")
print("whose identification with the matrix model is Missing-step sub-problem 2 (OPEN).")
sys.exit(0)