"""One-line excuse for hitting snooze (gate: 1-120 characters, one line)."""

import os

ENTRY = (
    "My alarm and I are in couples therapy; snooze is how we avoid "
    "saying things we'll regret before coffee."
)


def main() -> None:
    if not ENTRY.strip() or len(ENTRY) > 120 or "\n" in ENTRY:
        raise ValueError("entry must be one line of 1-120 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
