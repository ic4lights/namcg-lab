# Verification script for proposal 323, ROUND 2 (A.omega-eps-admissible-regions-reading).
#
# SUPERSESSION: this file supersedes check_dictionary_regions_323.py (round 1,
# sha256 0890c850..., 6,928 B, 161 LF, no BOM), which is RETAINED UNMODIFIED as the
# round-1 artifact and is pinned in review-r1.md. Round-1 output capture:
# output_check_323r1.txt (sha256 1e8c4c27..., 1,109 B). Round-2 output capture:
# output_check_323r2.txt. Both round-1 files are left byte-identical.
#
# Two round-1 tooling defects fixed (review-r1.md, finding F3):
#   (a) The round-1 classifier tested its cutoff keyword against a +/-50-char CONTEXT
#       WINDOW, so a genuine region clause placed near any cutoff mention was swallowed
#       and reported as non-region -- a latent FALSE PASS for any future package that
#       relied on this script. Round 2 classifies on the MATCHED TOKEN, never on a
#       context window, and carries a regression control (CTRL-B) that injects a region
#       clause ADJACENT to a cutoff mention and asserts the classifier still catches it.
#   (b) The round-1 "sharpens" branch was dead code: the pattern \bsharp\b never matches
#       the word "sharpens", so the script never reported the one "sharp"-containing
#       occurrence that does occur inside the assumption. Round 2 removes that branch and
#       reports stem occurrences in a separate block, so the verb "sharpens" is named in
#       the output rather than silently dropped.
#
# Round 2 also adds the source anchors the corrected (F1) reading relies on: the (H2)
# consumption-domain clause at appH L3590 and the "slowly varying field" hypothesis at
# ch03 L365, plus the check that Missing-step sub-problem 2 does not mention smoothing.
#
# This is a scope/reading check, not a proof. The reading is established by reading the
# assumption statement in full (ch03 L361-380) and the passages where regions enter
# (def:rhoD, def:Uent, the Jordan cut, Missing-step sub-problem 2).
#
# Re-run:  python -I -B proposals/323-a-admissible-regions-reading/check_dictionary_regions_323r2.py
# Expected invariant output: REGION-CLAUSE CHECK PASS (r2), with 0 region-cut hits inside
# the ass:dictionary environment under token-based classification, the single word-boundary
# hit there being "cutoff" (the UV cutoff), the stem block naming "sharpens", and all
# controls firing (CTRL-A, CTRL-B positive; two negative controls reporting False).

import re
import sys

REPO = r"C:\Users\redgi\Projects\namcg-lab@gpu"
CH03 = REPO + r"\chapters\ch03-matrix-action.tex"
APPB = REPO + r"\chapters\ch06-entanglement-equilibrium.tex"
APPH = REPO + r"\chapters\appH-microscopic-proofs.tex"

failures = []


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return f.read()


ch03 = read(CH03)
appb = read(APPB)
apph = read(APPH)

# --- 1. Extract the ass:dictionary environment ---------------------------------------
m = re.search(r"\\begin\{assumption\}\[Infrared dictionary\].*?\\end\{assumption\}", ch03, re.S)
if m is None:
    failures.append("ass:dictionary environment not found in ch03")
    block = ""
else:
    block = m.group(0)

region_kws = [
    r"\bregion\b", r"\bregions\b", r"\bsharp\b", r"\bsmooth(ed)?\b",
    r"\bcut\b", r"\bcuts\b", r"\bcutoff\b", r"\bdiamond\b", r"\bmodular\b",
    r"\bsupport(ed)?\b", r"\blocali[sz]", r"\b1_R\b", r"\bchi_s\b", r"\bprofile\b",
    r"\bcausal\b",
]

# F3(a) fix: classification is a function of the MATCHED TOKEN only. A token that is not
# positively identified as a non-region word is classified as a region hit (fail closed),
# so an unrecognised word can never be waved through by nearby text.
NONREGION_TOKENS = {
    "sharpens": "verb 'sharpens' (kinetic-sign no-go clause), not the adjective 'sharp'",
    "cutoff": "UV cutoff of the derivative expansion (LUV), not a region cut",
    "cut-off": "UV cutoff, not a region cut",
}


def classify_text(text):
    """Return (region_hits, nonregion_hits) keyed on the MATCHED TOKEN, not context."""
    region_hits, nonregion_hits = [], []
    for kw in region_kws:
        for mm in re.finditer(kw, text, re.I):
            tok = mm.group(0)
            why = NONREGION_TOKENS.get(tok.lower())
            if why is None:
                region_hits.append((kw, tok, mm.start()))
            else:
                nonregion_hits.append((kw, tok, mm.start(), why))
    return region_hits, nonregion_hits


region_hits, nonregion_hits = classify_text(block)

