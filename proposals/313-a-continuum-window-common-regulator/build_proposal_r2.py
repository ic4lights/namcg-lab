"""Package 313 r2: derive proposal-r2.md from proposal-r1.md by exactly-once edits (review-r1 F1-F6) and embed
payload_src_r2.tex in place of the r1 latex block. Writes only proposal-r2.md in this folder.
Run from this folder."""
s = open('proposal-r1.md', encoding='utf-8').read()
src1 = open('payload_src_r1.tex', encoding='utf-8').read()
src2 = open('payload_src_r2.tex', encoding='utf-8').read()


def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:70])
    s = s.replace(old, new)


rep('# Proposal 313-a-continuum-window-common-regulator, round 1', '# Proposal 313-a-continuum-window-common-regulator, round 2')
resp = '''Proposed ordinal 224. Problem A, route (b), sub-problem 2. This is item 223's open avenue (1).

## Response to review-r1

review-r1 was ACCEPT WITH REQUIRED REVISIONS, at the wording level. Each finding is handled below. The mathematics is unchanged: `verify_313.py` (same hash, b73b362a...) was re-run, and both outputs are byte-identical to round 1.

| Finding | Action | Where |
|---|---|---|
| **F1 (major).** w&#7522; was missing before the plane-wave display | Applied verbatim: "...per unit volume of the symbols, `\\(w_i\\) times`". The species sum in the next sentence is now the weighted sum (vector 10, ghost -2, spinor -8 at 1/t^2; vector -4, spinor +4 at J), and that sum vanishes. Proposal Tier 1 item 3 is corrected to match. | payload; Result |
| **F2 (minor).** theta is signed, so densities need absolute values | Applied verbatim: `\\(d_i/(4t^2|\\theta_1\\theta_2|)\\)` and `\\(1/(4\\pi^2|\\theta_1\\theta_2|)\\)`. The same fix is made in Result item 1, section 2 (HS measure, states per volume) and the claim table. | payload; proposal |
| **F3 (minor).** Trace class applies to the operator, not to its trace; the weights should be explicit | Applied verbatim: "`\\(\\mathrm e^{-tH_i}\\)` is not trace class: per unit volume of the symbols its trace is ..., and the sum of these traces with the weights `\\(w_i\\)` vanishes ...". | payload; Result |
| **F4 (minor).** The t-integral identification is formal | Applied verbatim: "give formally, since these integrals diverge separately at small `\\(t\\)`, the traces ...". The same qualifier is added to Result item 2 and the claim table. | payload; proposal |
| **F5 (minor).** "Two-point part" overstated | Applied verbatim: "...the reflection positivity of the two-point function of the transverse components, and not that of the measure;". Tier 2 and the claim table are reworded to match. | payload; proposal |
| **F6 (minor, proposal only).** The S3d teeth were mis-described | Corrected under Teeth: (6, Weyl s=4) has c0 = 2 and c2 = -1.5, so it is not count-balanced; (4, Dirac) has c0 = 0 and c2 = -1.5, so it is count-balanced but not c2-balanced. Both teeth stay valid. No manuscript change. | Verification scripts |
| **F7 (informational).** | No action. The O1/O2 cost against appH 9100 remains the author's decision on package 311. The payload keeps "the content is supplied, not derived". | - |

The four snippets are applied by `build_payload_src_r2.py`, which asserts that each old sentence occurs exactly once in `payload_src_r1.tex`. r1 files are not modified. The r1 -> r2 payload source changes by +160 B (8161 -> 8321) and INS by +160 B (8204 -> 8364). The CRLF count is unchanged at 43, since no sentence was added or removed.
'''
resp = resp.replace('w&#7522;', 'wᵢ')
rep("Proposed ordinal 224. Problem A, route (b), sub-problem 2. This is item 223's open avenue (1).\n", resp)
rep("The background term itself is not trace class, but per unit volume of the symbols it equals dᵢ/(16π²t²θ₁²θ₂²), which is dᵢ/(4t²θ₁θ₂) per state of 𝓗 (the density of states is 1/(4π²θ₁θ₂)). The species sum of these terms is zero because c₀ = 0.",
    "The background operator e^{−tHᵢ} itself is not trace class, but per unit volume of the symbols its trace is dᵢ/(16π²t²θ₁²θ₂²), which is dᵢ/(4t²|θ₁θ₂|) per state of 𝓗 (the density of states is 1/(4π²|θ₁θ₂|)). The sum of these traces with the weights wᵢ is zero because c₀ = 0.")
