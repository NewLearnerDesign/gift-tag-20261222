"""Strangest gift tag: a note from the fridge camera."""
import os
from pathlib import Path

RECIPIENT = "whoever ate the last slice"
EVIDENCE = "footage, a timestamp, and zero mercy"
SIGN_OFF = "Merry Christmas."


def compose_tag() -> str:
    tag = f"To: {RECIPIENT} — the fridge camera has {EVIDENCE}. {SIGN_OFF}"
    assert 1 <= len(tag) <= 120, len(tag)
    assert "\n" not in tag
    return tag


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(compose_tag() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
