class Solution:
    def maximumSwap(self, num: int) -> int:
        
        digits = list(str(num))
        n = len(digits)

        max_idx = n - 1
        best_idx = [-1] * n

        for i in range(n - 1, -1, -1):
            if digits[i] > digits[max_idx]:
                max_idx = i
            best_idx[i] = max_idx

        for i in range(n):
            j = best_idx[i]

            if j != -1 and digits[j] > digits[i]:
                digits[i], digits[j] = digits[j], digits[i]
                return int("".join(digits))

        return num
        