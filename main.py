import os

ENTRY = (
    "I stopped between 12 and 14 on purpose: this building was too "
    "scared to number 13, so I decided to let everyone visit it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
