# -*- coding: utf-8 -*-
r"""
guard_draft_327_r3.py

Extracts the ```latex fence from a proposal file and runs the shared
payload_kit guards on it IN MEMORY.  No file outside this proposal folder is
written and no kit splice/replace/bib operation is applied: this is a hygiene
check on record-only text, not a compile certificate.

Usage:
  python -I -B proposals/327-.../guard_draft_327_r3.py <proposal.md>

Reports: payload byte length, guard list, closer-token count, process-language
words, non-ASCII bytes, and the dead-control count of K.positive_controls
(each injected mutation must make guards() fire).
"""
import importlib.util
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, os.pardir, os.pardir))
KIT = os.path.join(ROOT, "scripts", "payload_kit.py")


def load_kit():
    spec = importlib.util.spec_from_file_location("pk", KIT)
    K = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(K)
    return K


def main():
    if len(sys.argv) < 2:
        print("usage: guard_draft_327_r3.py <proposal.md>")
        return 2
    path = sys.argv[1]
    md = io.open(path, encoding="utf-8", newline="").read()
    fences = re.findall(r"```latex\r?\n(.*?)```", md, flags=re.S)
    if len(fences) != 1:
        print("expected exactly 1 latex fence, found %d" % len(fences))
        return 1
    body = fences[0]

    K = load_kit()
    cfg = K.GuardConfig(closer_token=b"Problem~A remains OPEN",
                        labels=K.chapter_labels())
    payload = K.to_crlf_payload(body.encode("utf-8"))

    probs = K.guards(payload, cfg)
    closer = payload.count(cfg.closer_token)
    words = sorted(set(m.group(0) for m in
                       re.finditer(cfg.process_words, payload)))
    non_ascii = [b for b in payload if b > 127]

    ctrls = K.positive_controls(payload, cfg)
    dead = [k for k, v in ctrls.items() if not K.guards(v, cfg)]

    print("fence payload bytes (CRLF) = %d" % len(payload))
    print("guards                     = %s" % (probs if probs else "[] CLEAN"))
    print("closer-token count         = %d" % closer)
    print("process-language words     = %s" % (words if words else "none"))
    print("non-ASCII bytes            = %d" % len(non_ascii))
    print("positive controls injected = %d ; dead = %d %s"
          % (len(ctrls), len(dead), dead if dead else ""))

    bad = bool(probs) or closer != 1 or bool(words) or bool(non_ascii) or dead
    print("RESULT: %s" % ("FAIL" if bad else "PASS"))
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())