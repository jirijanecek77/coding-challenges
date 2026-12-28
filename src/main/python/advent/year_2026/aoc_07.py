from collections import defaultdict

filename = "data/aoc_07.txt"


def parse(data: list[str]) -> dict[str, list[tuple[str, ...]]]:
    result = defaultdict(list)

    for instruction in data:
        key, value = instruction.split(" is ")
        parts = value.split(" ")
        result[key].append(tuple(parts))
        if "from" in value:
            result[parts[2]].append(
                (
                    f"{",".join(map(str, map(lambda e: -e, map(int, parts[0].split(",")))))}",
                    "from",
                    key,
                )
            )
        # if "between" in value:
        #     result[parts[3]].append(("add", key, parts[1]))
        #     result[parts[1]].append(("sub", parts[3], key))

    # new_result = defaultdict(list)
    # for key, instructions in result.items():
    #     b_instr = [
    #         instruction for instruction in instructions if "between" in instruction
    #     ]
    #     counter = Counter(chain.from_iterable([[b_i[1], b_i[3]] for b_i in b_instr]))
    #     common = counter.most_common()
    #     if common and common[0][1] == 2:
    #         new_result[common[1][0]].append(("eq", common[2][0]))
    #         new_result[common[2][0]].append(("eq", common[1][0]))
    #
    # for key, instructions in new_result.items():
    #     result[key].extend(instructions)
    return result


def i_from(instruction: str, coord: tuple[int, int]) -> tuple[int, int]:
    x, y = map(int, instruction.split(","))
    return coord[0] + x, coord[1] + y


def i_between(coord1: tuple[int, int], coord2: tuple[int, int]) -> tuple[int, int]:
    return (coord1[0] + coord2[0]) // 2, (coord1[1] + coord2[1]) // 2


def i_sub(coord1: tuple[int, int], coord2: tuple[int, int]) -> tuple[int, int]:
    return coord1[0] - 2 * (coord2[0] - coord1[0]), coord1[1] - 2 * (
        coord2[1] - coord1[1]
    )


def test_i_sub():
    assert i_sub((0, 0), (1, 1)) == (-2, -2)
    assert i_sub((0, 0), (2, 2)) == (-4, -4)


def i_add(coord1: tuple[int, int], coord2: tuple[int, int]) -> tuple[int, int]:
    return coord1[0] + 2 * (coord2[0] - coord1[0]), coord1[1] + 2 * (
        coord2[1] - coord1[1]
    )


def test_i_add():
    assert i_add((0, 0), (1, 1)) == (2, 2)
    assert i_add((0, 0), (2, 2)) == (4, 4)


def find1(target: str, data: list[str]) -> tuple[int, int]:
    instructions = parse(data)

    def dfs(key: str, visited: set[str]) -> tuple[int, int]:
        for instruction in instructions[key]:
            if instruction[0] == "at":
                return tuple(map(int, instruction[1].split(",")))

            elif instruction[1] == "from":
                new_key = instruction[2]
                if new_key not in visited:
                    visited.add(new_key)
                    return i_from(instruction[0], dfs(new_key, visited))

            elif instruction[0] == "between":
                key1 = instruction[1]
                key2 = instruction[3]
                if key1 not in visited and key2 not in visited:
                    visited.add(key1)
                    visited.add(key2)
                    return i_between(dfs(key1, visited), dfs(key2, visited))

        raise ValueError("Invalid instruction")

    return dfs(target, set())


def find2(target: str, data: list[str]) -> tuple[int, int]:
    instructions = parse(data)

    def dfs(key: str, visited: list[str]) -> tuple[int, int] | None:
        offer = instructions[key]
        for instruction in offer:
            print(key, instruction)
            if instruction[0] == "at":
                return tuple(map(int, instruction[1].split(",")))

            elif instruction[1] == "from":
                new_key = instruction[2]
                if new_key not in visited:
                    res = dfs(new_key, visited + [new_key])
                    if res:
                        return i_from(instruction[0], res)

            elif instruction[0] == "eq":
                new_key = instruction[1]
                if new_key not in visited:
                    res = dfs(new_key, visited + [new_key])
                    if res:
                        return res

            elif instruction[0] == "between":
                key1 = instruction[1]
                key2 = instruction[3]
                if key1 not in visited and key2 not in visited:
                    res1 = dfs(key1, visited + [key1])
                    res2 = dfs(key2, visited + [key1, key2]) if res1 else None
                    if res1 and res2:
                        return i_between(res1, res2)

            elif instruction[0] == "sub":
                key1 = instruction[1]
                key2 = instruction[2]
                if key1 not in visited and key2 not in visited:
                    res1 = dfs(key1, visited + [key1])
                    res2 = dfs(key2, visited + [key1, key2]) if res1 else None
                    if res1 and res2:
                        return i_sub(res1, res2)

            elif instruction[0] == "add":
                key1 = instruction[1]
                key2 = instruction[2]
                if key1 not in visited and key2 not in visited:
                    res1 = dfs(key1, visited + [key1])
                    res2 = dfs(key2, visited + [key1, key2]) if res1 else None
                    if res1 and res2:
                        return i_add(res1, res2)

        return None

    return dfs(target, []) or (0, 0)


def solve_01():
    assert find1(
        "SHOVEL",
        [
            "A is at 10606,13707",
            "B is +17,-161 from A",
            "C is -91,+60 from D",
            "E is at 10379,13888",
            "G is +0,-0 from H",
            "SHOVEL is between F and C",
            "F is at 9960,13817",
            "D is between E and B",
        ],
    ) == (10185, 13797)
    with open(filename) as file:
        res = find1("SHOVEL", file.read().strip().splitlines())
        print(res)


def solve_02():
    with open(filename) as file:
        res = find2("X", file.read().strip().splitlines())
        print(res)


if __name__ == "__main__":
    solve_02()
