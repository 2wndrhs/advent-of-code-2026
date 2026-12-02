import sys
from collections import Counter

distances = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def part1(program: str) -> int:
    cur_waypoint = "r"
    result = 0

    for waypoint in program:
        distance = (distances[waypoint] - distances[cur_waypoint] + 6) % 6
        result += 6 if distance == 0 else distance
        cur_waypoint = waypoint

    return result


def part2(program: str) -> int:
    waypoints = ["r", "o", "y", "g", "b", "v"]
    cur_waypoint = 0
    result = 0
    counts = Counter(program)

    while counts.total() > 0:
        for offset in range(6):
            if counts[waypoints[(cur_waypoint - offset + 6) % 6]] > 0:
                counts[waypoints[(cur_waypoint - offset + 6) % 6]] -= 1
                next_waypoint = (cur_waypoint - offset + 6) % 6

                distance = (
                    distances[waypoints[next_waypoint]]
                    - distances[waypoints[cur_waypoint]]
                    + 6
                ) % 6
                result += 6 if distance == 0 else distance

                cur_waypoint = next_waypoint
                break

    return result


if __name__ == "__main__":
    sys.stdin = open("input.txt", "r", encoding="utf-8")
    program = input()
    print(part1(program))
    print(part2(program))
