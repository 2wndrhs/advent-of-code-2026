from collections import defaultdict
from fractions import Fraction
import sys
from functools import cache


def part1(
    location_infos: dict[str, dict[str, str | tuple[int, int]]],
) -> tuple[int, int]:

    @cache
    def get_coordinates(location: str) -> tuple[int, int]:
        if location_infos[location]["command"] == "at":
            coordinates = location_infos[location]["coordinates"]
            assert isinstance(coordinates, tuple)
            return coordinates

        elif location_infos[location]["command"] == "from":
            location_from = location_infos[location]["location_from"]
            assert isinstance(location_from, str)
            coordinates = get_coordinates(location_from)
            d_coordinates = location_infos[location]["d_coordinates"]
            assert isinstance(d_coordinates, tuple)

            x, y = coordinates
            dx, dy = d_coordinates
            return x + dx, y + dy

        elif location_infos[location]["command"] == "between":
            start_location, end_location = (
                location_infos[location]["location_start"],
                location_infos[location]["location_end"],
            )
            assert isinstance(start_location, str)
            assert isinstance(end_location, str)

            start_coordinates, end_coordinates = get_coordinates(
                start_location
            ), get_coordinates(end_location)

            start_x, start_y = start_coordinates
            end_x, end_y = end_coordinates

            return (start_x + end_x) // 2, (start_y + end_y) // 2

        raise ValueError()

    return get_coordinates("SHOVEL")


def part2():
    pass


def get_location_infos(
    instructions: list[list[str]],
) -> dict[str, dict[str, str | tuple[int, int]]]:
    location_infos = {}

    for words in instructions:
        location = words[0]

        if words[2] == "at":
            coordinates = tuple(map(int, words[3].split(",")))
            location_infos[location] = {"command": "at", "coordinates": coordinates}

        elif words[3] == "from":
            location_from = words[4]
            d_coordinates = tuple(map(int, words[2].split(",")))
            location_infos[location] = {
                "command": "from",
                "location_from": location_from,
                "d_coordinates": d_coordinates,
            }

        elif words[2] == "between":
            location_start, location_end = words[3], words[5]
            location_infos[location] = {
                "command": "between",
                "location_start": location_start,
                "location_end": location_end,
            }

    return location_infos


if __name__ == "__main__":
    sys.stdin = open("input.txt", "r", encoding="utf-8")
    instructions = [line.rstrip("\n").split(" ") for line in sys.stdin]

    location_infos = get_location_infos(instructions)
    print(part1(location_infos))
