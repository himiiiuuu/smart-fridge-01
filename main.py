import os

LINE = (
    "Fourth 2 a.m. visit: the leftover cheese has seen your face "
    "more than this family has all week, so either marry it or let us both sleep."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
