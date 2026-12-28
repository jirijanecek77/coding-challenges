filename = "data/aoc_03.txt"


def count_squares(data: list[str]) -> int:
    rows = len(data)
    cols = len(data[0])
    result = 0
    for row in range(rows):
        row_trees = []

        for col in range(cols):
            if data[row][col] == "#":
                for prev_col in row_trees:
                    next_row = row + col - prev_col
                    if (
                        next_row < rows
                        and data[next_row][col] == "#"
                        and data[next_row][prev_col] == "#"
                    ):
                        result += 1
                row_trees.append(col)

    return result


def count_squares_rotated(data: list[str]) -> int:
    rows = len(data)
    cols = len(data[0])
    result = 0
    seen = []

    for row in range(rows):
        for col in range(cols):
            if data[row][col] == "#":
                for prev_row, prev_col in seen:
                    diff_col = col - prev_col
                    diff_row = row - prev_row
                    if (
                        0 <= row + diff_col < rows
                        and 0 <= prev_row + diff_col < rows
                        and 0 <= col - diff_row < cols
                        and 0 <= prev_col - diff_row < cols
                        and data[prev_row + diff_col][prev_col - diff_row] == "#"
                        and data[row + diff_col][col - diff_row] == "#"
                    ):
                        result += 1
                seen.append((row, col))

    return result // 2


def solve_01():
    assert (
        count_squares(
            [
                "#.#.#",
                ".....",
                "#.#.#",
                ".....",
                "#.#.#",
            ]
        )
        == 5
    )
    with open(filename) as file:
        res = count_squares(list(file.read().strip().splitlines()))
        print(res)


def solve_02():
    assert (
        count_squares_rotated(
            [
                ".#...",
                "....#",
                ".....",
                "#....",
                "...#.",
            ]
        )
        == 1
    )
    with open(filename) as file:
        res = count_squares_rotated(list(file.read().strip().splitlines()))
        print(res)


if __name__ == "__main__":
    solve_02()