print("=== ass:dictionary environment (ch03, label ass:dictionary) ===")
print("length (chars):", len(block))
print("word-boundary keyword hits inside the environment:")
if not region_hits and not nonregion_hits:
    print("  (none)")
for kw, tok, pos in region_hits:
    print(f"  REGION  {kw!r} token {tok!r} at {pos}")
for kw, tok, pos, why in nonregion_hits:
    print(f"  NONREG  {kw!r} token {tok!r} at {pos}: {why}")

# --- 2. Stem report (F3(b) fix) -------------------------------------------------------
# The word-boundary patterns above cannot see morphological variants. Report the stems
# separately so that every occurrence of a region-adjacent stem is NAMED, including the
# verb "sharpens", which \bsharp\b excludes by design.
stems = [r"shar\w*", r"smooth\w*", r"cut\w*", r"region\w*", r"diamond\w*",
         r"modular\w*", r"support\w*", r"profile\w*", r"admissib\w*", r"local\w*"]
print()
print("=== stem occurrences inside the environment (named, not swallowed) ===")
stem_words = []
for st in stems:
    for mm in re.finditer(st, block, re.I):
        stem_words.append(mm.group(0))
        print(f"  {st!r} -> {mm.group(0)!r} at {mm.start()}")
if not stem_words:
    print("  (none)")

print()
print("=== classification (token-based; region-cut hits must be 0) ===")
print("region-cut hits (must be 0):", len(region_hits))
for kw, tok, pos in region_hits:
    print(f"  UNEXPECTED {kw!r} token {tok!r}")
print("non-region keyword hits:")
for kw, tok, pos, why in nonregion_hits:
    print(f"  {kw!r} token {tok!r}: {why}")
if region_hits:
    failures.append("ass:dictionary contains a region-cut keyword hit")

# --- 3. Positive controls, run through the FULL classification pipeline ---------------
# CTRL-A: a region clause appended away from any cutoff mention.
# CTRL-B (F3(a) regression): a region clause placed ADJACENT to a cutoff mention. Round 1
#   swallowed CTRL-B (0 region hits, 4 non-region) because it classified on a +/-50-char
#   context window. Both must now be caught by the classifier itself, not merely by a
#   pattern search, so that the control exercises detection AND classification.
CTRL_A = block + r" The identification is stated for the sharp region cut \(1_R\) only."
CTRL_B = block + r" The identification holds for sharp regions only; \(\LUV\) is the cutoff."

print()
print("=== positive controls (full pipeline: detect AND classify) ===")
for name, txt in (("CTRL-A (clause away from any cutoff mention)", CTRL_A),
                  ("CTRL-B (clause ADJACENT to a cutoff mention; F3(a) regression)", CTRL_B)):
    rh, nh = classify_text(txt)
    toks = sorted({t for _, t, _ in rh})
    fires = len(rh) > 0
    print(f"  {name}: region-cut hits = {len(rh)}, tokens = {toks}, fires = {fires}")
    if not fires:
        failures.append(f"CTRL-DEAD: {name} did not fire (detector or classifier is blind)")

# --- 4. Negative controls on the region-reference detectors ---------------------------
# Teeth: if a definition stops naming its regions, its detector must report False. Every
# alternative of each pattern is renamed away -- an earlier draft of this control renamed
# only I(A:B) and still fired on U_{\mathrm{ent}}, which is why it is written generically
# over the alternative list. A detector that still fires after all its tokens are gone is
# blind to the thing it claims to detect and the section would be vacuous.
RHOD_ALTS = [r"\mathcal{A}_D", "rho_D", "H_D", "region"]
RUENT_ALTS = ["I(A:B)", "S(A)", "S(B)", r"U_{\mathrm{ent}}"]


def strip_alts(text, alts):
    for a in alts:
        text = text.replace(a, "ZZZ")
    return text


rhoD_pat = "|".join(re.escape(a) for a in RHOD_ALTS)
uEnt_pat = "|".join(re.escape(a) for a in RUENT_ALTS)

rhoD = re.search(r"\\begin\{definition\}\[Diamond state and modular Hamiltonian\].*?\\end\{definition\}", appb, re.S)
uEnt = re.search(r"\\begin\{definition\}\[Entropic potential\].*?\\end\{definition\}", appb, re.S)

print()
print("=== where the regions enter (not in ass:dictionary) ===")
if rhoD:
    rb = rhoD.group(0)
    has_region = bool(re.search(rhoD_pat, rb))
    neg = bool(re.search(rhoD_pat, strip_alts(rb, RHOD_ALTS)))
    print(f"def:rhoD (H_D) present: True | references a region D / A_D: {has_region}")
    print(f"  negative control (all {len(RHOD_ALTS)} alternatives renamed away) reports region: {neg} (must be False)")
    if not has_region:
        failures.append("def:rhoD does not reference a region")
    if neg:
        failures.append("CTRL-DEAD: def:rhoD region detector fires after every alternative is renamed away")
