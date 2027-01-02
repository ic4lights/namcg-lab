"""patch5 - make the two citation scripts' saved records self-contained.

Found by consistency_354_r1.py: the verdict lines `ALL CITATIONS OK` /
`ALL PART-2 CITATIONS OK` were printed to stdout only, so the saved
output_cites*_354_r1.txt did not carry them.  A reader auditing the saved record
could not see the verdict without re-running.  This appends the verdict to the
file each script writes, and asserts the verdict is actually reached before it is
written (the scripts already `assert bad == 0` first, so a BAD citation still
raises and writes nothing).

Also fixes the detail-argument TypeError in consistency_354_r1.py (a list was
passed where a str was expected).
"""
import hashlib
import pathlib

HERE = pathlib.Path(__file__).resolve().parent

JOBS = [
    ("cites_354_r1.py",
     'f.write("\\n".join(lines_out) + "\\ncitations checked: %d   OK: %d   BAD: %d\\n" % (len(CITES), ok, bad))',
     'f.write("\\n".join(lines_out) + "\\ncitations checked: %d   OK: %d   BAD: %d\\nALL CITATIONS OK\\n"\n        % (len(CITES), ok, bad))'),
    ("cites2_354_r1.py",
     'f.write("\\n".join(lines_out) + "\\npart-2 citations checked: %d   OK: %d   BAD: %d\\n" % (len(CITES), ok, bad))',
     'f.write("\\n".join(lines_out) + "\\npart-2 citations checked: %d   OK: %d   BAD: %d\\nALL PART-2 CITATIONS OK\\n"\n        % (len(CITES), ok, bad))'),
    ("consistency_354_r1.py",
     'chk("gen reports lines>72=17 for POST", "lines>72=17" in gen,\n    [l for l in gen.splitlines() if "lines>72" in l][:2])',
     'chk("gen reports lines>72=17 for POST", "lines>72=17" in gen,\n    str([l for l in gen.splitlines() if "lines>72" in l][:2]))'),
]


def main() -> None:
    for name, old, new in JOBS:
        p = HERE / name
        raw = p.read_bytes()
        sha_before = hashlib.sha1(raw).hexdigest()
        ob = old.encode("utf-8")
        n = raw.count(ob)
        assert n == 1, f"{name}: anchor count {n} != 1"
        out = raw.replace(ob, new.encode("utf-8"))
        assert out != raw, f"{name}: no change"
        p.write_bytes(out)
        print(f"{name}: {sha_before[:12]} -> {hashlib.sha1(out).hexdigest()[:12]}  (+{len(out) - len(raw)} B)")


if __name__ == "__main__":
    main()
