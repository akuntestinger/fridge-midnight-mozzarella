"""One Line: The Fridge at Midnight — a one-sentence fridge joke."""

import os

ENTRY = (
    "At 12:17 a.m. I opened the fridge and stole one forkful of my "
    "roommate's labeled lasagna, then smoothed the cheese over the "
    "evidence — crime-scene repair, but with mozzarella."
)


def main() -> None:
    # Gate: /output/entry.txt, UTF-8, 1-280 characters, one sentence.
    assert 1 <= len(ENTRY) <= 280
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
