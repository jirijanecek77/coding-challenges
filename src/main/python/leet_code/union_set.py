import heapq
from collections import defaultdict


class UnionSet:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.size = [1] * n

    def __repr__(self) -> str:
        return ",".join(str(x) for x in self.parent)

    def find(self, i: int) -> int:
        if self.parent[i] != i:
            self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def union(self, i: int, j: int) -> bool:
        root_i = self.find(i)
        root_j = self.find(j)

        if root_i == root_j:
            return False

        if self.size[root_i] < self.size[root_j]:
            root_i, root_j = root_j, root_i

        self.parent[root_j] = root_i
        self.size[root_i] += self.size[root_j]
        return True


# https://leetcode.com/problems/number-of-provinces/description/
def findCircleNum(is_connected: list[list[int]]) -> int:
    n = len(is_connected)
    union_set = UnionSet(n)

    for i in range(n):
        for j in range(i + 1, n):
            if is_connected[i][j] == 1:
                union_set.union(i, j)

    return sum(union_set.parent[i] == i for i in range(n))


def test_findCircleNum():
    assert (
        findCircleNum(
            is_connected=[
                [1, 1, 1, 0, 1, 1, 1, 0, 0, 0],
                [1, 1, 0, 0, 0, 0, 0, 1, 0, 0],
                [1, 0, 1, 0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 1, 1, 0, 0, 0, 1, 0],
                [1, 0, 0, 1, 1, 0, 0, 0, 0, 0],
                [1, 0, 0, 0, 0, 1, 0, 0, 0, 0],
                [1, 0, 0, 0, 0, 0, 1, 0, 1, 0],
                [0, 1, 0, 0, 0, 0, 0, 1, 0, 1],
                [0, 0, 0, 1, 0, 0, 1, 0, 1, 1],
                [0, 0, 0, 0, 0, 0, 0, 1, 1, 1],
            ]
        )
        == 1
    )


# https://leetcode.com/problems/power-grid-maintenance/description/
def processQueries(
    c: int, connections: list[list[int]], queries: list[list[int]]
) -> list[int]:
    disjoint_sets = UnionSet(c + 1)

    for conn in connections:
        disjoint_sets.union(conn[0], conn[1])

    heaps = {}
    for i in range(1, c + 1):
        group = disjoint_sets.find(i)
        if group not in heaps:
            heaps[group] = []
        heaps[group].append(i)
    for connected_stations in heaps.values():
        heapq.heapify(connected_stations)

    online_stations = [True] * (c + 1)

    output = []
    for command, station in queries:
        if command == 1:
            if online_stations[station]:
                output.append(station)
            else:
                group = disjoint_sets.find(station)
                connected_stations = heaps.get(group, [])
                while connected_stations and not online_stations[connected_stations[0]]:
                    heapq.heappop(connected_stations)
                output.append(connected_stations[0] if connected_stations else -1)
        if command == 2:
            online_stations[station] = False
    return output


def test_processQueries():
    assert processQueries(1, [], [[1, 1], [2, 1], [2, 1], [2, 1], [2, 1]]) == [1]
    assert processQueries(
        c=5,
        connections=[[1, 2], [2, 3], [3, 4], [4, 5]],
        queries=[[1, 3], [2, 1], [1, 1], [2, 2], [1, 2]],
    ) == [3, 2, 3]


def partitionLabels(s: str) -> list[int]:
    last_occurence = {c: i for i, c in enumerate(s)}
    start, end = 0, 0
    result = []
    for i, c in enumerate(s):
        end = max(end, last_occurence[c])
        if i == end:
            result.append(end - start + 1)
            start = end + 1
    return result


def test_partitionLabels():
    assert partitionLabels("ababcbacadefegdehijhklij") == [9, 7, 8]


class IslandsUnionSet(UnionSet):

    def __init__(self, n: int):
        super().__init__(n)
        self.island_value = defaultdict(int)

    def union(self, i: int, j: int) -> bool:
        root_i = self.find(i)
        root_j = self.find(j)

        result = super().union(i, j)

        if result:
            new_root = self.find(root_i)
            old_root = root_j if new_root == root_i else root_i
            self.island_value[new_root] += self.island_value[old_root]
        return result


def countIslands(grid: list[list[int]], k: int) -> int:
    rows = len(grid)
    cols = len(grid[0])
    dsu = IslandsUnionSet(rows * cols)

    for row in range(rows):
        for col in range(cols):
            if grid[row][col] > 0:
                dsu.island_value[row * cols + col] = grid[row][col]

    for row in range(rows):
        for col in range(cols):
            if grid[row][col] == 0:
                continue
            current_idx = row * cols + col
            if row > 0 and grid[row - 1][col] > 0:
                dsu.union(current_idx, (row - 1) * cols + col)
            if col > 0 and grid[row][col - 1] > 0:
                dsu.union(current_idx, row * cols + col - 1)

    return sum(
        dsu.island_value[i] % k == 0
        for i in range(rows * cols)
        if dsu.find(i) == i and grid[i // cols][i % cols] > 0
    )


def test_countIslands():
    assert (
        countIslands(
            grid=[
                [0, 2, 1, 0, 0],
                [0, 5, 0, 0, 5],
                [0, 0, 1, 0, 0],
                [0, 1, 4, 7, 0],
                [0, 2, 0, 0, 8],
            ],
            k=5,
        )
        == 2
    )


def friendRequests(
    n: int, restrictions: list[list[int]], requests: list[list[int]]
) -> list[bool]:
    # https://leetcode.com/problems/process-restricted-friend-requests
    friends = UnionSet(n)

    result = []
    for i, j in requests:
        root_i = friends.find(i)
        root_j = friends.find(j)

        if root_i == root_j:
            result.append(True)
        else:
            result.append(False)
            for u, v in restrictions:
                root_u = friends.find(u)
                root_v = friends.find(v)

                if (root_u == root_i and root_v == root_j) or (
                    root_u == root_j and root_v == root_i
                ):
                    break
            else:
                result[-1] = True
                friends.union(i, j)

    return result


def test_friendRequests():
    assert friendRequests(
        n=5,
        restrictions=[[0, 1], [1, 2], [2, 3]],
        requests=[[0, 4], [1, 2], [3, 1], [3, 4]],
    ) == [True, False, True, False]
