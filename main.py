import os

# One lazy one-liner, written exactly as-is.

LINE = "I'm so lazy I taught my Roomba to nudge the TV remote closer, then complained it was showing off."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
