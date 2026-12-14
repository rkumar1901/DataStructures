class Solution(object):
    def stoneGame(self, piles):
        """
        :type piles: List[int]
        :rtype: bool
        """

        nums = piles
        memo = {}

        def dp(i, j):

            if i == j:
                return nums[i]

            if (i, j) in memo:
                return memo[(i, j)]

            pick_left = nums[i] - dp(i + 1, j)

            pick_right = nums[j] - dp(i, j - 1)

            memo[(i, j)] = max(pick_left, pick_right)

            return memo[(i, j)]

        
        return dp(0, len(nums) - 1) >= 0


# Time Complexity: O(N^2)
# Space Complexity: O(N^2)
        