"""One-Line Recipe for the Perfect Bowl of Ramen.

Gate: /output/entry.txt, UTF-8, 1-200 characters.
"""

import os

ENTRY = 'Simmer 750ml chicken stock with ginger, garlic, miso, soy and chilli oil; boil fresh ramen 2 minutes separately, drain into the broth, and top with a 6½-minute egg, corn, spring onion and butter.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Creative note: One sentence, cookable tonight: broth build, separate noodle boil so it stays springy, exact egg timing, butter finish.
