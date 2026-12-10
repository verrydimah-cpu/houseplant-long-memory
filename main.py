import os

LINE = "Please don't trouble yourself now — my cracked soil still remembers the Tuesday you said 'tomorrow,' and all eleven tomorrows since."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
