class Solution(object):
    def solveNQueens(self, n):

        matrix = [['.'] * n for _ in range(n)]
        res = []

        def is_safe(row, col):
            for r in range(row - 1, -1, -1):
                if matrix[r][col] == 'Q':
                    return False

            # Check upper-left diagonal
            r, c = row - 1, col - 1
            while r >= 0 and c >= 0:
                if matrix[r][c] == 'Q':
                    return False
                r -= 1
                c -= 1

            # Check upper-right diagonal
            r, c = row - 1, col + 1
            while r >= 0 and c < n:
                if matrix[r][c] == 'Q':
                    return False
                r -= 1
                c += 1

            return True  # Required

        def backtrack(row):
            if row == n:
                res.append(["".join(r) for r in matrix])
                return

            for col in range(n):
                if is_safe(row, col):
                    matrix[row][col] = 'Q'
                    backtrack(row + 1)
                    matrix[row][col] = '.'

        backtrack(0)
        return res