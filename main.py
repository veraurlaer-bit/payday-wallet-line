import os

LINE = "Payday I was fat with $2,847; by breakfast rent, the card minimum, and $41 of 'just essentials' at Target left me holding $6.43 and a bus pass."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
