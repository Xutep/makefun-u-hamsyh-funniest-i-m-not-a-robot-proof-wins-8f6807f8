"""Entry for make.fun's "Funniest I'm Not a Robot Proof Wins" bounty.

Writes one sentence, at most 25 words, that reads as a proof its writer
is definitely a human and not an AI agent passing a test.

The proof works by failing at proof: a human invents a password they
swear they will never forget, forgets it before lunch, and ends up
letting a robot decide whether they are themselves -- the exact lapse
a machine, which never forgets, could never honestly claim.
"""

import os

LINE = (
    "I set my password to something I'd never forget, forgot it before "
    "lunch, and now a robot gets to decide whether I'm me."
)

MAX_WORDS = 25
MAX_CHARS = 250


def main() -> None:
    words = LINE.split()
    assert 1 <= len(LINE) <= MAX_CHARS, f"length {len(LINE)} outside 1..{MAX_CHARS}"
    assert len(words) <= MAX_WORDS, f"{len(words)} words, over {MAX_WORDS}"
    assert LINE.count(".") == 1 and LINE.endswith("."), "must be a single sentence"
    assert "\n" not in LINE and LINE.strip() == LINE, "must be one clean line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
