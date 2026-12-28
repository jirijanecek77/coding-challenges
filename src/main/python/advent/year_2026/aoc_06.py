import math
import operator
from collections import defaultdict
from itertools import starmap

from advent.utils import get_symmetries

filename = "data/aoc_06.txt"


def create_graph(data: list[str]) -> defaultdict[int, list[int]]:
    graph = defaultdict(list)
    for line in data:
        node, children = line.split("-")

        node = int(node)
        children = list(map(int, children.split(",")))

        graph[node].extend(children)
        for ch in children:
            graph[ch].append(node)
    return graph


def fill_matrix(graph: dict[int, list[int]], n: int) -> list[list[int]]:
    matrix = [[0] * n for _ in range(n)]
    matrix[0][0] = next(node for node, edges in graph.items() if len(edges) == 2)
    visited = {matrix[0][0]}

    def find_neighbour(node1: int) -> int:
        new_node = next(filter(lambda x: x not in visited, graph[node1]))
        visited.add(new_node)
        return new_node

    def find_common_neighbour(node1: int, node2: int) -> int:
        set1 = set(filter(lambda x: x not in visited, graph[node1]))
        set2 = set(filter(lambda x: x not in visited, graph[node2]))
        new_node = set1.intersection(set2).pop()
        visited.add(new_node)
        return new_node

    for i in range(1, n):
        matrix[i][0] = find_neighbour(matrix[i - 1][0])
        matrix[0][i] = find_neighbour(matrix[0][i - 1])
        for col in range(1, i):
            matrix[i][col] = find_common_neighbour(
                matrix[i][col - 1], matrix[i - 1][col]
            )
        for row in range(1, i + 1):
            matrix[row][i] = find_common_neighbour(
                matrix[row - 1][i], matrix[row][i - 1]
            )
    return matrix


def find_in_matrix(matrix: list[list[int]], target: int) -> tuple[int, int]:
    for row in range(len(matrix)):
        for col in range(len(matrix)):
            if matrix[row][col] == target:
                return row, col
    raise ValueError("Target not found in matrix")


def find_middle(data: list[str]) -> int:
    graph = create_graph(data)
    n = int(math.sqrt(len(graph)))

    matrix = fill_matrix(graph, n)

    return matrix[n // 2][n // 2]


def find_target(
    data: list[str], mapping: list[tuple[int, int, int]], target: int
) -> tuple[int, int]:
    graph = create_graph(data)

    n = int(math.sqrt(len(graph)))

    for matrix in get_symmetries(fill_matrix(graph, n)):

        coordinate_trans = set(
            tuple(starmap(operator.sub, zip((dr, dc), find_in_matrix(matrix, node_id))))
            for node_id, dr, dc in mapping
        )
        if len(coordinate_trans) == 1:
            return tuple(
                starmap(
                    operator.add,
                    zip(find_in_matrix(matrix, target), coordinate_trans.pop()),
                )
            )

    raise ValueError("Solution not found")


def solve_01():
    assert (
        find_middle(
            [
                "7-8",
                "6-9,8",
                "1-4,6",
                "5-7,6,2",
                "9-2,4",
                "3-1",
                "8-3",
            ]
        )
        == 6
    )
    with open(filename) as file:
        res = find_middle(file.read().strip().splitlines())
        print(res)


def solve_02():
    assert find_target(
        [
            "7-8",
            "6-9,8",
            "1-4,6",
            "5-7,6,2",
            "9-2,4",
            "3-1",
            "8-3",
        ],
        mapping=[(1, 11, 20), (2, 10, 22), (3, 12, 20)],
        target=7,
    ) == (12, 22)

    with open(filename) as file:
        mapping = [(1, 47, 30), (2, 29, 59), (3, 56, 35)]
        res = find_target(file.read().strip().splitlines(), mapping, 2026)
        print(res)


if __name__ == "__main__":
    solve_02()
