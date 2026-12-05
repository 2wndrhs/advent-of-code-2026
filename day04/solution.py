import sys


def can_repeat(barcode: str, period: int) -> bool:
    for offset in range(period):
        color_set = set(barcode[offset::period]) - {"?"}
        if len(color_set) > 1:
            return False

    return True


def part1(barcodes: list[str]) -> int:
    result = 0

    for barcode in barcodes:
        for period in range(1, len(barcode) + 1):
            if can_repeat(barcode, period):
                result += period
                break

    return result


def part2(barcode: str) -> int:
    for period in range(1, len(barcode) + 1):
        if can_repeat(barcode, period):
            return period

    return len(barcode)


if __name__ == "__main__":
    sys.stdin = open("input.txt", "r", encoding="utf-8")
    barcodes = [line.rstrip("\n") for line in sys.stdin]
    print(part1(barcodes))
    print(part2("".join(barcodes)))
