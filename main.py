import os

LINE = (
    "I stopped between 7 and 8 because Derek pressed my alarm twice "
    "'just to test it,' so now I'm testing how long he can marinate in his own cologne."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
