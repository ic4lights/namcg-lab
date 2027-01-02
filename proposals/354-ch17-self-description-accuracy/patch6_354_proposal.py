"""patch6 for proposal 354 r1.

Adds the scripts created after the first draft of this proposal - patch4, patch5,
patch6 (this file) and consistency_354_r1 - to the script table, the reproduction
pack and the expected-invariant list, and records the one defect
consistency_354_r1.py found in my own package (the citation verdicts were
console-only and absent from the saved records).

patch4, patch5 and patch6 are one-shot editors: re-running any of them must FAIL
its anchor assertion, which is the intended behaviour, and the pack says so.
"""
import hashlib
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
TARGET = HERE / "proposal-r1.md"

JOBS = []

# 1. script table: three new rows after the baseline certificate row
JOBS.append((
    "| `cert_354_r1_baseline.py` | The **same harness on the unmodified file**, so the delta is measured rather than quoted from a report | `output_cert_354_r1_baseline.txt` |\n",
    "| `cert_354_r1_baseline.py` | The **same harness on the unmodified file**, so the delta is measured rather than quoted from a report | `output_cert_354_r1_baseline.txt` |\n"
    "| `consistency_354_r1.py` | **Cross-check of this proposal against the outputs**: re-measures every byte count, sha1, anchor count, status-token count and quoted output line the proposal states, from the live files; checks the proposal's own hygiene; reports PASS/FAIL | `output_consistency_354_r1.txt` |\n"
    "| `patch4_`, `patch5_`, `patch6_354_proposal.py`, `patch5_354_cite_scripts.py` | One-shot editors applied to this proposal and to the two citation scripts. **Not re-runnable by design**: each asserts its anchor occurs exactly once, so a second run raises `AssertionError` instead of double-applying | (no output file; each printed its sha1 transition) |\n",
))

# 2. reproduction pack: add the consistency run
JOBS.append((
    "python scripts/run_capped.py --timeout 590 -- python -I proposals/354-ch17-self-description-accuracy/cert_354_r1_baseline.py\n```\n",
    "python scripts/run_capped.py --timeout 590 -- python -I proposals/354-ch17-self-description-accuracy/cert_354_r1_baseline.py\n"
    "python scripts/run_capped.py --timeout 240 -- python -I proposals/354-ch17-self-description-accuracy/consistency_354_r1.py\n"
    "```\n",
))

# 3. expected invariants: add the consistency line before the postcheck line
JOBS.append((
    "- `postcheck_354_r1.py`: `numeric c_star assignments book-wide in the POST state: 0`",
    "- `consistency_354_r1.py`: 92 `[OK ]` lines, `CONSISTENCY FAILURES: 0`, `CONSISTENCY PASS`. It re-derives from the live files rather than from this text: the PRE pin 40850 B / `6da033e1...`; the POST pin 40957 B / `6437b15a...` / delta +107; that POST equals PRE with both edits applied and that neither OLD string survives; that the `eq:gap-H` block is byte-identical (155 B, `9f13fe9f...`); that all seven status-token counts are equal PRE vs POST; that `OLD1`/`OLD2`/`NEW1`/`NEW2` have the stated lengths 117/61/212/73 B; that every quoted output line really occurs in the named output file; that exactly one long line is new (POST L809, 74 B, against PRE L808 at 62 B); and that the three shifted pairs PRE L695/L697/L769 equal POST L696/L698/L770 byte for byte.\n"
    "- `postcheck_354_r1.py`: `numeric c_star assignments book-wide in the POST state: 0`",
))

# 4. disclose the defect patch5 fixed
JOBS.append((
    "- `cites_354_r1.py`: `citations checked: 43   OK: 43   BAD: 0` then `ALL CITATIONS OK`.\n",
    "- `cites_354_r1.py`: `citations checked: 43   OK: 43   BAD: 0` then `ALL CITATIONS OK`.\n"
    "  **Defect found and fixed inside this package, disclosed here.** On the first run both\n"
    "  citation scripts printed their verdict to stdout only, so the saved\n"
    "  `output_cites*_354_r1.txt` ended at the count line and an auditor reading the saved\n"
    "  record could not see the verdict. `consistency_354_r1.py` caught this as two FAILs.\n"
    "  `patch5_354_cite_scripts.py` appends the verdict to the file each script writes; both\n"
    "  scripts were then re-run and still report `43 OK: 0 BAD` and `18 OK: 0 BAD`. The counts\n"
    "  are unchanged because only the file-writing line was touched, and both scripts still\n"
    "  `assert bad == 0` before writing, so a BAD citation raises and writes nothing.\n",
))


def main() -> None:
    raw = TARGET.read_bytes()
    sha_before = hashlib.sha1(raw).hexdigest()
    out = raw
    for i, (old, new) in enumerate(JOBS, 1):
        ob, nb = old.encode("utf-8"), new.encode("utf-8")
        n = out.count(ob)
        assert n == 1, f"job {i}: anchor count {n} != 1"
        out = out.replace(ob, nb)
    assert out != raw
    assert out.count(b"\r") == 0, "CR introduced into an LF file"
    assert out.count(b"\n") - raw.count(b"\n") == sum(
        new.count("\n") - old.count("\n") for old, new in JOBS), "LF accounting"
    TARGET.write_bytes(out)
    print(f"patch6 OK  {sha_before[:12]} -> {hashlib.sha1(out).hexdigest()[:12]}")
    print(f"  bytes {len(raw)} -> {len(out)}  (+{len(out) - len(raw)})  jobs={len(JOBS)}")


if __name__ == "__main__":
    main()
