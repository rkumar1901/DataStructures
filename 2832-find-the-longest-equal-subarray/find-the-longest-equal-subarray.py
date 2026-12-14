class Solution(object):
    def longestEqualSubarray(self, nums, k):

        ans = 0
        count = {}

        l = 0

        for r, num in enumerate(nums):

            count[num] = 1 + count.get(num, 0)

            ans = max(ans, count[num])

            while r - l + 1 - k > ans:
                count[nums[l]] -= 1
                l += 1

        return ans
        