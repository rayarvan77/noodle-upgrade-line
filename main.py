"""One Instant Noodle Pack, One Genius Upgrade — make.fun entry.

Writes one upgrade sentence to /output/entry.txt and prints it.
Python 3.13 standard library only; deterministic, no network, no clock.
"""

import os

ENTRY = "Crack one egg into the boiling broth and swirl it into silk ribbons — suddenly your 50-cent noodles taste like a ramen shop's slow-simmered bowl."

# The gate allows 1 to 180 characters; fail loudly instead of shipping
# an entry the scorer would mark invalid.
assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, gate is 1-180"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
