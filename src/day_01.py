import math
import sys
from collections import Counter
from pathlib import Path


def solve(ids: list[str]) -> tuple[int, int]:
    counts = Counter(ids).most_common()
    most_common = (int(c[0]) for c in counts[:3])
    least_common = (int(c[0]) for c in counts[-3:])

    return math.prod(most_common), math.prod(least_common)


def main():
    ids = Path(sys.argv[1]).read_text().splitlines()
    part_one, part_two = solve(ids)
    print("Most common: ", part_one)
    print("Least common: ", part_two)
