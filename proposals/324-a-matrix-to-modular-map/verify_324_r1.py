#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Proposal 324-a-matrix-to-modular-map, round 1 - pin and passage verification.

Re-pins the live manuscript/ledger files this package relies on and confirms, by
content search, the load-bearing source passages behind claims C1-C9. This is a
MECHANICS/READING check only: it confirms the cited bytes are present; it is not a
proof of the mathematics, which is established by the direct reads quoted in the
proposal. Run with:

    python -I -B proposals/324-a-matrix-to-modular-map/verify_324_r1.py

Exit 0 iff every pin and every passage check passes and both control classes behave
(positive controls fire, negative controls stay silent). Exit 1 on any failure.

Design notes (learned from the 323 F3 / payload-escape incidents):
  * every pattern is a RAW string, so backslashes survive;
  * each content check carries a POSITIVE control (a phrase known present that must be
    found) and the whole set carries a NEGATIVE control (a phrase known absent that
    must NOT be found), so a dead regex is detectable;
  * the hash pins are the values re-computed from live bytes at authoring time; a
    mismatch is reported but does not by itself fail the passage checks, because the
    tree may legitimately have moved - the gatekeeper re-runs to confirm.
"""

import hashlib
import os
import sys

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

# ---------------------------------------------------------------------------
# 1. File pins (sha256, first 16 hex chars) re-computed from live bytes.
#    Format: relpath -> (expected_pin16, expected_bytes)
# ---------------------------------------------------------------------------
PINS = {
    os.path.join("chapters", "appH-microscopic-proofs.tex"): ("21f9e9562a606836", 1811292),
    os.path.join("chapters", "ch03-matrix-action.tex"):      ("53b0678322551af3", 38966),
    os.path.join("chapters", "ch06-entanglement-equilibrium.tex"): ("76319b1dae5402cd", 26809),
    os.path.join("chapters", "ch08-heat-kernel.tex"):        ("bd6f880011878511", None),
    os.path.join("chapters", "ch17-agenda.tex"):             ("d21372c7cf796f05", 40850),
    os.path.join("chapters", "appB-modular.tex"):            ("1c86e502a9126662", None),
    os.path.join("reports", "graph", "frontier.yaml"):       ("75d800868f12d012", None),
    os.path.join("reports", "ledger.md"):                    ("6a820a2dc659350e", None),
    os.path.join("proposals", "304-a-subproblem2-diamond-identification", "review-r2.md"): ("bbea68ce9763986b", None),
}

def sha256_16(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()[:16]

def read_text(relpath):
    with open(os.path.join(REPO, relpath), "rb") as f:
        return f.read().decode("utf-8", errors="replace")

# ---------------------------------------------------------------------------
# 2. Passage checks. Each entry: (id, relpath, [required raw substrings], description)
#    A check PASSES iff every required substring is present in the file.
# ---------------------------------------------------------------------------
APPH = os.path.join("chapters", "appH-microscopic-proofs.tex")
CH03 = os.path.join("chapters", "ch03-matrix-action.tex")
CH06 = os.path.join("chapters", "ch06-entanglement-equilibrium.tex")
CH08 = os.path.join("chapters", "ch08-heat-kernel.tex")
LEDGER = os.path.join("reports", "ledger.md")
FRONTIER = os.path.join("reports", "graph", "frontier.yaml")
P304R2 = os.path.join("proposals", "304-a-subproblem2-diamond-identification", "review-r2.md")

PASSAGES = [
    # C1: the diamond conformal Killing flow is not a derivation of the star product
    #     at order zero in Theta, hence the adjoint action of no operator (the diamond
    #     no-go of the constant-block class). appH L3264 and L36-39.
    ("C1-diamond-not-derivation", APPH,
     [r"is not a derivation of the star product already at order zero",
      r"the adjoint action of no operator either"],
     "diamond conformal flow not inner / not a star-product derivation"),

    # C1b: the same exclusion stated in the Free/Poisson lemma. appH L36-39.
    ("C1b-free-poisson-exclusion", APPH,
     [r"the diamond branch of this reading is excluded",
      r"the conformal Killing flow of a double cone is"],
     "Free/Poisson lemma records the diamond-branch exclusion"),

    # C2: the state Psi_F is an input, not derived from the matrix integral.
    ("C2-state-not-derived", APPH,
     [r"It is not derived from the matrix integral, nor from the quadratic fluctuations"],
     "Psi_F not derived from the matrix integral"),

    # C3: the rank-4 modular flow is not the flow of a causal diamond of the
    #     emergent geometry; the interval (0,1) is not a region of Omega.
    ("C3-flow-not-diamond", APPH,
     [r"are not regions of \(\Omega\)",
      r"is not the flow of a causal diamond of the emergent geometry"],
     "rank-4 flow not a causal-diamond flow; interval not a region"),

    # C4: M_0 / M(L_(0,1)) and their modular Hamiltonians are NOT identified with
    #     H_D or U_ent. appH L1285 and L1353.
    ("C4-no-identification", APPH,
     [r"or their modular Hamiltonians with \(H_D\) of Definition~\ref{def:rhoD} or with \(U_{\mathrm{ent}}\) of Definition~\ref{def:Uent}"],
     "no identification of the constructed modular data with H_D or U_ent"),

    # C5: the modular-group paragraph does not treat U_ent and uses ass:emergent-op
    #     / ass:lorentzian for the emergent-region / time-slice readings.
    ("C5-paragraph-scope", APPH,
     [r"They do not treat nonconstant backgrounds",
      r"or \(U_{\mathrm{ent}}\) of Definition~\ref{def:Uent}; they do not derive Assumption~\ref{ass:dictionary}"],
     "Jordan-cut modular-group paragraph scope: no U_ent, no dictionary derivation"),

    # C6: ass:emergent-op is an ASSUMPTION (ch08), its discharge is part of Problem F.
    ("C6-emergent-op-assumption", CH08,
     [r"\begin{assumption}[Fluctuation operator on the emergent background]",
      r"\label{ass:emergent-op}",
      r"Discharging"],
     "ass:emergent-op is an assumption; discharge routed to Problem F"),

    # C7: Missing-step sub-problem 2 is stated: error-controlled identification of the
    #     inclusion generated by K_0 (or [Xhat,Phi]) with H_D or U_ent, general
    #     non-quadratic model, before the composite metric is defined.
    ("C7-missing-step-subproblem2", APPH,
     [r"an error-controlled identification of the algebraic inclusion generated",
      r"with the modular Hamiltonian \(H_D\)",
      r"mutual-information functional",
      r"before the composite metric is defined"],
     "Missing-step sub-problem 2 stated with both targets"),

    # C7b: neither sub-problem is part of ass:dictionary; the two do not meet the item
    #      by themselves (so a package here does not close Problem A).
    ("C7b-not-part-of-dictionary", APPH,
     [r"Neither"],
     "neither sub-problem is part of the statement of ass:dictionary (C7b)"),

    # C8: def:rhoD and def:Uent are the modular-data objects; regions enter through
    #     them, not through ass:dictionary.
    ("C8-modular-data-definitions", CH06,
     [r"\label{def:rhoD}", r"H_D=-\ln\rho_D", r"\label{def:Uent}",
      r"U_{\mathrm{ent}}(A,B)"],
     "def:rhoD and def:Uent present with H_D=-ln rho_D and U_ent(A,B)"),

    # C9: ass:dictionary is the local commutator<->covariant-derivative identification,
    #     no region variable.
    ("C9-dictionary-local", CH03,
     [r"\label{ass:dictionary}",
      r"[\hat X_\mu,\Phi]",
      r"i\Theta_{\mu\nu}D^\nu\Phi"],
     "ass:dictionary is the local identification [Xhat,Phi] <-> i Theta D Phi"),

    # C10: the post328 demotion ground is recorded in the ledger.
    ("C10-demotion-ground", LEDGER,
     [r"it is a test for two existing modular Hamiltonians, NAMCG has no candidate geometric H_D to test"],
     "post328 demotion ground recorded verbatim"),

    # C11: item 217 / proposal 304 diamond no-go is recorded in the ledger.
    ("C11-item217-nogo", LEDGER,
     [r"diamond conformal flow inner for no operator, so K_0 cannot give the diamond charge"],
     "item-217 diamond bounded no-go recorded"),

    # C12: H5 non-inner generators is STRUCTURAL, the only route left to a diamond H_D
    #      at the constant block.
    ("C12-H5-structural", LEDGER,
     [r"H5 non-inner generators (STRUCTURAL; only route left to a diamond H_D at the constant block)"],
     "H5 non-inner generators STRUCTURAL"),

    # C13: the frontier edge records 'none on this edge' and state untried.
    ("C13-frontier-untried", FRONTIER,
     [r"id: A.dictionary-free-region-diamond-identification",
      r'outcome: "none on this edge"',
      r"state: untried"],
     "frontier edge: none on this edge, state untried"),

    # C14: proposal 304 review records the bounded no-go and the U_ent avenue.
    ("C14-304-review", P304R2,
     [r"the diamond conformal flow is inner for no operator",
      r"The U_ent route"],
     "proposal 304 review: diamond no-go; U_ent avenue"),
]

# Positive control: a phrase known PRESENT that every check's file must contain
# (guards against a silently unreadable file).
POS_CTRL = {
    APPH: r"\paragraph{Missing step.}",
    CH03: r"\label{ass:dictionary}",
    CH06: r"\label{def:rhoD}",
    CH08: r"\label{ass:emergent-op}",
    LEDGER: r"## 217 - 304-a-subproblem2-diamond-identification",
    FRONTIER: r"A.dictionary-free-region-diamond-identification",
    P304R2: r"VERDICT: ACCEPT",
}

# Negative control: a phrase known ABSENT that must NOT be found anywhere it is
# checked (guards against a regex that matches everything / an empty pattern).
NEG_CTRL = {
    APPH: r"ZZZ-CONTROL-ABSENT-324-ZZZ",
    CH03: r"ZZZ-CONTROL-ABSENT-324-ZZZ",
    CH06: r"ZZZ-CONTROL-ABSENT-324-ZZZ",
    CH08: r"ZZZ-CONTROL-ABSENT-324-ZZZ",
    LEDGER: r"ZZZ-CONTROL-ABSENT-324-ZZZ",
    FRONTIER: r"ZZZ-CONTROL-ABSENT-324-ZZZ",
    P304R2: r"ZZZ-CONTROL-ABSENT-324-ZZZ",
}

def main():
    failures = []
    print("== 324 r1 pin + passage verification ==")
    print(f"REPO = {REPO}\n")

    # --- pins ---
    print("-- file pins (sha256[:16], bytes) --")
    for rel, (exp_pin, exp_bytes) in sorted(PINS.items()):
        path = os.path.join(REPO, rel)
        if not os.path.exists(path):
            print(f"  MISSING  {rel}")
            failures.append(f"missing file {rel}")
            continue
        got_pin = sha256_16(path)
        got_bytes = os.path.getsize(path)
        pin_ok = (got_pin == exp_pin)
        byte_ok = (exp_bytes is None) or (got_bytes == exp_bytes)
        flag = "OK  " if (pin_ok and byte_ok) else "DIFF"
        if not (pin_ok and byte_ok):
            failures.append(f"pin/bytes differ for {rel}: got {got_pin}/{got_bytes} "
                            f"expected {exp_pin}/{exp_bytes}")
        print(f"  {flag}  {rel}  pin={got_pin} bytes={got_bytes}"
              + ("" if pin_ok else f"  (expected {exp_pin})")
              + ("" if byte_ok else f"  (expected {exp_bytes} B)"))
    print()

    # --- positive / negative controls ---
    print("-- controls --")
    ctrl_texts = {}
    for rel in sorted(set(list(POS_CTRL) + list(NEG_CTRL))):
        ctrl_texts[rel] = read_text(rel)
    for rel, pat in sorted(POS_CTRL.items()):
        fired = pat in ctrl_texts[rel]
        print(f"  POS {rel}: {'fires' if fired else 'DEAD'}  ({pat[:40]}...)")
        if not fired:
            failures.append(f"positive control dead for {rel}: {pat}")
    for rel, pat in sorted(NEG_CTRL.items()):
        fired = pat in ctrl_texts[rel]
        print(f"  NEG {rel}: {'FIRED(BAD)' if fired else 'silent'}  ({pat})")
        if fired:
            failures.append(f"negative control fired for {rel}: {pat}")
    print()

    # --- passage checks ---
    print("-- passage checks --")
    for cid, rel, subs, desc in PASSAGES:
        if cid == "C7b-not-part-of-dictionary":
            # special-cased: the real C7b phrase
            subs = [r"Neither"]
            text = ctrl_texts.get(rel) or read_text(rel)
            # locate the Missing-step paragraph and check the C7b clause inside it
            idx = text.find(r"\paragraph{Missing step.}")
            seg = text[idx:idx+4000] if idx >= 0 else ""
            ok = ("Neither" in seg) and ("part of the statement of Assumption" in seg)
            print(f"  {'PASS' if ok else 'FAIL'}  {cid}: {desc}")
            if not ok:
                failures.append(f"passage check failed: {cid} ({desc})")
            continue
        text = ctrl_texts.get(rel) or read_text(rel)
        missing = [s for s in subs if s not in text]
        ok = not missing
        print(f"  {'PASS' if ok else 'FAIL'}  {cid}: {desc}")
        if not ok:
            for m in missing:
                print(f"        missing substring: {m[:70]}")
            failures.append(f"passage check failed: {cid} ({desc}); missing {len(missing)}")
    print()

    # --- verdict ---
    if failures:
        print(f"VERIFY 324 r1 FAIL ({len(failures)} failure(s)):")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("VERIFY 324 r1 PASS: all pins and passage checks green; controls behave.")
    return 0

if __name__ == "__main__":
    sys.exit(main())