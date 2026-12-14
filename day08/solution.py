import sys
from pathlib import Path
from functools import cache


def part1(seed: str, password_start: int, password_length: int) -> str:
    # 문자열의 N번째 글자부터 시작하는 N개의 글자를 찾고, 그 글자들을 역순으로 문자열 끝에 복사해 붙임
    def expand(string: str, step: int) -> str:
        return string + string[step - 1 : 2 * step - 1][::-1]

    password = seed
    step = 1
    while len(password) < password_start + password_length - 1:
        password = expand(password, step)
        step += 1

    return password[password_start - 1 : password_start - 1 + password_length]


def part2(seed: str, password_start: int, password_length: int) -> str:
    @cache
    def get_char(position: int) -> str:
        if position <= len(seed):
            return seed[position - 1]

        step = get_step(position)
        prev_seed_length = len(seed) + (step - 1) * step // 2

        offset = position - prev_seed_length - 1
        original_position = 2 * step - 1 - offset  # 복사되기 전의 위치

        return get_char(original_position)

    @cache
    # 해당 포지션의 문자가 어느 step에서 추가되었나
    def get_step(position: int) -> int:
        left = 1
        right = 100_000_000_000

        while left <= right:
            mid = (left + right) // 2
            seed_length = len(seed) + mid * (mid + 1) // 2

            if (
                position <= seed_length
            ):  # 더 작은 step에서도 해당 position의 문자가 존재하는 것이 가능한지 탐색
                right = mid - 1
            else:  # 더 큰 step에서도 해당 position의 문자가 존재하는 것이 가능한지 탐색
                left = mid + 1

        return left

    return "".join(
        [
            get_char(position)
            for position in range(password_start, password_start + password_length)
        ]
    )


if __name__ == "__main__":
    sys.stdin = open(Path(__file__).with_name("input.txt"), encoding="utf-8")
    seed = input().split(" ")[1]
    password_start = int(input().split(" ")[2])
    password_length = int(input().split(" ")[2])
    print(part1(seed, password_start, password_length))
    print(part2(seed, password_start + 100_000_000_000_000, password_length))
