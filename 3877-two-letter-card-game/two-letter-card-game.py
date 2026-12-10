class Solution:
    def score(self, cards, x):
        # x? cards grouped by their second character
        left = [0] * 10

        # ?x cards grouped by their first character
        right = [0] * 10

        # Number of xx cards
        common = 0

        for a, b in cards:
            if a == x and b == x:
                common += 1

            elif a == x:
                left[ord(b) - ord('a')] += 1

            elif b == x:
                right[ord(a) - ord('a')] += 1

        left_total = sum(left)
        right_total = sum(right)

        # Maximum pairs we can make inside each group
        # without using any xx cards
        left_pairs = min(
            left_total // 2,
            left_total - max(left)
        )

        right_pairs = min(
            right_total // 2,
            right_total - max(right)
        )

        total = left_total + right_total
        normal_pairs = left_pairs + right_pairs

        # 1. Every pair needs a non-xx card
        # 2. Every pair needs two cards
        # 3. Each xx card can add at most one extra pair
        return min(
            total,
            (total + common) // 2,
            normal_pairs + common
        )