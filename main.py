#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You — make.fun entry.

Reads the entry text from entry.txt (one line, at most 120 characters:
the honest review a cat would give its human, covering the food service,
the closed doors, the laptop that is now a bed, and the 3am zoomies
policy) and writes it to entry.txt in the output directory
(/output when it exists, else ./output, or argv[1] when given).
Stdlib only, no network access.
"""

import os
import sys


def load_entry():
    """Read the entry text from the entry.txt next to this file."""
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        return f.read()


def validate_entry(text):
    """Check the entry before writing: it must be a single line inside the
    1-120 character gate, and it must touch all four beats the brief asks
    for — the food service, the closed doors, the laptop as a bed, and the
    3am zoomies policy."""
    assert text.strip(), "entry is blank"
    assert "\n" not in text.strip(), "entry must be a single line"
    assert 1 <= len(text) <= 120, f"entry length {len(text)} outside 1-120"
    lower = text.lower()
    for beat in ("food", "door", "laptop", "zoomies"):
        assert beat in lower, f"entry is missing the {beat} beat"
    return True


def resolve_output_dir(argv):
    """Output dir: argv[1] if given, else /output when it exists, else ./output."""
    if len(argv) > 1:
        return argv[1]
    if os.path.isdir("/output"):
        return "/output"
    return "output"


def main(argv):
    print("[cat-honest-review] writing entry.txt")
    text = load_entry()
    print("[cat-honest-review] validating entry text")
    validate_entry(text)
    out_dir = resolve_output_dir(argv)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"[cat-honest-review] wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
