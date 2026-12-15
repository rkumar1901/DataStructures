class Solution:
    def minDistance(self, word1: str, word2: str) -> int:

        text1 = word1
        text2 = word2

        dp = [[float('inf')] * (len(text1) + 1) for _ in range(len(text2) + 1)]

        for i in range(len(text2) + 1):
            dp[i][len(text1)] = len(text2) - i
        for j in range(len(text1) + 1):
            dp[len(text2)][j] = len(text1) - j

        for i in range(len(text2) - 1, -1, -1):
            for j in range(len(text1) - 1, -1, -1):

                if text2[i] == text1[j]:
                    dp[i][j] = dp[i + 1][j + 1]

                else:
                    dp[i][j] = 1 + min(dp[i + 1][j], dp[i][j + 1], dp[i+1][j+1])

        return dp[0][0]
        