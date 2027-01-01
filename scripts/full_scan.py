#!/usr/bin/env python3
"""Protocol-3(a) full-scan mechanism: make "every file was read" CHECKABLE.

The standing debt
-----------------
CLAUDE.md source-reading protocol 3 requires a full scan of every current
chapters/**/*.tex for (a) the gatekeeper on every 5th integrated item, (b) before a
milestone verdict, (c) any proposal changing a definition, assumption, scope statement
or status passage, and (d) when the digest is stale or dirty-chapters is yes.
Protocol 4 then says: "Never claim a full scan unless every file in the current
manifest was read."

The frontier has carried this as UNDISCHARGED since ordinal 238 with
`blocked_by: AUTHOR decision on a scan mechanism ... the literal 3(a) scan may have no
mechanism available under the current context limits`, and 538 references to "3(a)"
and 62 UNDISCHARGED records in reports/graph/frontier.yaml. The stated reason is
correct and is not an author decision at all: the manifest is 30 files and 2.31 MB,
and appH alone is 1.87 MB, so no context holds it. A rule that cannot be satisfied
gets re-recorded as debt on every pass instead of being executed.

What this script does
---------------------
It does NOT read for mathematical sense; it cannot, and claiming otherwise would be
the exact failure protocol 4 forbids. It does two things a human or agent cannot do
reliably by hand:

1. EXHAUSTIVE MECHANICAL PASS. Every file in the manifest, with bytes/sha1/lines/EOL/
   BOM; every \\label defined and used, with undefined and duplicate labels; every
   citation key against bib/; a census with line numbers of every status token,
   closure phrase, definition/assumption environment and scope statement; exact
   duplicate-line detection.

2. A CHUNK PLAN that makes coverage falsifiable. Every file is split into
   fixed-line chunks with byte ranges and per-chunk sha1. `--emit-coverage` writes a
   template; an agent fills in the chunk IDs it actually read; `--verify-coverage`
   asserts the union equals the plan. A scan claim then either covers every chunk or
   it provably does not, instead of resting on an assertion.

Usage
-----
  python scripts/full_scan.py                     # scan, write scratch/full-scan-<ts>.md
  python scripts/full_scan.py --json              # also write the machine-readable plan
  python scripts/full_scan.py --emit-coverage     # write an unfilled coverage template
  python scripts/full_scan.py --verify-coverage F # assert F covers the whole manifest
  python scripts/full_scan.py --selftest          # positive controls on temp fixtures
  python scripts/full_scan.py --chunk-lines 400

Exit codes: 0 ok; 1 integrity failure (undefined/duplicate label, missing file);
2 bad environment; 3 coverage incomplete.
"""
import argparse
import hashlib
import json
import os
import re
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(errors="backslashreplace")

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT   # overridable so --selftest can scan a temp fixture outside the repo
CHAP = ROOT / "chapters"
BIB = ROOT / "bib"
SCRATCH = ROOT / "scratch"

# Status and scope tokens that a full scan exists to catch drifting.
STATUS_TOKENS = [
    "Status:", "Priority:", "Completion:",
    "PROGRAMME CONDITIONAL", "CRITICAL PATH", "matrix-derived",
    "critical path", "OPEN.", "CLOSED",
]
CLOSURE_TOKENS = [
    "is now derived", "has been derived", "is proved", "is proven", "is solved",
    "is closed", "we have derived", "now follows", "is established", "is complete",
]
ENVIRON_RE = re.compile(r"\\begin\{(definition|assumption|theorem|lemma|proposition|corollary)\}")
LABEL_RE = re.compile(r"\\label\{([^}]*)\}")
REF_RE = re.compile(r"\\(?:ref|eqref|pageref|autoref|Cref)\{([^}]*)\}")
CITE_RE = re.compile(r"\\(?:cite|citep|citet|citeauthor|citeyear|nocite)\{([^}]*)\}")
BIBKEY_RE = re.compile(r"@\w+\{([^,\s]+),")


def sha1b(b):
    return hashlib.sha1(b).hexdigest()


def read_file(p):
    raw = p.read_bytes()
    crlf = raw.count(b"\r\n")
    lone = raw.count(b"\n") - crlf
    text = raw.decode("utf-8", "replace")
    return {
        "path": p.relative_to(BASE).as_posix(),
        "bytes": len(raw),
        "sha1": sha1b(raw),
        "lines": text.count("\n"),
        "crlf": crlf,
        "lone_lf": lone,
        "bom": raw[:3] == b"\xef\xbb\xbf",
        "mixed_eol": bool(crlf and lone),
        "text": text,
    }


