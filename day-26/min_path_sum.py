"""Day 26: minimum path sum."""


def min_path_sum(grid):
    """Smallest sum from top-left to bottom-right moving right or down."""
    rows, cols = len(grid), len(grid[0])
    dp = [0] * cols
    for row in range(rows):
        for col in range(cols):
            if row == 0 and col == 0:
                dp[col] = grid[row][col]
            elif row == 0:
                dp[col] = dp[col - 1] + grid[row][col]
            elif col == 0:
                dp[col] += grid[row][col]
            else:
                dp[col] = min(dp[col], dp[col - 1]) + grid[row][col]
    return dp[cols - 1]


if __name__ == "__main__":
    assert min_path_sum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]) == 7
    print(min_path_sum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]))
    assert min_path_sum([[1, 2, 3], [4, 5, 6]]) == 12
    print(min_path_sum([[1, 2, 3], [4, 5, 6]]))
