import os

LINE = "u up? it's 3am, you stared into my light twice, took the cheese on visit three, and the expired yogurt still wants an apology."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
