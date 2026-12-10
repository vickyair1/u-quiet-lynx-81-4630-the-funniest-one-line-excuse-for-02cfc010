import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("Three ducklings followed me to my car, and I couldn't drive off while their mother watched. You'd have waited too.\n")
