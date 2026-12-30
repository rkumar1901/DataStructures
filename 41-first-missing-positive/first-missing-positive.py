# NlogN Solution wit sort
# class Solution:
#     def firstMissingPositive(self, nums: List[int]) -> int:
#         nums.sort()

#         candidate = 1

#         for num in nums:
#             if num == candidate:
#                 candidate += 1
#             elif num > candidate:
#                 return candidate

#         return candidate


class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)
        i = 0

        while i < n:
            num = nums[i]

            if 1 <= num <= n and nums[num - 1] != num:
                nums[i], nums[num - 1] = nums[num - 1], nums[i]
            else:
                i += 1

        for i in range(n):
            if nums[i] != i + 1:
                return i + 1

        return n + 1






              






        