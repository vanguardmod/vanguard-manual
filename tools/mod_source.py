#!/usr/bin/env python3
"""Turn the MOD_SOURCE pin file into tools/gen_reference.py arguments.

`make reference` calls this when no MOD_TAG is given, so CI, the release
workflow and local builds all generate Appendix B from the same mod
source. See the comment block in MOD_SOURCE for the format and for WHY
the pin exists (the manual PDFs inside the mod release ZIP must be the
canonical docs release PDFs, built once with the right Appendix B).

Prints one line of arguments on stdout:
    latest                    -> --latest
    v0.24.0 <40-hex sha>      -> --tag <sha> --ref-name v0.24.0
Exit status 1 with a message on stderr for a malformed file, so a typo in
the pin fails `make reference` (and with it CI) in the PR that adds it,
not at release time.

Stdlib only, like gen_reference.py.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

# Same tag shapes the mod uses (vX.Y.Z, vX.Y.Z.W hotfix, -rcN suffix).
TAG = re.compile(r"^v\d+\.\d+\.\d+(?:\.\d+)?(?:-[0-9A-Za-z.]+)?$")
# A full commit id only: a branch name or short sha would make the
# release irreproducible (the branch moves) or ambiguous.
SHA = re.compile(r"^[0-9a-f]{40}$")


def parse(text: str) -> list[str]:
    """gen_reference.py arguments for the pin text; ValueError if bad."""
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        fields = line.split()
        if fields == ["latest"]:
            return ["--latest"]
        if len(fields) == 2 and TAG.match(fields[0]) and SHA.match(fields[1]):
            return ["--tag", fields[1], "--ref-name", fields[0]]
        raise ValueError(f"'{line}' is neither 'latest' nor '<mod tag> <40-hex commit sha>'")
    raise ValueError("no pin line (only comments/blank lines)")


def main(argv: list[str]) -> int:
    path = Path(argv[1]) if len(argv) > 1 else Path("MOD_SOURCE")
    try:
        args = parse(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(f"error: {path}: {exc}", file=sys.stderr)
        return 1
    print(" ".join(args))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
