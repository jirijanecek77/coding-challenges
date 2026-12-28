import operator
from functools import reduce
from itertools import starmap, combinations, pairwise

from advent.utils import Point

filename = "data/aoc_09.txt"

test_data = [
    "7,1",
    "11,1",
    "11,7",
    "9,7",
    "9,5",
    "2,5",
    "2,3",
    "7,3",
]


def read_data(lines) -> list[Point]:
    return list(Point(*map(int, line.split(","))) for line in lines)


def square(points: tuple[Point, ...]) -> int:
    return reduce(operator.mul, starmap(lambda a, b: abs(a - b) + 1, zip(*points)))


def is_point_in_polygon(point: Point, edges: list[tuple[Point, Point]]) -> bool:
    inside = False
    px, py = point.x, point.y

    for p1, p2 in edges:
        if p1.y == p2.y:
            if py == p1.y and min(p1.x, p2.x) <= px <= max(p1.x, p2.x):
                return True
        elif p1.x == p2.x:
            min_y = min(p1.y, p2.y)
            max_y = max(p1.y, p2.y)

            if px == p1.x and min_y <= py <= max_y:
                return True
            if min_y <= py < max_y and px < p1.x:
                inside = not inside

    return inside


def calculate1(points: list[Point]) -> int:
    return max(map(square, combinations(points, 2)))


def calculate2(points: list[Point]) -> int:
    edges = list(pairwise(points + points[0:1]))

    def is_valid(i: int, j: int) -> bool:
        p1 = points[i]
        p2 = points[j]
        min_x, max_x = min(p1.x, p2.x), max(p1.x, p2.x)
        min_y, max_y = min(p1.y, p2.y), max(p1.y, p2.y)

        for a, b in edges:
            if a.x == b.x:
                edge_min_y, edge_max_y = min(a.y, b.y), max(a.y, b.y)
                if min_x < a.x < max_x and max(min_y, edge_min_y) < min(
                    max_y, edge_max_y
                ):
                    return False
            else:
                edge_min_x, edge_max_x = min(a.x, b.x), max(a.x, b.x)
                if min_y < a.y < max_y and max(min_x, edge_min_x) < min(
                    max_x, edge_max_x
                ):
                    return False

        center = Point((min_x + max_x) / 2, (min_y + max_y) / 2)
        return is_point_in_polygon(center, edges)

    result = 0
    n = len(points)
    for i in range(n):
        for j in range(i + 1, n):
            area = square((points[i], points[j]))
            if area > result and is_valid(i, j):
                result = area
    return result


def solve_01():
    assert calculate1(read_data(test_data)) == 50
    with open(filename) as file:
        res = calculate1(read_data(file.read().strip().splitlines()))
        print(res)


def solve_02():
    assert calculate2(read_data(test_data)) == 24
    with open(filename) as file:
        res = calculate2(read_data(file.read().strip().splitlines()))
        print(res)


if __name__ == "__main__":
    solve_02()
