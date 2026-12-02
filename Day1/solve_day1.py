"""Solve day1.txt: find the three most common crate IDs."""

from collections import Counter
import math


def load_ids(path: str) -> list[int]:
    with open(path) as f:
        return [int(line.strip()) for line in f if line.strip()]


def main() -> None:
    ids = load_ids("resources/day1.txt")
    counts = Counter(ids)

    top3 = [item_id for item_id, _ in counts.most_common(3)]

    print(f"Top 3 most common IDs: {top3}")
    print(f"Counts: {[(i, counts[i]) for i in top3]}")
    print(f"Sum of top 3: {sum(top3)}")
    print(f"Product of top 3: {math.prod(top3)}")


if __name__ == "__main__":
    main()
