import heapq
import operator
from collections import Counter
from functools import reduce

filename = "data/aoc_01.txt"


def most_common(ids: list[str]) -> int:
    counter = Counter(map(lambda e: int(e.strip()), ids))
    return reduce(
        operator.mul,
        map(lambda x: x[0], heapq.nlargest(3, counter.items(), key=lambda x: x[1])),
    )


def least_common(ids: list[str]) -> int:
    counter = Counter(map(lambda e: int(e.strip()), ids))
    return reduce(
        operator.mul,
        map(lambda x: x[0], heapq.nsmallest(3, counter.items(), key=lambda x: x[1])),
    )


def solve_01():
    assert (
        most_common(
            [
                "57",
                "57",
                "55",
                "57",
                "76",
                "78",
                "57",
                "45",
                "43",
                "78",
                "43",
                "76",
                "43",
                "78",
                "57",
                "45",
                "57",
                "76",
                "43",
                "43",
                "76",
            ],
        )
        == 186276
    )
    with open(filename) as file:
        res = most_common(file.readlines())
        print(res)


def solve_02():
    assert (
        least_common(
            [
                "57",
                "57",
                "55",
                "57",
                "76",
                "78",
                "57",
                "45",
                "43",
                "78",
                "43",
                "76",
                "43",
                "78",
                "57",
                "45",
                "57",
                "76",
                "43",
                "43",
                "76",
            ],
        )
        == 193050
    )
    with open(filename) as file:
        res = least_common(file.readlines())
        print(res)


if __name__ == "__main__":
    solve_02()
