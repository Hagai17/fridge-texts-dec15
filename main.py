import os

LINE = "Third visit tonight, and you're eating shredded cheese straight from the bag with your head in my light. At least pretend you came for water."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
