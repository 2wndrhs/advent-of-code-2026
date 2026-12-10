import sys
from collections import defaultdict, deque


def part1(graph: dict[int, list[int]]) -> int:
    border_lights = [(0, light) for light, others in graph.items() if len(others) < 4]
    distances = {}
    queue = deque(border_lights)

    while queue:
        distance, light = queue.popleft()
        if light not in distances:
            distances[light] = distance
            for other in graph[light]:
                queue.append((distance + 1, other))

    return max(distances, key=lambda light: distances[light])


def part2(N: int, graph: dict[int, list[int]]) -> tuple[int, int]:
    light1, light2, light3 = (47, 30), (29, 59), (56, 35)

    def bfs(start: int) -> dict[int, int]:
        distances = {}
        queue = deque([(0, start)])  # distance, light

        while queue:
            distance, light = queue.popleft()
            if light not in distances:
                distances[light] = distance
                for other in graph[light]:
                    queue.append((distance + 1, other))

        return distances

    def get_candidates(distances: dict[int, int]) -> set[tuple[int, int]]:
        candidates = set()  # 1, 2, 3번 전구까지의 거리를 만족하는 후보 좌표 집합
        light1_distance = distances[1]
        light1_row, light1_col = light1

        for dr in range(-light1_distance, light1_distance + 1):
            dc = light1_distance - abs(dr)
            candidates.add((light1_row + dr, light1_col + dc))
            candidates.add((light1_row + dr, light1_col - dc))

        for light_id, (row, col) in [(2, light2), (3, light3)]:
            candidates = {
                (r, c)
                for r, c in candidates
                if abs(row - r) + abs(col - c) == distances[light_id]
            }

        return candidates

    target_distances = bfs(2026)
    candidates_set = get_candidates(target_distances)

    corner_lights = [light for light, others in graph.items() if len(others) == 2]
    for corner_light in corner_lights:
        corner_candidates = get_candidates(bfs(corner_light))
        candidates_set = {
            (r, c)
            for r, c in candidates_set
            if any(
                abs(r - cr) + abs(c - cc) == target_distances[corner_light]
                for cr, cc in corner_candidates
            )
        }

    (target_position,) = candidates_set
    return target_position


if __name__ == "__main__":
    sys.stdin = open("input.txt", "r", encoding="utf-8")
    graph = defaultdict(list)
    for line in sys.stdin:
        light, others = line.strip().split("-")
        for other in others.split(","):
            graph[int(light)].append(int(other))
            graph[int(other)].append(int(light))

    N = int(len(graph) ** 0.5)

    print(part1(graph))
    print(part2(N, graph))
