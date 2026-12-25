"""Day 21: house robber."""


def rob(nums):
    """Max amount from houses in a row without robbing adjacent ones."""
    prev2, prev1 = 0, 0
    for value in nums:
        prev2, prev1 = prev1, max(prev1, prev2 + value)
    return prev1


if __name__ == "__main__":
    assert rob([1, 2, 3, 1]) == 4
    print(rob([1, 2, 3, 1]))
    assert rob([2, 7, 9, 3, 1]) == 12
    print(rob([2, 7, 9, 3, 1]))
