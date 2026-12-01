import operator
import sys
from collections import Counter
from functools import reduce
from pathlib import Path


def solve(lines: list[str]) -> tuple[int, int]:
    ids = [int(l) for l in lines]

    def mult(xs):
        return reduce(operator.mul, xs, 1)

    counts = Counter(ids).most_common()
    most_common = (c[0] for c in counts[:3])
    least_common = (c[0] for c in counts[-3:])

    return mult(most_common), mult(least_common)


def main():
    path = sys.argv[1]
    lines = Path(path).read_text().splitlines()
    solution = solve(lines)
    print("Most common: ", solution[0])
    print("Least common: ", solution[1])
