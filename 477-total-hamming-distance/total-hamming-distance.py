class Solution:
    def totalHammingDistance(self, nums):
        n = len(nums)
        res = 0

        for i in range(32):
            ones = 0

            for num in nums:
                if num & (1 << i):
                    ones += 1

            zeros = n - ones

            res += ones * zeros

        return res
        