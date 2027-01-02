"""Recover the pre-rewrite bytes of patch_352_r2_pairs.py from the session
transcript and preserve them beside the current version.

Why: the pinned-file supersession rule requires the bytes of an edited script to
be preserved before the edit.  `patch_352_r2_pairs.py` was rewritten in place
(exactly-once anchors -> idempotent APPLIED-SKIPPED anchors, plus a bytecode
guard) without first copying the old bytes.  The recorded hashes of the lost
versions are f5398a078d397a642c53c8987e3567f516873ee7 (14895 B) and
4514f8fea14776e9eddd7da2325529686f2b8c0e (14893 B).  This script streams the
transcript, finds every Write tool_use whose file_path ends in
`patch_352_r2_pairs.py`, and preserves every version whose sha1 matches a
recorded hash.  A partial recovery is still preserved - losing the bytes because
a sibling hash was missing would defeat the purpose.  It writes only inside this
proposal folder.

Read-only with respect to the transcript and the repository.
"""
import hashlib
import io
import json
import os
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
TRANSCRIPT = os.path.join(
    os.path.expanduser("~"),
    ".claude", "projects",
    "C--Users-redgi-Projects-namcg-lab-gpu",
    "aacb002c-a0ed-450a-9e7b-31a3c205d04d",
    "subagents", "agent-aeaf34c65c93a63f8.jsonl",
)
WANT = "patch_352_r2_pairs.py"

if not os.path.isfile(TRANSCRIPT):
    print("FAIL  transcript not found at %s" % TRANSCRIPT)
    sys.exit(1)
print("transcript %d B" % os.path.getsize(TRANSCRIPT))

hits = []
n_lines = 0
with open(TRANSCRIPT, "rb") as fh:
    for rawline in fh:
        n_lines += 1
        if WANT.encode() not in rawline:
            continue
        try:
            rec = json.loads(rawline.decode("utf-8", errors="replace"))
        except Exception:
            continue
        msg = rec.get("message") or {}
        content = msg.get("content")
        if not isinstance(content, list):
            continue
        for block in content:
            if not isinstance(block, dict) or block.get("type") != "tool_use":
                continue
            name = block.get("name")
            inp = block.get("input") or {}
            fp = inp.get("file_path") or ""
            if not fp.replace("\\", "/").endswith(WANT):
                continue
            if name == "Write":
                body = inp.get("content") or ""
                hits.append((name, body.encode("utf-8")))
            else:
                hits.append((name, fp))

print("scanned %d transcript line(s); %d hit(s) on %s" % (n_lines, len(hits), WANT))
for i, (name, payload) in enumerate(hits):
    if isinstance(payload, str):
        print("  [%d] %-10s %s" % (i, name, payload))
    else:
        print("  [%d] %-10s %6d B  sha1 %s" % (i, name, len(payload), hashlib.sha1(payload).hexdigest()))

targets = ("f5398a078d397a642c53c8987e3567f516873ee7",
           "4514f8fea14776e9eddd7da2325529686f2b8c0e")
found = {t: None for t in targets}
for name, payload in hits:
    if isinstance(payload, str):
        continue
    h = hashlib.sha1(payload).hexdigest()
    if h in found and found[h] is None:
        found[h] = payload

print("\nrecorded-hash recovery:")
missed = []
for t in targets:
    if found[t] is None:
        print("  MISS  %s not present in any Write record" % t)
        missed.append(t)
    else:
        b = found[t]
        out = os.path.join(HERE, "patch_352_r2_pairs_v1_%s.py" % t[:8])
        with open(out, "wb") as fh:
            fh.write(b)
        print("  HIT   %s -> %6d B, preserved as %s" % (t, len(b), os.path.basename(out)))

if missed:
    print("\nPARTIAL: %d hash(es) not recoverable from Write records; they are "
          "reconstructed deterministically by recover_352_r2_pairs_v1b.py" % len(missed))
    sys.exit(2)

print("\nVERDICT: ALL OK")