import sys
import operator
from collections import Counter
from functools import reduce


def part1(id_list: list[int]) -> int:
    counts = Counter(id_list)
    result = reduce(operator.mul, (item for item, count in counts.most_common(3)), 1)
    return result


def part2(id_list: list[int]) -> int:
    counts = Counter(id_list)
    least_common_ids = counts.most_common()[:-4:-1]
    result = reduce(operator.mul, (item for item, count in least_common_ids), 1)
    return result


if __name__ == "__main__":
    sys.stdin = open("input.txt", "r", encoding="utf-8")
    id_list = list(map(int, sys.stdin))
    print(part1(id_list))
    print(part2(id_list))
