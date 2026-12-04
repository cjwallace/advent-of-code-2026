import sys
from collections import Counter
from pathlib import Path

WAYPOINTS = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}
L = len(WAYPOINTS)


def amod(x: int, n: int) -> int:
    """Adjusted modulo. Works as modulo, but n mod n == n instead of 0."""
    return x % n or n


def path_length(instructions: str) -> int:
    waypoint = "r"
    distance = 0
    for instruction in instructions:
        distance += amod(WAYPOINTS[instruction] - WAYPOINTS[waypoint], L)
        waypoint = instruction

    return distance


def max_distance(instructions: str) -> int:
    counts = Counter(instructions)
    waypoint = "r"
    distance = 0
    for instruction in ["r", "v", "b", "g", "y", "o"]:
        if counts[instruction] == 0:
            continue
        else:
            # distance to next waypoint
            distance += amod(WAYPOINTS[instruction] - WAYPOINTS[waypoint], L)
            # full cycles at waypoint
            distance += (counts[instruction] - 1) * L
        waypoint = instruction

    return distance


def main():
    instructions = Path(sys.argv[1]).read_text().strip()
    print("Path length: ", path_length(instructions))
    print("Max distance: ", max_distance(instructions))
