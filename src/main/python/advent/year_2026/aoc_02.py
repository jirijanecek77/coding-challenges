from itertools import pairwise

filename = "data/aoc_02.txt"


def track_robot1(instructions: str) -> int:
    indices = {ch: i for i, ch in enumerate("roygbv")}
    return sum(
        (indices[b] - indices[a] - 1) % 6 + 1 for a, b in pairwise("r" + instructions)
    )


def track_robot2(instructions: str) -> int:
    indices = {ch: i for i, ch in enumerate("rvbgyo")}
    sorted_instructions = sorted(instructions, key=lambda x: indices[x])
    return track_robot1("".join(sorted_instructions))


def solve_01():
    assert track_robot1("obbvb") == 16
    with open(filename) as file:
        res = track_robot1(file.readline())
        print(res)


def solve_02():
    assert track_robot2("rybryb") == 32
    with open(filename) as file:
        res = track_robot2(file.readline())
        print(res)


if __name__ == "__main__":
    solve_02()
