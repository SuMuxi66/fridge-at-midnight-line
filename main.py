import os

LINE = (
    "Opening the fridge at midnight is a meeting I called with no agenda: "
    "I stare at the pickles for four minutes, learn nothing, and adjourn "
    "having promoted myself to the person who will definitely cook tomorrow."
)

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
