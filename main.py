import os

LINE = "Sorry I'm 47 minutes late - my toddler hid my keys in her shoe, then wore the shoe, then fell asleep, and I respected the chain of command."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
