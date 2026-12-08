import heapq
class Solution(object):
    def kClosest(self, points, k):

        heap = []
        res = []

        for idx in range(len(points)):
            x, y = points[idx]
            heapq.heappush(heap, (pow(x,2) + pow(y,2), idx))

        while k > 0:
            dist, idx = heapq.heappop(heap)
            res.append(points[idx])
            k -= 1

        return res


            

        