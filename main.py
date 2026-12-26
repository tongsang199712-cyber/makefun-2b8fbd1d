"""Write the battery's one-line excuse to entry.txt."""
import os

LINE = (
    "I didn't die at 12%, I retired early: you opened 47 tabs, filmed in 4K, "
    "and called it 'just checking one thing.'"
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
