from itertools import batched

filename = "data/aoc_04.txt"


def matches(instruction: str, step: int) -> bool:
    instruction += "?" * (step - len(instruction) % step)
    batches = tuple(batched(instruction, step))
    for i in range(step):
        if len(set(batch[i] for batch in batches if batch[i] != "?")) > 1:
            return False
    return True


def count(instruction: str) -> int:
    n = len(instruction)

    for i in range(1, n + 1):
        if matches(instruction, i):
            return i
    return 0


def count_instructions(instructions: list[str]) -> int:
    return sum(map(count, instructions))


def solve_01():
    assert (
        count_instructions(
            [
                "rgbrgbrgbr",
                "?rv",
                "o??v???y",
                "??bg?v??",
                "??b?????",
                "???",
            ]
        )
        == 16
    )
    with open(filename) as file:
        res = count_instructions(list(file.read().strip().splitlines()))
        print(res)


def solve_02():
    assert (
        count("rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r")
        == 16
    )
    with open(filename) as file:
        res = count("".join(file.read().strip().splitlines()))
        print(res)


if __name__ == "__main__":
    solve_01()
