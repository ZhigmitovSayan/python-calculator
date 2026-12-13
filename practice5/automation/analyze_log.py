from pathlib import Path
import sys


def analyze_log(path):
    counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}

    with path.open(encoding="utf-8") as file:
        for line in file:
            parts = line.split()
            if parts and parts[0] in counts:
                counts[parts[0]] += 1

    return counts


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("sample_log.txt")

    try:
        counts = analyze_log(path)
        for level, count in counts.items():
            print(f"{level}: {count}")
        print(f"Total: {sum(counts.values())}")
        return 0
    except FileNotFoundError:
        print(f"Error: file not found: {path}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