rep("Integrating against −½e^{−tς} dt/t gives item 223's ½c₀T₁ − 2c₂T₂.",
    "Integrating against −½e^{−tς} dt/t over t > 0 gives item 223's ½c₀T₁ − 2c₂T₂. This step is formal, because τ₁ and τ₂ taken separately have divergent t-integrals at small t (T₁ quadratically, T₂ logarithmically).")
rep("The species-i contribution to δ²Γ, per unit symbol volume, is\n", "The species-i contribution to δ²Γ, per unit symbol volume, is wᵢ times\n")
rep("- At (10, 16) the summed integrand is identically zero, at ς = 0 as well.",
    "- At (10, 16) the wᵢ-weighted summed integrand is identically zero, at ς = 0 as well.")
rep("- What this gives for item 217's input (i) beyond the Gaussian order, in this class and at one loop, is its **two-point part for the transverse components**.",
    "- What this gives for item 217's input (i) beyond the Gaussian order, in this class and at one loop, is **the reflection positivity of the two-point function of the transverse components**. It is not positivity of the measure, and it is not a reconstruction.")
rep("On HS(𝓗) ≅ L²(ℝ⁴, d⁴x/(4π²θ₁θ₂)):", "On HS(𝓗) ≅ L²(ℝ⁴, d⁴x/(4π²|θ₁θ₂|)):")
rep("On that volume 𝓗 has V/(4π²θ₁θ₂) states.", "On that volume 𝓗 has V/(4π²|θ₁θ₂|) states.")
rep("which is 1/(4t²θ₁θ₂) per state (sympy S1e).", "which is 1/(4t²|θ₁θ₂|) per state (sympy S1e, evaluated at θ > 0).")
rep("| Per-unit-volume density dᵢ/(16π²t²θ₁²θ₂²) and 1/(4π²θ₁θ₂) states per volume | established |",
    "| Per-unit-volume trace dᵢ/(16π²t²θ₁²θ₂²) of e^{−tHᵢ} and 1/(4π²\\|θ₁θ₂\\|) states per volume | established |")
rep("| Per-t identity δ²ΣwTr e^{−tH} = c₀τ₁ + 4c₂τ₂, with item 223's T₁ and T₂ as Laplace images | established |",
    "| Per-t identity δ²ΣwTr e^{−tH} = c₀τ₁ + 4c₂τ₂ | established |\n| Identification of the t-integrals of τ₁ and τ₂ with item 223's T₁ and T₂ | formal (separately divergent at small t) |")
rep("| Two-point part of item 217's input (i) at one loop | conditional |",
    "| Reflection positivity of the transverse two-point function, as the one-loop part of item 217's input (i); not measure positivity | conditional |")
assert s.count(src1.rstrip('\n')) == 1
s = s.replace(src1.rstrip('\n'), src2.rstrip('\n'))
rep("- `make_payload_r1.py`, with output in `make_payload_r1.out`. It is the generator: PRE pin, anchor and item-223 adjacency asserts, kit guards, package guards and POST.\n- `cert_r1.out` is the out-of-repo compile certificate.\n- `payload_src_r1.tex` is the payload source (LF). `appH-spliced-r1.tex` is the spliced appH.",
    "- Round-2 re-runs: `verify_313_r2.out` and `verify_313_offdef_r2.out`, each byte-identical to its r1 output.\n"
    "- `build_payload_src_r2.py` applies the four review-r1 snippets to `payload_src_r1.tex`, each old sentence exactly once, and writes `payload_src_r2.tex` (LF).\n"
    "- `make_payload_r2.py` (a new file; r1 is unmodified), with output in `make_payload_r2.out`. It is the generator: PRE pin, anchor and item-223 adjacency asserts, kit guards, escape survival, package guards (17 status lines unchanged) and the r2 wording guard, with 5 controls including one that must fire on the r1 payload. It writes `appH-spliced-r2.tex` and POST.\n"
    "- `cert_r2.out` is the out-of-repo compile certificate.\n"
    "- `build_proposal_r2.py` derives this document from proposal-r1.md by exactly-once edits.\n"
    "- The r1 artefacts (`make_payload_r1.*`, `payload_src_r1.tex`, `appH-spliced-r1.tex`, `cert_r1.out`) are kept unchanged for audit.")
