import os

LINE = "u up? you said 'just water,' then ate shredded cheese by the handful like a raccoon in my light. I saw everything."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
