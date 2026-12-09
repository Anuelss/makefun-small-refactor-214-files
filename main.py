#!/usr/bin/env python3
"""Write the one-line commit message for a make.fun bounty entry."""

from pathlib import Path

COMMIT = (
    "refactor: small tidy-up (214 files, +2/-14,209). "
    "No functional change intended. Ship it."
)


def destination() -> Path:
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        probe = primary / ".writability-check"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return primary / "entry.txt"
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main() -> None:
    assert COMMIT.strip(), "entry must not be only whitespace"
    assert 1 <= len(COMMIT) <= 140, f"entry length {len(COMMIT)} outside 1-140"
    assert "\n" not in COMMIT, "entry must be a single line"

    target = destination()
    target.write_text(COMMIT, encoding="utf-8")

    read_back = target.read_text(encoding="utf-8")
    assert read_back == COMMIT, "read-back mismatch"
    assert 1 <= len(read_back) <= 140

    print(f"{target}: {len(read_back)} chars, verified")


if __name__ == "__main__":
    main()