a = s.index("python proposals/313-a-continuum-window-common-regulator/make_payload_r1.py")
b = s.index("```", a)
newpack = '''python proposals/313-a-continuum-window-common-regulator/build_payload_src_r2.py
  -> r1 sha1 dbd1161b430e2ffc46501e0649111d7126c985c5 8161 B
     r2 sha1 5c2e3ed18dca5183f3ced6e102bbf6ebe9f10f08 8321 B, 4 replacements each exactly once
python proposals/313-a-continuum-window-common-regulator/make_payload_r2.py
  -> payload guards: CLEAN; 34 CTRL-FIRED (23 kit + 6 package + 5 r2-wording); escape survival OK (161 backslash commands)
     GUARD status=True crlf=True noeps=True nolabel=True closer=True accounting=True slice=True
     status lines unchanged: 17; GUARD r2-wording=True (required 5, forbidden 4)
     CTRL-FIRED r2-missing-wi / r2-unsigned-density / r2-vague-two-point / r2-formally / r2-on-r1-payload
     PRE   sha1 8869d13d2e836d4040e0dabbedf4f9289af40ea5  1769625 B
     INS   sha1 573e05aa630046956672c41dcc2035c78bbb85b3  8364 B  CRLF=43
     POST  sha1 030cad22f36e441ad83d24351421df3898d5085e  1777989 B
     anchor PRE line 3327, POST line 3370; payload POST lines 3327-3369; refs ['ass:dictionary']; cites ['IKKT1997']; GENERATOR OK
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/313-a-continuum-window-common-regulator/appH-spliced-r2.tex --probe "common proper-time cut-off" --probe "and not that of the measure" --probe "diverge separately at small"
  -> 030cad22f36e441ad83d24351421df3898d5085e chapters/appH-microscopic-proofs.tex (1777989 B)
     rc=[0, 0, 0, 0]; undefined citations 0, undefined references 0, multiply defined 0; bibtex Warning-- 0
     Overfull hbox: total 0, > 2.0pt 0, max 0.000pt; 702 pages; probes 1/1/1
     git diff --check rc=0, control FIRED; CERT PASS
'''
s = s[:a] + newpack + s[b:]
rep("- S3d (×6): count-balanced and Dirac contents give a nonzero per-t sum that equals c₀τ₁ + 4c₂τ₂.",
    "- S3d (×6): two unbalanced contents, each at t = 0.05, 0.4 and 2.3, give a nonzero per-t sum equal to c₀τ₁ + 4c₂τ₂. These are (D = 6, Weyl s = 4), with c₀ = 2 and c₂ = −1.5, which is not count-balanced, and (D = 4, Dirac), with c₀ = 0 and c₂ = −1.5, which is count-balanced but not c₂-balanced. (Round 1 called both count-balanced; corrected per review-r1 F6.)")
rep("File hashes: `verify_313.py` b73b362a908d2110ea5c03b201ab5f20be75387e; `make_payload_r1.py` fd10d585ec068a931c6af09b44419c222c05cb45; `payload_src_r1.tex` dbd1161b430e2ffc46501e0649111d7126c985c5.",
    "File hashes: `verify_313.py` b73b362a908d2110ea5c03b201ab5f20be75387e (unchanged); `make_payload_r2.py` ddfc9dc95bdfeb6ffc61728afdb1635bae5368ec; `build_payload_src_r2.py` 44347a402a9dc0c6339ae0dcfed305295b876f74; `payload_src_r2.tex` 5c2e3ed18dca5183f3ced6e102bbf6ebe9f10f08; `appH-spliced-r2.tex` 030cad22f36e441ad83d24351421df3898d5085e. r1 files are unchanged: `make_payload_r1.py` fd10d585ec068a931c6af09b44419c222c05cb45, `payload_src_r1.tex` dbd1161b430e2ffc46501e0649111d7126c985c5.")
rep("7. **No PRIOR-CLAIM-ERROR.**",
    "7. **No PRIOR-CLAIM-ERROR.**")
s = s.rstrip('\n') + '\n'
rep("## Milestone assessment",
    "8. **Round 2: the gatekeeper's snippets are applied verbatim, with no rewording.** The F1–F5 fixes only narrow the text or make it precise, and the mathematics is unchanged. The cert probes are switched to rendered phrases that are new in r2, because probes match PDF text and not TeX source (a first attempt with a source-string probe returned 0 and CERT FAIL; this was not a payload defect, and the rerun passed with all three probes at 1).\n\n## Milestone assessment")
rep("- Do not let the paragraph be read as deriving the content, the reconstruction beyond the two-point function, or ass:dictionary.",
    "- Round 2: check that payload_src_r2.tex differs from r1 by exactly the four review-r1 snippets (`build_payload_src_r2.py` asserts each exactly once; `diff payload_src_r1.tex payload_src_r2.tex` shows 4 changed lines).\n"
    "- Do not let the paragraph be read as deriving the content, positivity of the interacting measure, the reconstruction beyond the transverse two-point function, or ass:dictionary.")
open('proposal-r2.md', 'w', encoding='utf-8', newline='\n').write(s)
print('proposal-r2.md written, %d chars' % len(s))
