class Solution(object):
    def rotate(self, matrix):
        
        rows = len(matrix)

        for r in range(rows):
            for c in range(r + 1, rows):
                matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]

        for row in matrix:
            row.reverse()

        