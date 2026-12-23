class Solution(object):
    def isValidSudoku(self, board):

        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        for r in range(9):
            for c in range(9):

                if board[r][c] == '.':
                    continue

                num = board[r][c]

                # Calculate box index
                box = (r // 3) * 3 + (c // 3)

                # Check duplicates
                if num in rows[r]:
                    return False

                if num in cols[c]:
                    return False

                if num in boxes[box]:
                    return False

                # Add digit
                rows[r].add(num)
                cols[c].add(num)
                boxes[box].add(num)

        return True

# Time: O(N^2)
# Space: O(N^2)
        

        