import time

from advent.utils import (
    Position,
    Direction,
    move,
    turn_right,
    is_in_matrix,
    OrientedPosition,
)

filename = "data/aoc_06.txt"

test_data = [
    "....#.....",
    ".........#",
    "..........",
    "..#.......",
    ".......#..",
    "..........",
    ".#..^.....",
    "........#.",
    "#.........",
    "......#...",
]


def read_data(lines):
    obstacles = set()
    position = None
    n = len(lines)
    for row, line in enumerate(lines):
        for col, ch in enumerate(line):
            if ch == "#":
                obstacles.add(Position(row, col))
            elif ch == "^":
                position = Position(row, col)
    return obstacles, OrientedPosition(position, Direction.UP), n


def walk(obstacles: set[Position], pos: OrientedPosition, n: int):
    visited = set()
    while is_in_matrix(pos.position, n):
        if pos in visited:
            return visited, True
        visited.add(pos)

        direction = pos.direction
        next_position = move(pos.position, direction)
        while next_position in obstacles:
            direction = turn_right(direction)
            next_position = move(pos.position, direction)
        pos = OrientedPosition(next_position, direction)

    return visited, False


def calculate1(obstacles, start: OrientedPosition, n: int) -> int:
    visited, _ = walk(obstacles, start, n)
    return len({op.position for op in visited})


def calculate2(obstacles, start: OrientedPosition, n: int) -> int:
    visited, _ = walk(obstacles, start, n)
    candidates = {op.position for op in visited}

    return sum(walk(obstacles | {c}, start, n)[1] for c in candidates)


def solve_01():
    assert calculate1(*read_data(test_data)) == 41
    assert calculate2(*read_data(test_data)) == 6

    with open(filename) as file:
        start = time.perf_counter()

        # print(calculate1(*read_data(file.readlines())))
        print(calculate2(*read_data(file.readlines())))

        print(f"Elapsed time: {time.perf_counter() - start}")


if __name__ == "__main__":
    solve_01()
