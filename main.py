"""Entry: funniest one-line excuse for being late.

The joke: even the elevator tried to get rid of the excuses
before the speaker arrived, and it still did not work.
"""
import os

TEXT = (
    "Sorry I'm late — my elevator stopped at every floor to let "
    "my excuses get off first, and I still arrived with the worst one."
)


def main():
    # One sentence, comfortably inside any one-line cap.
    assert "\n" not in TEXT and len(TEXT) <= 200, len(TEXT)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
