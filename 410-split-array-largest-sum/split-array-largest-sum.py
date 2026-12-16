class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:

        left = max(nums)
        right = sum(nums)

        while left < right:

            max_sum = (left + right) // 2
            curr_num = 0
            sub = 1

            for num in nums:

                if curr_num + num > max_sum:
                    sub += 1
                    curr_num = num
                else:
                    curr_num += num

            if sub <= k:
                right = max_sum
            else:
                left = max_sum + 1

        return left





            
            
        