class Solution(object):
    def splitArray(self, nums, k):

        left = max(nums)
        right = sum(nums)

        while left < right:

            max_sum = (left + right) // 2

            sub_array = 1
            curr_sum = 0

            for num in nums:

                if curr_sum + num > max_sum:
                    sub_array += 1
                    curr_sum = num
                else:
                    curr_sum += num

            if sub_array <= k:
                right = max_sum

            else:
                left = max_sum + 1

        return left 


# Time Complexity: O(N log S)
# Space Complexity: O(1)


        