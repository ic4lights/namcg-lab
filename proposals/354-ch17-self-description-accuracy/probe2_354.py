"""Proposal 354 probe 2: does the correction reach outside chapters/ ?
Checks every compiled-book file for the two defective passages and for any
mirror of them; also scans reports/ledger.md and MILESTONE.md for prior rulings.
"""
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
out = []


def emit(s=""):
    out.append(s)
    print(s)


def rd(rel):
    p = os.path.join(ROOT, rel.replace("/", os.sep))
    with open(p, "rb") as f:
        return f.read().decode("utf-8", errors="replace")


# ---- 1. the compiled-book file list, straight from the book source
book = rd("namcg-book7.tex")
inc = re.findall(r"\\(?:input|include)\{([^}]+)\}", book)
emit("=== compiled-book \\\\input/\\\\include list (%d entries) ===" % len(inc))
for x in inc:
    emit("  " + x)

emit()
emit("=== 2. search EVERY compiled-book file for the two defective strings ===")
needles = {
    "F-24 clause": ["both appear in this manuscript", "c_\\star=1"],
    "F-13 clause": ["None of the appendices", "Bridge to the appendices",
                    "introduces a new physical hypothesis"],
}
for label, pats in needles.items():
    emit("--- %s ---" % label)
    for rel in inc:
        rel = rel + ".tex" if not rel.endswith(".tex") else rel
        if not os.path.exists(os.path.join(ROOT, rel.replace("/", os.sep))):
            emit("  MISSING FILE %s" % rel)
            continue
        t = rd(rel)
        for i, l in enumerate(t.split("\n"), 1):
            for p in pats:
                if p in l:
                    emit("  %-34s L%-5d [%s] %s" % (rel, i, p, l.strip()[:100]))
                    break

emit()
emit("=== 3. is c_star or ass:sqrt-mod mentioned in frontmatter/ or figs/ ? ===")
for d in ["frontmatter", "figs"]:
    for fn in sorted(os.listdir(os.path.join(ROOT, d))):
        p = os.path.join(ROOT, d, fn)
        if not os.path.isfile(p):
            continue
        t = rd(os.path.join(d, fn).replace("\\", "/"))
        for i, l in enumerate(t.split("\n"), 1):
            if "c_\\star" in l or "sqrt-mod" in l or "order-one constant" in l:
                emit("  %s/%s L%d: %s" % (d, fn, i, l.strip()[:110]))
emit("  (no lines above means none)")

emit()
emit("=== 4. MILESTONE.md : M3 definition ===")
m = rd("MILESTONE.md")
ml = m.split("\n")
for i, l in enumerate(ml, 1):
    if re.search(r"\bM3\b", l):
        lo = max(0, i - 3)
        hi = min(len(ml), i + 6)
        for j in range(lo, hi):
            emit("  M3 L%d: %s" % (j + 1, ml[j][:130]))
        emit("  ---")

emit()
emit("=== 5. reports/ledger.md : prior rulings mentioning these findings ===")
lg = rd("reports/ledger.md")
ll = lg.split("\n")
emit("  ledger total lines: %d" % len(ll))
pats = ["F-24", "F-13", "c_\\star", "sqrt-mod", "None of the appendices",
        "354", "self-description"]
for pat in pats:
    hits = [i for i, l in enumerate(ll, 1) if pat in l]
    emit("  %-24s -> %d hit(s) %s" % (pat, len(hits), hits[:14]))
    for i in hits[:8]:
        emit("      L%d: %s" % (i, ll[i - 1].strip()[:150]))

emit()
emit("=== 6. ledger tail (last 40 lines) ===")
for i in range(max(0, len(ll) - 40), len(ll)):
    emit("  L%d: %s" % (i + 1, ll[i][:150]))

with open(os.path.join(os.path.dirname(__file__), "probe2_354.out"), "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")