else:
    failures.append("def:rhoD not found")

if uEnt:
    ub = uEnt.group(0)
    has_regions = bool(re.search(uEnt_pat, ub))
    neg = bool(re.search(uEnt_pat, strip_alts(ub, RUENT_ALTS)))
    print(f"def:Uent (U_ent) present: True | references regions A,B / I(A:B): {has_regions}")
    print(f"  negative control (all {len(RUENT_ALTS)} alternatives renamed away) reports regions: {neg} (must be False)")
    if not has_regions:
        failures.append("def:Uent does not reference regions")
    if neg:
        failures.append("CTRL-DEAD: def:Uent region detector fires after every alternative is renamed away")
else:
    failures.append("def:Uent not found")

# --- 5. Missing-step sub-problem 2: names H_D and U_ent, excludes nothing -------------
ms = re.search(r"\\paragraph\{Missing step.\}(.*?)\\paragraph\{Supply verdicts", apph, re.S)
if ms:
    msb = ms.group(1)
    names_HD = "H_D" in msb
    names_Uent = "U_{\\mathrm{ent}}" in msb or "U_\\mathrm{ent}" in msb
    names_exclusion = bool(re.search(r"exclu\w*\s+\w*\s*smooth|smooth\w*\s+region\w*\s+exclu", msb, re.I))
    mentions_smooth = bool(re.search(r"smooth\w*", msb, re.I))
    print()
    print("=== Missing-step sub-problem 2 (route (b), Presentation-A chains) ===")
    print("Missing-step sub-problem 2 present: True")
    print(f"  names H_D: {names_HD} | names U_ent: {names_Uent}")
    print(f"  states an exclusion of smoothed regions: {names_exclusion} (expected False)")
    print("  mentions any 'smooth*' word:", mentions_smooth, "(expected False; the corrected")
    print("    reading names sub-problem 2 as the nearest open target the sources name, and")
    print("    records that it does not itself raise smoothing -- review-r1 F1)")
    if not (names_HD and names_Uent):
        failures.append("Missing step does not name H_D and U_ent")
    if names_exclusion:
        failures.append("Missing step unexpectedly excludes smoothed regions")
    if mentions_smooth:
        failures.append("Missing step unexpectedly mentions smoothing; the corrected reading's")
        failures.append("  clause 'which itself does not mention smoothing' would be false")
else:
    failures.append("Missing step paragraph not found")

# --- 6. Source anchors of the corrected (F1) reading ----------------------------------
# (i) ch03: the assumption's only class-restricting hypothesis is the slowly varying field.
slow_ch03 = "slowly varying field" in block
# (ii) appH: hypothesis (H2) of the Missing-step supply verdicts records the dictionary's
#      consumption domain as the slowly varying matrix-valued field class.
H2_FRAG = ("product-level consumption of the dictionary on the slowly varying matrix-valued "
           "field class of Equations~\\eqref{eq:Smicro} and~\\eqref{eq:gauge-eom}")
h2_present = H2_FRAG in apph
print()
print("=== source anchors of the corrected reading (F1) ===")
print(f"  ch03: 'slowly varying field' inside ass:dictionary: {slow_ch03} (expected True)")
print(f"  appH: (H2) consumption-domain clause present verbatim: {h2_present} (expected True)")
if not slow_ch03:
    failures.append("ch03 'slowly varying field' not found inside ass:dictionary")
if not h2_present:
    failures.append("appH (H2) consumption-domain clause not found; the corrected reading's")
    failures.append("  anchor at appH L3590 would be unsourced")

# --- Verdict ---------------------------------------------------------------------------
print()
if failures:
    print("REGION-CLAUSE CHECK FAIL (r2)")
    for f in failures:
        print("  -", f)
    sys.exit(1)
print("REGION-CLAUSE CHECK PASS (r2)")
print("Reading established: the syntax of ass:dictionary contains no region variable and no")
print("region cut, so 'which regions it consumes' has no answer in its syntax. Its only")
print("class-restricting hypothesis is the slowly varying field (ch03 L365), and the")
print("manuscript indexes consumption of the dictionary by that class (appH L3590, (H2)).")
print("Regions enter through def:rhoD / eq:HD-boost, def:Uent and the Jordan cut; whether a")
print("region-restricted configuration, sharp or smoothed, lies in the slowly varying field")
print("class is NOT decided by the assumption and is not examined here. The nearest open")
print("target the sources name is Missing-step sub-problem 2, which does not mention")
print("smoothing. Nothing is closed; Problem A stays OPEN / CRITICAL PATH / PROGRAMME")
print("CONDITIONAL.")
sys.exit(0)