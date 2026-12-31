"""Day 27: edit distance."""


def min_distance(word1, word2):
    """Minimum insert/delete/replace operations to turn word1 into word2."""
    dp = list(range(len(word2) + 1))
    for i, char1 in enumerate(word1, 1):
        prev, dp[0] = dp[0], i
        for j, char2 in enumerate(word2, 1):
            current = dp[j]
            dp[j] = prev if char1 == char2 else 1 + min(prev, dp[j], dp[j - 1])
            prev = current
    return dp[len(word2)]


if __name__ == "__main__":
    assert min_distance("horse", "ros") == 3
    print(min_distance("horse", "ros"))
    assert min_distance("intention", "execution") == 5
    print(min_distance("intention", "execution"))
