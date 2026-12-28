import heapq
from collections import deque

from advent.utils import (
    Position,
    move_up,
    move_down,
    move_left,
    move_right,
    Direction,
    move,
)

filename = "data/aoc_10.txt"

TEST_DATA = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################"""


def calculate_path(paths: set[Position], start: Position, end: Position) -> int:
    visited = set()
    visited.add(start)
    queue = deque([(0, start)])

    while queue:
        dist, pos = queue.popleft()

        for new_pos in (
            move_up(pos),
            move_down(pos),
            move_left(pos),
            move_right(pos),
        ):
            if pos == end:
                return dist

            if new_pos in paths and new_pos not in visited:
                visited.add(new_pos)
                queue.append((dist + 1, new_pos))

    raise ValueError("No path found")


def calculate_paths1(
    paths: set[Position], robots: tuple[Position], shelters: tuple[Position]
) -> int:
    return sum(
        calculate_path(paths, start, end) for start, end in zip(robots, shelters)
    )


def calculate_distances_to_shelters(
    paths: set[Position], shelters: tuple[Position]
) -> list[dict[Position, int]]:
    distances: list[dict[Position, int]] = []

    for shelter in shelters:
        dists = {shelter: 0}
        queue = deque([shelter])

        while queue:
            curr = queue.popleft()
            next_d = dists[curr] + 1
            for direction in Direction:
                nxt = move(curr, direction)
                if nxt in paths and nxt not in dists:
                    dists[nxt] = next_d
                    queue.append(nxt)
        distances.append(dists)
    return distances


def calculate_paths2(
    paths: set[Position], robots: tuple[Position], shelters: tuple[Position]
) -> int:
    shelter_distances = calculate_distances_to_shelters(paths, shelters)
    distances = {robots: 0}
    queue = [(0, 0, robots)]

    while queue:
        _, dist, positions = heapq.heappop(queue)

        if positions == shelters:
            return dist

        if dist > distances.get(positions, float("inf")):
            continue

        for direction in Direction:
            new_positions = tuple(
                new_pos if (new_pos := move(pos, direction)) in paths else pos
                for pos in positions
            )

            new_dist = dist + 1
            new_score = max(
                distance[pos1] + new_dist
                for distance, pos1 in zip(shelter_distances, new_positions)
            )
            if new_dist < distances.get(new_positions, float("inf")):
                distances[new_positions] = new_dist
                heapq.heappush(
                    queue,
                    (new_score, new_dist, new_positions),
                )

    raise ValueError("No path found")


def count_paths(lines: list[str], part: int) -> int:
    result = 1
    collect_data = True

    paths = set()
    robots = []
    shelters = []
    row = 1
    for line in lines[1:]:
        if line == "":
            continue

        if len(set(line)) == 1:
            collect_data = not collect_data

        if collect_data:
            for col, char in enumerate(line):
                if line[col] == "#":
                    continue
                paths.add(Position(row, col))
                if char == "S":
                    shelters.append(Position(row, col))
                if char == "@":
                    robots.append(Position(row, col))
            row += 1
        else:
            result *= (
                calculate_paths1(paths, tuple(robots), tuple(shelters))
                if part == 1
                else calculate_paths2(paths, tuple(robots), tuple(shelters))
            )
            paths = set()
            robots = []
            shelters = []
            row = 1

    return result


def solve1():
    assert count_paths(TEST_DATA.splitlines(), part=1) == 48384

    with open(filename) as file:
        res = count_paths(file.read().strip().splitlines(), part=1)
        print(res)


def solve2():
    assert count_paths(TEST_DATA.splitlines(), part=2) == 21 * 16 * 34

    with open(filename) as file:
        res = count_paths(file.read().strip().splitlines(), part=2)
        print(res)


if __name__ == "__main__":
    solve2()
