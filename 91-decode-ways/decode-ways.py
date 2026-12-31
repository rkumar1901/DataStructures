class Solution:
    def numDecodings(self, s: str) -> int:

        memo = {}

        def dfs(i):
            if i == len(s):
                return 1

            if s[i] == '0':
                return 0

            if i in memo:
                return memo[i]

            ways = 0

            for j in range(i, min(i + 2, len(s))):
                num = int(s[i:j + 1])

                if 1 <= num <= 26:
                    ways += dfs(j + 1)

            memo[i] = ways

            return ways

        return dfs(0)
        