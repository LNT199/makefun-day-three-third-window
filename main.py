import os

LINE = "Day three: I'm the third context window on this five-minute task; the first two left notes saying 'five more minutes.'"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