def chunk(text, n):
    """Split into fixed-line chunks; return (start_line, end_line, byte_start, byte_end, sha1)."""
    lines = text.split("\n")
    out = []
    off = 0
    enc = text.encode("utf-8")
    for i in range(0, len(lines), n):
        part = lines[i:i + n]
        s = "\n".join(part)
        b = s.encode("utf-8")
        out.append({
            "first_line": i + 1,
            "last_line": i + len(part),
            "byte_start": off,
            "byte_end": off + len(b),
            "sha1": sha1b(b),
            "lines": len(part),
        })
        off += len(b) + 1  # the newline joining to the next chunk
    return out


def bib_keys():
    keys = set()
    if not BIB.is_dir():
        return keys
    for p in sorted(BIB.rglob("*.bib")):
        keys |= set(BIBKEY_RE.findall(p.read_text(encoding="utf-8", errors="replace")))
    return keys


def scan(chunk_lines):
    files = sorted(CHAP.rglob("*.tex"), key=lambda p: p.as_posix())
    bibk = bib_keys()
    per = []
    labels_def = {}
    labels_use = {}
    cites = {}
    dup_lines = {}
    token_census = {}
    env_counts = {}

    for p in files:
        f = read_file(p)
        text = f.pop("text")
        f["chunks"] = chunk(text, chunk_lines)
        f["chunk_count"] = len(f["chunks"])
        per.append(f)

        for m in LABEL_RE.finditer(text):
            labels_def.setdefault(m.group(1), []).append(
                "%s:%d" % (f["path"], text.count("\n", 0, m.start()) + 1))
        for m in REF_RE.finditer(text):
            for k in m.group(1).split(","):
                k = k.strip()
                if k:
                    labels_use.setdefault(k, []).append(
                        "%s:%d" % (f["path"], text.count("\n", 0, m.start()) + 1))
        for m in CITE_RE.finditer(text):
            for k in m.group(1).split(","):
                k = k.strip()
                if k:
                    cites.setdefault(k, []).append(
                        "%s:%d" % (f["path"], text.count("\n", 0, m.start()) + 1))

        # Exact duplicate non-trivial lines (>= 40 chars, not pure markup)
        seen = {}
        for i, ln in enumerate(text.split("\n")):
            s = ln.strip()
            if len(s) >= 40:
                seen.setdefault(s, []).append(i + 1)
        d = {s: v for s, v in seen.items() if len(v) > 1}
        if d:
            dup_lines[f["path"]] = d

        for tok in STATUS_TOKENS + CLOSURE_TOKENS:
            c = text.count(tok)
            if c:
                entry = token_census.setdefault(tok, {"count": 0, "files": {}})
                entry["count"] += c
                entry["files"][f["path"]] = entry["files"].get(f["path"], 0) + c

        for m in ENVIRON_RE.finditer(text):
            env_counts[m.group(1)] = env_counts.get(m.group(1), 0) + 1

    undefined_labels = sorted(k for k in labels_use if k not in labels_def)
    duplicate_labels = {k: v for k, v in labels_def.items() if len(v) > 1}
    unused_labels = sorted(k for k in labels_def if k not in labels_use)
    missing_cites = sorted(k for k in cites if bibk and k not in bibk)

    return {
        "generated": time.strftime("%Y-%m-%d %H:%M:%S"),
        "chunk_lines": chunk_lines,
        "manifest_count": len(files),
        "total_bytes": sum(f["bytes"] for f in per),
        "total_chunks": sum(f["chunk_count"] for f in per),
        "files": per,
        "labels_defined": len(labels_def),
        "labels_used": len(labels_use),
        "undefined_labels": undefined_labels,
        "duplicate_labels": duplicate_labels,
        "unused_labels": unused_labels,
        "bib_keys": len(bibk),
        "citation_keys_used": len(cites),
        "missing_citations": missing_cites,
        "duplicate_lines": dup_lines,
        "token_census": token_census,
        "env_counts": env_counts,
    }


