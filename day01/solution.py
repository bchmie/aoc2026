from collections import Counter
from operator import itemgetter
from pathlib import Path


def read_input(filename: str) -> list[str]:
    input_path = Path(__file__).parent / filename
    with open(input_path) as f:
        return [line.strip() for line in f.readlines()]


def part1(filename: str) -> int:
    ids = read_input(filename)
    counter = Counter(ids)
    most_common_ids = [int(key) for key, val in counter.most_common(3)]
    a, b, c = most_common_ids
    return a * b * c


def part2(filename: str) -> int:
    ids = read_input(filename)
    counter = Counter(ids)
    least_common_ids = [
        int(key) for key, val in sorted(counter.items(), key=itemgetter(1))
    ][:3]
    a, b, c = least_common_ids
    return a * b * c


if __name__ == "__main__":
    result = part1("input.txt")
    print(f"Part 1, product of three most common IDs is: {result}")
    result = part2("input.txt")
    print(f"Part 2, product of three least common IDs is: {result}")
