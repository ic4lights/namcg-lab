"""Proposal 354 probe 3: which appendices introduce a new physical hypothesis?
Needed to choose between scoping the ch17 L808 universal to the named appendices
(appA-appD) and deleting it. Also audits appA-appD for cleanliness.
"""
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CH = os.path.join(ROOT, "chapters")
APPS = ["appA-seeley-dewitt.tex", "appB-modular.tex", "appC-integrator.tex",
        "appD-empirical.tex", "appE-rar-bridge.tex", "appF-field-equation.tex",
        "appG-sector-entropy.tex", "appI-gaia-wide.tex", "appJ-summary.tex",
        "appK-endomorphism.tex", "appL-coupling.tex", "appH-microscopic-proofs.tex"]

out = []


def emit(s=""):
    out.append(s)
    print(s)


def lines_of(name):
    with open(os.path.join(CH, name), "rb") as f:
        return f.read().decode("utf-8").split("\r\n")


emit("=== 1. every \\section title in each appendix (self-description of content) ===")
for a in APPS:
    ls = lines_of(a)
    emit("--- %s (%d lines) ---" % (a, len(ls)))
    for i, l in enumerate(ls, 1):
        if l.startswith("\\section") or l.startswith("\\chapter"):
            emit("    L%-6d %s" % (i, l.strip()[:110]))

emit()
emit("=== 2. hypothesis-like vocabulary per appendix ===")
VOCAB = [r"\\begin\{assumption\}", r"\\begin\{conjecture\}", r"\\begin\{hypothesis\}",
         r"\bconjecture\b", r"\bhypothes", r"\bpostulat", r"\bansatz\b",
         r"\bfree parameter", r"\bare free\b", r"new physical", r"\bby hand\b",
         r"phenomenological", r"not derived", r"is not implied"]
for a in APPS:
    ls = lines_of(a)
    emit("--- %s ---" % a)
    for pat in VOCAB:
        rx = re.compile(pat, re.I)
        hs = [(i, l.strip()) for i, l in enumerate(ls, 1) if rx.search(l)]
        if hs:
            emit("    [%s] %d hit(s)" % (pat, len(hs)))
            for i, l in hs[:4]:
                emit("        L%-6d %s" % (i, l[:110]))

emit()
emit("=== 3. appA-appD: any statement of a NEW physical hypothesis? (full-text scan) ===")
for a in APPS[:4]:
    ls = lines_of(a)
    emit("--- %s ---" % a)
    rx = re.compile(r"assum|conjectur|hypothes|postulat|ansatz|free param|by hand|"
                    r"phenomenolog|new physical|introduc", re.I)
    hs = [(i, l.strip()) for i, l in enumerate(ls, 1) if rx.search(l)]
    emit("    %d candidate line(s)" % len(hs))
    for i, l in hs:
        emit("        L%-6d %s" % (i, l[:118]))

emit()
emit("=== 4. appE L196-L245 and L290-L310 (how appE frames its own status) ===")
lsE = lines_of("appE-rar-bridge.tex")
for rng in [(196, 245), (290, min(312, len(lsE)))]:
    for i in range(rng[0], rng[1] + 1):
        emit("  appE L%d: %s" % (i, lsE[i - 1]))

emit()
emit("=== 5. ch17 mentions of each appendix letter A-L ===")
ls17 = lines_of("ch17-agenda.tex")
for L in "ABCDEFGHIJKL":
    pat = re.compile(r"Appendix~%s\b" % L)
    hs = [(i, l.strip()) for i, l in enumerate(ls17, 1) if pat.search(l)]
    emit("  Appendix~%s : %d hit(s) %s" % (L, len(hs), [i for i, _ in hs][:10]))

emit()
emit("=== 6. ch17 L537-L560 (start of the Problem H criterion, for context) ===")
for i in range(537, 561):
    emit("  ch17 L%d: %s" % (i, ls17[i - 1]))

with open(os.path.join(os.path.dirname(__file__), "probe3_354.out"), "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")