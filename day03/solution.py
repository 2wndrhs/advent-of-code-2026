import sys
from itertools import combinations

TREE = "#"
GROUND = "."


def is_valid_pos(pos: tuple[int, int], N: int, M: int) -> bool:
    row, col = pos
    return 0 <= row < N and 0 <= col < M


def part1(tree_map: list[list[str]], N: int, M: int) -> int:
    trees_by_row = [
        {c for c, cell in enumerate(row) if cell == TREE} for row in tree_map
    ]
    count = 0

    for r, cols in enumerate(trees_by_row):
        for a, b in combinations(cols, 2):
            bottom = r + abs(a - b)
            if bottom >= N:
                continue

            if a in trees_by_row[bottom] and b in trees_by_row[bottom]:
                count += 1

    return count


def part2(tree_map: list[list[str]], N: int, M: int) -> int:
    trees_set = set()
    squares_set = set()

    for r, row in enumerate(tree_map):
        for c, cell in enumerate(row):
            if cell == TREE:
                trees_set.add((r, c))

    for tree1, tree2 in combinations(trees_set, 2):
        tree1_row, tree1_col = tree1
        tree2_row, tree2_col = tree2

        d_row, d_col = tree2_row - tree1_row, tree2_col - tree1_col
        left_vec, right_vec = (-d_col, d_row), (d_col, -d_row)

        for r_d_row, r_d_col in left_vec, right_vec:
            tree3 = (tree1_row + r_d_row, tree1_col + r_d_col)
            tree4 = (tree2_row + r_d_row, tree2_col + r_d_col)

            if not is_valid_pos(tree3, N, M) or not is_valid_pos(tree4, N, M):
                continue

            if not tree3 in trees_set or not tree4 in trees_set:
                continue

            squares_set.add(tuple(sorted([tree1, tree2, tree3, tree4])))

    return len(squares_set)


if __name__ == "__main__":
    sys.stdin = open("input.txt", "r", encoding="utf-8")
    tree_map = [list(line.rstrip("\n")) for line in sys.stdin]
    N = len(tree_map)
    M = len(tree_map[0])
    print(part1(tree_map, N, M))
    print(part2(tree_map, N, M))
