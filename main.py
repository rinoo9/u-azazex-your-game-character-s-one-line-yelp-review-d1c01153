"""One-line Yelp review from the character stuck carrying a full inventory."""

import os

ENTRY = (
    "★☆☆☆☆: Hoards 412 health potions for a 'harder boss,' dies in every "
    "fight with a full bag, reloads, and still won't drink one — I'm not "
    "a hero, I'm a potion museum with a sword."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