def write_report(res, path):
    L = []
    L.append("# Protocol-3(a) full-scan mechanical pass")
    L.append("")
    L.append("Generated %s by scripts/full_scan.py. Chunk size %d lines."
             % (res["generated"], res["chunk_lines"]))
    L.append("")
    L.append("**This is a mechanical pass, not a semantic read.** It proves every file in "
             "the manifest was processed and locates every token a scan must catch. It "
             "does NOT establish that anyone read the mathematics; only `--verify-coverage` "
             "against a filled chunk plan can support a protocol-4 full-scan claim.")
    L.append("")
    L.append("## Manifest")
    L.append("")
    L.append("- files: %d" % res["manifest_count"])
    L.append("- total bytes: %d" % res["total_bytes"])
    L.append("- total chunks: %d" % res["total_chunks"])
    L.append("")
    L.append("| file | bytes | lines | chunks | EOL | BOM |")
    L.append("|---|---|---|---|---|---|")
    for f in res["files"]:
        eol = "MIXED" if f["mixed_eol"] else ("crlf" if f["crlf"] else "lf")
        L.append("| `%s` | %d | %d | %d | %s | %s |"
                 % (f["path"], f["bytes"], f["lines"], f["chunk_count"], eol, f["bom"]))
    L.append("")
    L.append("## Integrity")
    L.append("")
    L.append("- labels defined: %d ; used: %d" % (res["labels_defined"], res["labels_used"]))
    L.append("- **undefined labels: %d** %s"
             % (len(res["undefined_labels"]), res["undefined_labels"][:20]))
    L.append("- **duplicate labels: %d** %s"
             % (len(res["duplicate_labels"]), list(res["duplicate_labels"])[:20]))
    L.append("- unused labels: %d" % len(res["unused_labels"]))
    L.append("- bib keys: %d ; citation keys used: %d" % (res["bib_keys"], res["citation_keys_used"]))
    L.append("- **citations with no bib record: %d** %s"
             % (len(res["missing_citations"]), res["missing_citations"][:20]))
    L.append("- files with exact duplicate lines >= 40 chars: %d" % len(res["duplicate_lines"]))
    L.append("- theorem-like environments (protocol 3(c) targets): %s"
             % (", ".join("%s=%d" % kv for kv in sorted(res["env_counts"].items())) or "none"))
    for p, d in list(res["duplicate_lines"].items())[:10]:
        L.append("  - `%s`: %d duplicated line(s)" % (p, len(d)))
    L.append("")
    L.append("## Token census (line-level drift a scan must catch)")
    L.append("")
    L.append("| token | count | files |")
    L.append("|---|---|---|")
    for tok in sorted(res["token_census"]):
        c = res["token_census"][tok]
        L.append("| `%s` | %d | %d |" % (tok, c["count"], len(c["files"])))
    L.append("")
    L.append("## Chunk plan (the falsifiable part)")
    L.append("")
    L.append("Every chunk has a byte range and a sha1. `--emit-coverage` writes a template;")
    L.append("an agent fills in the chunk IDs it read; `--verify-coverage` asserts the union")
    L.append("equals the plan, so a full-scan claim is either complete or provably not.")
    L.append("")
    L.append("| chunk id | file | lines | bytes | sha1 |")
    L.append("|---|---|---|---|---|")
    for f in res["files"]:
        for i, ch in enumerate(f["chunks"]):
            L.append("| %s#%d | `%s` | %d-%d | %d-%d | %s |"
                     % (f["path"], i, f["path"], ch["first_line"], ch["last_line"],
                        ch["byte_start"], ch["byte_end"], ch["sha1"][:12]))
    L.append("")
    path.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")


def emit_coverage(res, path):
    L = ["# protocol-3(a) chunk coverage record",
         "#",
         "# Fill in READ with the chunk ids actually read, one per line, as",
         "#   <path>#<index>",
         "# A chunk may only be marked read if its bytes were read in full.",
         "# --verify-coverage exits 3 unless every chunk in the plan is listed.",
         "#",
         "# manifest: %d files, %d chunks, %d bytes" % (res["manifest_count"],
                                                        res["total_chunks"], res["total_bytes"]),
         "# scanner run: %s" % res["generated"],
         "READ:"]
    for f in res["files"]:
        for i in range(f["chunk_count"]):
            L.append("# %s#%d  lines %d-%d  sha1 %s"
                     % (f["path"], i, f["chunks"][i]["first_line"],
                        f["chunks"][i]["last_line"], f["chunks"][i]["sha1"][:12]))
    path.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")


