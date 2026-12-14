class Solution:
    def minimizeMax(self, nums: List[int], p: int) -> int:

        nums.sort()

        left = 0
        right = nums[-1] - nums[0]

        while left < right:

            max_diff = (left + right) // 2

            count = 0
            i = 0

            while i < len(nums) - 1:

                if nums[i + 1] - nums[i] <= max_diff:
                    count += 1
                    i += 2
                else:
                    i += 1

            if count >= p:
                right = max_diff
            else:
                left = max_diff + 1

        return left
        