import math
from collections import namedtuple
from enum import Enum
from typing import NamedTuple

Vector = tuple[int, ...]


class Direction(str, Enum):
    UP = "^"
    DOWN = "v"
    LEFT = "<"
    RIGHT = ">"


class Position(NamedTuple):
    row: int = 0
    col: int = 0

    def __repr__(self) -> str:
        return f"({self.row}, {self.col})"


Point = namedtuple("Point", ["x", "y"], defaults=(0, 0))
Point3D = namedtuple("Point3D", ["x", "y", "z"], defaults=(0, 0, 0))

OrientedPosition = namedtuple(
    "OrientedPosition",
    ["position", "direction"],
    defaults=(Position(0, 0), Direction.RIGHT),
)


def vector_sum(a: Vector, b: Vector) -> Vector:
    return tuple(map(sum, zip(a, b)))


def line_generator(lines):
    for line in lines:
        yield line.strip()


def get_vector(start: Position, end: Position) -> Vector:
    return end.row - start.row, end.col - start.col


def move(position: Position, direction: Direction, steps: int = 1) -> Position:
    direction_to_move_map = {
        Direction.UP: move_up,
        Direction.DOWN: move_down,
        Direction.LEFT: move_left,
        Direction.RIGHT: move_right,
    }
    return direction_to_move_map[direction](position, steps)


def move_to_position(position: Position, vector: Vector) -> Position:
    return Position(position.row + vector[0], position.col + vector[1])


def move_up(position: Position, steps: int = 1) -> Position:
    return Position(position.row - steps, position.col)


def move_down(position: Position, steps: int = 1) -> Position:
    return Position(position.row + steps, position.col)


def move_left(position: Position, steps: int = 1) -> Position:
    return Position(position.row, position.col - steps)


def move_right(position: Position, steps: int = 1) -> Position:
    return Position(position.row, position.col + steps)


def turn_right(direction: Direction) -> Direction:
    match direction:
        case Direction.UP:
            return Direction.RIGHT
        case Direction.RIGHT:
            return Direction.DOWN
        case Direction.DOWN:
            return Direction.LEFT
        case Direction.LEFT:
            return Direction.UP


def is_in_matrix(position: Position, n: int) -> bool:
    return 0 <= position.row < n and 0 <= position.col < n


def distance(p1: Position, p2: Position) -> float:
    return math.sqrt((p1.row - p2.row) ** 2 + (p1.col - p2.col) ** 2)


def get_symmetries(matrix: list[list[int]]):
    """Returns 8 symmetries of a matrix - 4 rotations x 2 reflections"""

    m = matrix
    for _ in range(4):
        yield m
        yield [row[::-1] for row in m]
        m = [list(col) for col in zip(*m[::-1])]
