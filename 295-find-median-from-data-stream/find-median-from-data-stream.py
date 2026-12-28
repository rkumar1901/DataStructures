class MedianFinder(object):

    def __init__(self):
        self.first = []
        self.second = []

    def addNum(self, num):
        heapq.heappush(self.first, -num)

        if len(self.first) > len(self.second) + 1:
            heapq.heappush(self.second, -heapq.heappop(self.first))

        if self.second and -self.first[0] > self.second[0]:
            heapq.heappush(self.second, -heapq.heappop(self.first))

        if len(self.first) < len(self.second):
            heapq.heappush(self.first, -heapq.heappop(self.second))


    def findMedian(self):
        if (len(self.first) + len(self.second)) % 2 == 0:
            return (-self.first[0] + self.second[0]) / 2.0

        else:
            return -self.first[0]



# Time complexity: O(logN)
# Space Complexity: O(N)
        


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()