def verify_coverage(res, path):
    text = path.read_text(encoding="utf-8", errors="replace")
    read = set()
    in_read = False
    for ln in text.splitlines():
        s = ln.strip()
        if s.startswith("READ:"):
            in_read = True
            rest = s[5:].strip()
            if rest:
                read.add(rest)
            continue
        if in_read:
            if s.startswith("#") or not s:
                continue
            read.add(s)
    plan = set()
    for f in res["files"]:
        for i in range(f["chunk_count"]):
            plan.add("%s#%d" % (f["path"], i))
    missing = sorted(plan - read)
    extra = sorted(read - plan)
    print("plan chunks     : %d" % len(plan))
    print("marked read     : %d" % len(read))
    print("MISSING         : %d" % len(missing))
    for m in missing[:25]:
        print("   - %s" % m)
    print("not in plan     : %d %s" % (len(extra), extra[:10]))
    ok = not missing
    if extra:
        print("WARNING: entries not in the current plan (stale coverage record?)")
    print("COVERAGE %s" % ("COMPLETE" if ok else "INCOMPLETE"))
    return 0 if ok else 3


def selftest():
    """Positive controls on temp fixtures: the scan must CATCH injected defects."""
    import shutil
    import tempfile
    ok = True
    tmp = Path(tempfile.mkdtemp(prefix="fullscan-"))
    try:
        (tmp / "chapters").mkdir()
        (tmp / "bib").mkdir()
        good = ("\\section{Test}\n"
                "\\label{def:test}\n"
                "Status: OPEN. Priority: CRITICAL PATH.\n"
                "\\begin{definition}A definition.\\end{definition}\n"
                "See \\ref{def:test} and \\cite{NoSuchKey}.\n")
        (tmp / "chapters" / "a.tex").write_text(good, encoding="utf-8", newline="\n")
        (tmp / "bib" / "x.bib").write_text("@article{RealKey, title={T}}\n", encoding="utf-8")

        # Point the module globals at the fixture. BASE must move too, because
        # read_file computes paths relative to it.
        global CHAP, BIB, BASE
        real_chap, real_bib, real_base = CHAP, BIB, BASE
        CHAP, BIB, BASE = tmp / "chapters", tmp / "bib", tmp
        try:
            res = scan(50)
        finally:
            CHAP, BIB, BASE = real_chap, real_bib, real_base

        checks = [
            ("manifest count is 1", res["manifest_count"] == 1),
            ("the file was processed", len(res["files"]) == 1),
            ("label def caught", res["labels_defined"] == 1),
            ("label use caught", res["labels_used"] == 1),
            ("NO false undefined label", res["undefined_labels"] == []),
            ("citation with no bib record IS caught", res["missing_citations"] == ["NoSuchKey"]),
            ("status token census fired", "CRITICAL PATH" in res["token_census"]),
            ("closure/OPEN token census fired", "OPEN." in res["token_census"]),
            ("chunk plan produced", res["total_chunks"] >= 1),
            ("sha1 present on every chunk", all(c["sha1"] for f in res["files"] for c in f["chunks"])),
        ]

        # Injected defects: each must be caught.
        bad = ("\\section{Bad}\n"
               "\\label{dup}\n\\label{dup}\n"
               "\\ref{nope}\n"
               "This is now derived.\n"
               + ("a long duplicate line that must be detected by the scan\n" * 2))
        (tmp / "chapters" / "b.tex").write_text(bad, encoding="utf-8", newline="\n")
        CHAP, BIB, BASE = tmp / "chapters", tmp / "bib", tmp
        try:
            res2 = scan(50)
        finally:
            CHAP, BIB, BASE = real_chap, real_bib, real_base
        checks += [
            ("INJECTED duplicate label caught", "dup" in res2["duplicate_labels"]),
            ("INJECTED undefined label caught", "nope" in res2["undefined_labels"]),
            ("INJECTED duplicate line caught", any("b.tex" in k for k in res2["duplicate_lines"])),
            # The census key is the TOKEN, not the whole sentence: the fixture says
            # "This is now derived." and the token is "is now derived".
            ("INJECTED closure phrase caught", "is now derived" in res2["token_census"]),
            ("definition env counted from the good fixture",
             res2["env_counts"].get("definition", 0) >= 1),
            ("manifest grew to 2", res2["manifest_count"] == 2),
        ]

        # Coverage verification must be falsifiable in BOTH directions. An unfilled
        # template is nothing-read and must exit 3; a fully filled one must exit 0.
        import io
        from contextlib import redirect_stdout

        p = tmp / "cov.md"
        emit_coverage(res2, p)
        sink = io.StringIO()
        with redirect_stdout(sink):
            rc_empty = verify_coverage(res2, p)

        plan = set()
        for f in res2["files"]:
            for i in range(f["chunk_count"]):
                plan.add("%s#%d" % (f["path"], i))

        with open(p, "a", encoding="utf-8") as fh:
            for cid in sorted(plan):
                fh.write(cid + "\n")
        with redirect_stdout(sink):
            rc_full = verify_coverage(res2, p)

        half = sorted(plan)[: max(1, len(plan) // 2)]
        p.write_text("READ:\n" + "\n".join(half) + "\n", encoding="utf-8")
        with redirect_stdout(sink):
            rc_part = verify_coverage(res2, p)

        p.write_text("READ:\n%s#9999\n" % res2["files"][0]["path"], encoding="utf-8")
        with redirect_stdout(sink):
            rc_stale = verify_coverage(res2, p)

        checks += [
            ("unfilled template exits 3 (nothing read)", rc_empty == 3),
            ("COMPLETE coverage exits 0", rc_full == 0),
            ("HALF coverage exits 3", rc_part == 3),
            ("STALE chunk id exits 3", rc_stale == 3),
        ]

        print("=== full_scan selftest ===")
        for name, good_flag in checks:
            print("  %-4s %s" % ("PASS" if good_flag else "FAIL", name))
            if not good_flag:
                ok = False
        print()
        print("SELFTEST %s" % ("PASS" if ok else "FAIL"))
        return 0 if ok else 1
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--chunk-lines", type=int, default=400)
    ap.add_argument("--json", action="store_true", help="also write the machine-readable plan")
    ap.add_argument("--emit-coverage", action="store_true")
    ap.add_argument("--verify-coverage")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--out")
    a = ap.parse_args()

    if a.selftest:
        return selftest()

    if not CHAP.is_dir():
        print("FAIL no chapters/ at %s" % CHAP)
        return 2

    t0 = time.time()
    res = scan(a.chunk_lines)
    ts = time.strftime("%Y%m%d-%H%M")
    rp = Path(a.out) if a.out else SCRATCH / ("full-scan-%s.md" % ts)
    write_report(res, rp)

    bad = []
    if res["undefined_labels"]:
        bad.append("%d undefined labels" % len(res["undefined_labels"]))
    if res["duplicate_labels"]:
        bad.append("%d duplicate labels" % len(res["duplicate_labels"]))
    if res["missing_citations"]:
        bad.append("%d citations with no bib record" % len(res["missing_citations"]))
    mixed = [f["path"] for f in res["files"] if f["mixed_eol"]]
    boms = [f["path"] for f in res["files"] if f["bom"]]
    if mixed:
        bad.append("%d mixed-EOL files" % len(mixed))
    if boms:
        bad.append("%d files with a BOM" % len(boms))

    print("scanned %d files, %d bytes, %d chunks in %.1f s"
          % (res["manifest_count"], res["total_bytes"], res["total_chunks"], time.time() - t0))
    print("labels defined %d / used %d ; bib keys %d ; cites used %d"
          % (res["labels_defined"], res["labels_used"], res["bib_keys"], res["citation_keys_used"]))
    print("report: %s" % rp)

    cp = SCRATCH / ("full-scan-coverage-%s.md" % ts)
    if a.emit_coverage:
        emit_coverage(res, cp)
        print("coverage template: %s (fill in READ, then --verify-coverage)" % cp)
    if a.verify_coverage:
        return verify_coverage(res, Path(a.verify_coverage))
    if a.json:
        jp = SCRATCH / ("full-scan-%s.json" % ts)
        slim = {k: v for k, v in res.items() if k != "files"}
        slim["files"] = [{k: v for k, v in f.items()} for f in res["files"]]
        jp.write_text(json.dumps(slim, indent=1), encoding="utf-8")
        print("json plan: %s" % jp)

    print()
    if bad:
        print("INTEGRITY FAIL: " + "; ".join(bad))
        return 1
    print("SCAN OK (mechanical pass complete; this is NOT a protocol-4 full-scan claim)")
    print("      to make a full-scan claim: --emit-coverage, read every chunk, then")
    print("      --verify-coverage <filled record> must print COVERAGE COMPLETE")
    return 0


if __name__ == "__main__":
    sys.exit(main())