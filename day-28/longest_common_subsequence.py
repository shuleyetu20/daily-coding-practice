"""Day 28: longest common subsequence."""


def longest_common_subsequence(text1, text2):
    """Length of the longest common subsequence of two strings."""
    dp = [0] * (len(text2) + 1)
    for char1 in text1:
        prev = 0
        for j, char2 in enumerate(text2, 1):
            current = dp[j]
            dp[j] = prev + 1 if char1 == char2 else max(dp[j], dp[j - 1])
            prev = current
    return dp[len(text2)]


if __name__ == "__main__":
    assert longest_common_subsequence("abcde", "ace") == 3
    print(longest_common_subsequence("abcde", "ace"))
    assert longest_common_subsequence("abc", "abc") == 3
    print(longest_common_subsequence("abc", "abc"))
    assert longest_common_subsequence("abc", "def") == 0
    print(longest_common_subsequence("abc", "def"))
