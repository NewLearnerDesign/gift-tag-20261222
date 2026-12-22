"""The strangest gift tag under the tree: evidence, wrapped."""
import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Tag:
    recipient: str
    sender: str
    twist: str

    def render(self) -> str:
        return f"To: {self.recipient}. From: {self.sender}. {self.twist}"


TAG = Tag(
    recipient="whoever keeps eating my leftovers",
    sender="the fridge camera",
    twist="Merry Christmas — the footage is inside, timestamped.",
)


def main() -> None:
    line = TAG.render()
    assert len(line) <= 120, len(line)
    print(line)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    if out:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(line + "\n")


if __name__ == "__main__":
    main()
