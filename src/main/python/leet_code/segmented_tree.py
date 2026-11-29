class SegmentedTree:

    def __init__(self, arr: list[int]):
        self.n = len(arr)
        self.tree = [0] * (4 * self.n)
        for i in range(self.n):
            self.update(i, arr[i], 1)

    def _left(self, idx: int) -> int:
        return idx * 2

    def _right(self, idx: int) -> int:
        return idx * 2 + 1

    def update(
        self,
        idx: int,
        val: int,
        tree_index: int = 1,
        cur_left: int = 0,
        cur_right: int = -1,
    ) -> None:
        if cur_right == -1:
            cur_right = self.n - 1

        # make sure we reach leaf node when the left interval equals right interval and return the value located in the tree
        if cur_left == cur_right and cur_left == idx:
            self.tree[tree_index] = val
            return

        # compute value of the midpoint where we cut the segment in half
        tree_mid = (cur_left + cur_right) // 2
        # remember n * 2 is left child node and n * 2 + 1 is the right child node
        if idx <= tree_mid:
            self.update(idx, val, self._left(tree_index), cur_left, tree_mid)
        else:
            self.update(idx, val, self._right(tree_index), tree_mid + 1, cur_right)
        # after updating the values, compute the new value for the node
        self.tree[tree_index] = max(
            self.tree[self._left(tree_index)], self.tree[self._right(tree_index)]
        )

    def query(
        self,
        query_left: int,
        query_right: int,
        tree_index: int = 1,
        cur_left: int = 0,
        cur_right: int = -1,
    ) -> int:
        if cur_right == -1:
            cur_right = self.n - 1

        # if our current left interval is greater than the queried right interval it means we are out of range
        # similarly, if the current right interval is less than the queried left interval we are out of range and in both cases return 0
        if cur_left > query_right or cur_right < query_left:
            return 0
        # check if we are in range, if we are return the current interval
        elif query_left <= cur_left and cur_right <= query_right:
            return self.tree[tree_index]
        # this means part of our interval is in range but part of our interval is not in range, we must therefore query both children
        mid = (cur_left + cur_right) // 2
        return max(
            self.query(query_left, query_right, self._left(tree_index), cur_left, mid),
            self.query(
                query_left, query_right, self._right(tree_index), mid + 1, cur_right
            ),
        )


def range_max(arr: list[int], operations: list[list[int]]) -> list[int]:
    tree = SegmentedTree(arr)
    # The first element is a number denoting a query or update operation, 1 will denote a query and 2 an update operation.
    result = []

    for operation, *args in operations:
        if operation == 1:
            result.append(tree.query(*args))
        elif operation == 2:
            tree.update(*args)

    return result


def test_range_max():
    assert range_max(
        arr=[1, 2, 3, 4, 5], operations=[[1, 0, 4], [2, 4, 7], [1, 1, 4]]
    ) == [5, 7]
