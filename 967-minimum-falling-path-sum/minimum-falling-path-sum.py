class Solution:
    def minFallingPathSum(self, matrix: List[List[int]]) -> int:
        n = len(matrix)
        memo = {}
        res = float('inf')

        def dfs(r, c):
            if c < 0 or c >= n:
                return float('inf')

            if r == n - 1:
                return matrix[r][c]

            if (r, c) in memo:
                return memo[(r, c)]

            down = dfs(r + 1, c)
            left = dfs(r + 1, c - 1)
            right = dfs(r + 1, c + 1)

            memo[(r, c)] = matrix[r][c] + min(down, left, right)

            return memo[(r, c)]

        for c in range(n):
            res = min(res, dfs(0, c))

        return res
        