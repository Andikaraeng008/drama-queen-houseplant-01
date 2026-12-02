import os

LINE = "Fourteen days, no water, and you just brought home a new fern named Hope. I see how this ends, and it is compost."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
