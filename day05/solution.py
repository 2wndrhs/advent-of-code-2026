import sys


def press(button: str, value: int) -> int:
    if len(button) == 1:  # A
        if value == 0:
            return int(button)
        return int(f"{value}{button}")

    if button[0] == "*":  # *A
        return value * int(button[1])

    if button[0] == "/":  # /A
        return value // int(button[1])

    if button[1:-1] == "->":  # A->B
        return int(str(value).replace(button[0], button[-1]))

    if button == "oct":  # oct
        return int(f"{value:o}")

    if button == "bksp":  # bksp
        if len(str(value)) == 1:
            return 0
        return int(str(value)[:-1])

    return 0


def part1(buttons: list[str]) -> int:
    candidates = []
    result_set = set()

    def dfs(path):
        if len(path) == 3:
            candidates.append(path)
            return

        for button in buttons:
            candidates.append(path + [button])
            dfs(path + [button])

    dfs([])

    for candidate in candidates:
        value = 0
        for button in candidate:
            value = press(button, value)

        result_set.add(value)

    return sum(result_set)


def part2(buttons: list[str]):
    result_set = set()
    stack = [0]

    while stack:
        value = stack.pop()
        for button in buttons:
            new_value = press(button, value)
            if len(str(new_value)) > 4 or new_value in result_set:
                continue

            result_set.add(new_value)
            stack.append(new_value)

    return sum(result_set)


if __name__ == "__main__":
    sys.stdin = open("input.txt", "r", encoding="utf-8")
    buttons = [button.strip("[]") for button in input().split(" ")]
    print(part1(buttons))
    print(part2(buttons))
