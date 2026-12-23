class Solution:
    def maximalSquare(self, matrix: list[list[str]]) -> int:
        ROWS, COLS = len(matrix), len(matrix[0])
        max_side_length = 0

        # dp[row][col] = largest side length of square containing only 1s
        # with bottom right corner at (row, col)
        dp = [[0] * COLS for _ in range(ROWS)]

        for row in range(ROWS):
            for col in range(COLS):
                if matrix[row][col] == '1':
                    # The top and left edges of the matrix are squares of length 1
                    if row == 0 or col == 0:
                        dp[row][col] = 1
                    else:
                        dp[row][col] = 1 + min(
                            dp[row - 1][col], # top
                            dp[row][col - 1], # left
                            dp[row - 1][col - 1] # top-left
                        )
                
                max_side_length = max(max_side_length, dp[row][col])

        return max_side_length * max_side_length