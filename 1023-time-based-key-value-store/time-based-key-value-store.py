from collections import defaultdict

class TimeMap:

    def __init__(self):
        self.store = defaultdict(list)

    def set(self, key, value, timestamp):
        self.store[key].append((timestamp, value))

    def get(self, key, timestamp):

        values = self.store[key]

        left = 0
        right = len(values) - 1

        result = ""

        while left <= right:

            mid = (left + right) // 2

            if values[mid][0] == timestamp:
                return values[mid][1]

            elif values[mid][0] < timestamp:
                result = values[mid][1]
                left = mid + 1

            else:
                right = mid - 1

        return result
        


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)