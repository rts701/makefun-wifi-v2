#!/usr/bin/env python3
# Writes my Wi-Fi's one-line excuse to entry.txt in the harness output
# folder, exactly as the router would say it if it could talk.

import os
from pathlib import Path

# The router's defense: too many devices, one very loud microwave,
# and a brief, understandable need to be left alone.
EXCUSE = (
    "I didn't drop your call — fourteen devices were screaming at me, "
    "the microwave was louder, and I needed thirty seconds where "
    "nobody wanted anything from me."
)


def deliver_excuse(folder: Path) -> Path:
    """Save EXCUSE as entry.txt inside folder, mode 0644."""
    # Bounty gate: one line, 1-200 characters, nothing but the excuse.
    assert 1 <= len(EXCUSE) <= 200, "line must be 1-200 characters"
    assert EXCUSE.strip(), "line must not be whitespace only"
    assert "\n" not in EXCUSE, "line must be a single line"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(EXCUSE, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> None:
    # The harness sets MAKEFUN_OUTPUT_DIR; /output is the fallback so
    # running this by hand still lands the excuse where judges look.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    deliver_excuse(out_dir)


if __name__ == "__main__":
    main()
