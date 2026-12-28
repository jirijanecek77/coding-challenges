from collections import defaultdict

TEST_DATA = [
    "acc = acc + 48 if acc < 460",
    "acc = 1538 - acc",
    "acc = 2109 - acc if acc > 1055",
    "acc = acc + 513",
    "acc = acc + -8 if acc > 1554",
    "acc = 3937 - acc",
    "acc = 4773 - acc if acc > 2385",
    "acc = acc + 1 if acc > 2380",
    "acc = 4765 - acc if acc < 2382",
    "acc = acc + -1 if acc < 2384",
    "acc = 4769 - acc if acc < 2385",
    "acc = acc + -359",
]

filename = "data/aoc_11.txt"


def parse(instruction: str) -> list[str]:
    parts = instruction[6:].split(" ")
    return parts


def create_interval(start: int, end: int, op: str, val: int) -> tuple[int, int]:
    return (start + val, end + val) if op == "+" else (val - end, val - start)


def test_create_interval():
    assert create_interval(1, 10, "+", 5) == (6, 15)
    assert create_interval(1, 10, "-", 5) == (-5, 4)


def process_condition(
    start: int, end: int, op: str, val: int, condition_op: str, condition_val: int
) -> list[tuple[int, int]]:

    if condition_op == "<":
        if end < condition_val:
            return [create_interval(start, end, op, val)]
        elif start < condition_val <= end:
            return [
                create_interval(start, condition_val - 1, op, val),
                (condition_val, end),
            ]
        else:
            return [(start, end)]

    if start > condition_val:
        return [create_interval(start, end, op, val)]
    elif start <= condition_val < end:
        return [
            (start, condition_val),
            create_interval(condition_val + 1, end, op, val),
        ]
    else:
        return [(start, end)]


def test_process_condition():
    assert process_condition(0, 10, "+", 5, "<", -1) == [(0, 10)]
    assert process_condition(0, 10, "+", 5, "<", 6) == [(5, 10), (6, 10)]
    assert process_condition(0, 10, "+", 5, "<", 11) == [(5, 15)]
    assert process_condition(0, 10, "+", 5, "<", 0) == [(0, 10)]
    assert process_condition(0, 10, "+", 5, "<", 10) == [(5, 14), (10, 10)]

    assert process_condition(0, 10, "+", 5, ">", 6) == [(0, 6), (12, 15)]
    assert process_condition(0, 10, "+", 5, ">", -1) == [(5, 15)]
    assert process_condition(0, 10, "+", 5, ">", 11) == [(0, 10)]
    assert process_condition(0, 10, "+", 5, ">", 0) == [(0, 0), (6, 15)]
    assert process_condition(0, 10, "+", 5, ">", 10) == [(0, 10)]


def process1(start: int, instruction: list[list[str]]) -> int:
    n = len(instruction)

    def process(acc: int, i: int) -> int:
        if i == n:
            return acc

        parts = instruction[i]
        apply = (
            (acc < int(parts[6]) if parts[5] == "<" else acc > int(parts[6]))
            if len(parts) == 7
            else True
        )
        op = parts[1]
        val = int(parts[2]) if op == "+" else int(parts[0])
        return (
            process(val + acc if op == "+" else val - acc, i + 1)
            if apply
            else process(acc, i + 1)
        )

    return process(start, 0)


def process2(target: int, instruction: list[list[str]]) -> int:
    n = len(instruction)

    def process(
        intervals: dict[tuple[int, int], int], i: int
    ) -> dict[tuple[int, int], int]:
        if i == n:
            return intervals

        parts = instruction[i]
        op = parts[1]
        val = int(parts[2]) if op == "+" else int(parts[0])
        condition = (parts[5], int(parts[6])) if len(parts) == 7 else ()

        new_intervals = defaultdict(int)
        for (start, end), count in intervals.items():
            if condition:
                for interval in process_condition(start, end, op, val, *condition):
                    new_intervals[interval] += count
            else:
                new_intervals[create_interval(start, end, op, val)] += count

        return process(new_intervals, i + 1)

    result = process({(-float("inf"), float("inf")): 1}, 0)
    return sum(
        count for (start, end), count in result.items() if start <= target <= end
    )


def solve1():
    assert process1(2026, list(map(parse, TEST_DATA))) == 3545

    with open(filename) as file:
        res = process1(2026, list(map(parse, file.read().strip().splitlines())))
        print(res)


def solve2():
    assert process2(2026, list(map(parse, TEST_DATA))) == 40

    with open(filename) as file:
        res = process2(2026, list(map(parse, file.read().strip().splitlines())))
        print(res)


if __name__ == "__main__":
    solve2()
