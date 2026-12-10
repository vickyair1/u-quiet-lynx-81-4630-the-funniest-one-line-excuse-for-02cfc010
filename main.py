import os

LINE = "Three ducklings followed me to my car, and I couldn't drive off while their mother watched. You'd have waited too."

def main() -> None:
    if "\n" in LINE or len(LINE) > 120:
        raise ValueError("entry must be a single line of at most 120 characters")
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.replace(tmp_path, "/output/entry.txt")


if __name__ == "__main__":
    main()
