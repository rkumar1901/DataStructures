class SnapshotArray:

    def __init__(self, length: int):
        self.snap_id = 0
        self.history = [[] for _ in range(length)]

    def set(self, index: int, val: int) -> None:
        if self.history[index] and self.history[index][-1][0] == self.snap_id:
            self.history[index][-1] = (self.snap_id, val)
        else:
            self.history[index].append((self.snap_id, val))

    def snap(self) -> int:
        self.snap_id += 1
        return self.snap_id - 1

    def get(self, index: int, snap_id: int) -> int:
        history = self.history[index]

        left = 0
        right = len(history) - 1
        result = 0

        while left <= right:
            mid = (left + right) // 2

            if history[mid][0] <= snap_id:
                result = history[mid][1]
                left = mid + 1
            else:
                right = mid - 1

        return result
        


# Your SnapshotArray object will be instantiated and called as such:
# obj = SnapshotArray(length)
# obj.set(index,val)
# param_2 = obj.snap()
# param_3 = obj.get(index,snap_id)