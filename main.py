import os

LINE = "Pick one small thing you can finish before bed tonight, because fresh starts are built from finished small steps, not grand plans."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
