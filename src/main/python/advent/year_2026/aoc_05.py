from collections import deque

filename = "data/aoc_05.txt"


def apply(button: str, num: int) -> int:
    match button:
        case "[oct]":
            return int(oct(num)[2:])
        case "[bksp]":
            return num // 10
        case _ if button.startswith("[*"):
            return num * int(button[2:-1])
        case _ if button.startswith("[/"):
            return num // int(button[2:-1])
        case _ if "->" in button:
            return int(str(num).replace(*button[1:-1].split("->", 1)))
        case _:
            return num * 10 + int(button[1:-1])


def test_apply():
    assert apply("[oct]", 123) == 173
    assert apply("[1]", 123) == 1231
    assert apply("[bksp]", 123) == 12
    assert apply("[*9]", 10) == 90
    assert apply("[/2]", 11) == 5
    assert apply("[1->9]", 10) == 90
    assert apply("[oct]", 0) == 0
    assert apply("[1]", 0) == 1
    assert apply("[bksp]", 0) == 0
    assert apply("[*9]", 0) == 0
    assert apply("[/2]", 0) == 0
    assert apply("[1->9]", 0) == 0


def count_combinations_1(data: str) -> int:
    buttons = data.split(" ")
    visited = {0}

    queue = deque([(0, 0)])

    while queue:
        node, n = queue.popleft()
        for button in buttons:
            new_node = apply(button, node)
            if new_node not in visited and n < 3:
                visited.add(new_node)
                queue.append((new_node, n + 1))

    return sum(visited)


def count_combinations_2(data: str) -> int:
    buttons = data.split(" ")
    visited = {0}

    queue = deque([0])

    while queue:
        node = queue.popleft()
        for button in buttons:
            new_node = apply(button, node)
            if new_node not in visited and new_node <= 9999:
                visited.add(new_node)
                queue.append(new_node)

    return sum(visited)


def solve_01():
    assert count_combinations_1("[9] [*9] [/2] [1->9] [oct] [bksp]") == 4268
    with open(filename) as file:
        res = count_combinations_1(file.read().strip())
        print(res)


def solve_02():
    assert count_combinations_2("[9] [*9] [/2] [1->9] [oct] [bksp]") == 35332647
    with open(filename) as file:
        res = count_combinations_2(file.read().strip())
        print(res)


if __name__ == "__main__":
    solve_01()
