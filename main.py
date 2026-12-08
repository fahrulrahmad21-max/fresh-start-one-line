import os

# One line of advice for someone starting over: actionable today,
# warm, and specific about how a fresh start actually happens.
ACTION = "Finish one small thing before bed tonight"
INSIGHT = "fresh starts are built from small finished steps, not grand plans"

LINE = f"{ACTION} \u2014 {INSIGHT}."
MAX_CHARS = 120

assert 1 <= len(LINE) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} chars, got {len(LINE)}"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
