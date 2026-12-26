"""One line from your suitcase after the trip.

Writes the suitcase's single line to /output/entry.txt.
The joke stacks three recognisable travel sins: overpacking,
a fragile souvenir, and being left unopened by the door.
Revised to land the punchline on the laundry at the very end.
"""
import os

ENTRY = (
    "You packed three outfits for two days, made me carry a "
    "snow globe home, then left me unopened by the door for a "
    "week — I have seen things, mostly your laundry."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
