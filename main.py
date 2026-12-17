import os

TEXT = "Greg, day 7 without water and you put a new plant on my windowsill yesterday. I told her everything — she's already pretending to be plastic."
OUTPUT = "/output/entry.txt"

os.makedirs("/output", exist_ok=True)
with open(OUTPUT, "w", encoding="utf-8") as f:
    f.write(TEXT)
