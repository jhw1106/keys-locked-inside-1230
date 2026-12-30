import os

SENTENCE = (
    "In our defense, you left us in the fruit bowl, the latch clicked, "
    "and we honestly thought you'd finally moved out and left us the apartment."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
