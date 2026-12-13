"""One home recipe line: the dish, and the garlic trick that sells it."""

import os

LINE = (
    "Mum's chicken soup: fry the garlic until it's almost too dark, "
    "then splash in the stock so the whole house smells like Sunday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
