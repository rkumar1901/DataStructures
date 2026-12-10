class Solution(object):
    def score(self, cards, x):

        cnt1 = [0] * 26
        cnt2 = [0] * 26
        cnt3 = 0

        for card in cards:

            if x not in card:
                continue

            if card[0] == x and card[1] == x:
                cnt3 += 1

            elif card[0] == x:
                cnt1[ord(card[1]) - ord('a')] += 1

            else:
                cnt2[ord(card[0]) - ord('a')] += 1

        total1 = sum(cnt1)
        total2 = sum(cnt2)

        mx1 = max(cnt1)
        mx2 = max(cnt2)

        pair1 = min(total1 - mx1, total1 // 2)
        pair2 = min(total2 - mx2, total2 // 2)

        pair3 = min(
            (total1 - 2 * pair1) + (total2 - 2 * pair2),
            cnt3
        )

        return (
            pair1 + pair2 + pair3
            + min(pair1 + pair2, (cnt3 - pair3) // 2)
        )
        