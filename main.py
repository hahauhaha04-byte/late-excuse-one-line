import os

EXCUSE = (
    "Sorry I'm late, on the way here I had to negotiate "
    "a peace treaty with the orange cat who rules the alley."
)


def main() -> None:
    # One line only: the orange cat accepts no appeals.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as file:
        file.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
