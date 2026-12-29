import heapq
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:

        h = nums[:k]
        heapq.heapify(h)

        for i in range(k, len(nums)):

            if h and h[0] < nums[i]:
                heapq.heapreplace(h, nums[i])
                
        return h[0]
        