"""Day 25: unique paths."""


def unique_paths(rows, cols):
    """Paths from top-left to bottom-right moving only right or down."""
    dp = [1] * cols
    for _ in range(1, rows):
        for col in range(1, cols):
            dp[col] += dp[col - 1]
    return dp[cols - 1]


if __name__ == "__main__":
    assert unique_paths(3, 7) == 28
    print(unique_paths(3, 7))
    assert unique_paths(3, 2) == 3
    print(unique_paths(3, 2))
