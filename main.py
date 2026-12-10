# Your Mom's Most Repeated Line - original mom line
import os

LINE = "Put your jacket on, eat before you go, and call me the second you get there so I know you didn't get kidnapped on the way."
OUTPUT_PATH = "/output/entry.txt"

def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

# Jacket, food, phone call: the three-part mom checklist, every single time.
