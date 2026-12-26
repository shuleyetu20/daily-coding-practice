"""Day 22: coin change."""


def coin_change(coins, amount):
    """Fewest coins to make amount, or -1 if impossible."""
    dp = [amount + 1] * (amount + 1)
    dp[0] = 0
    for total in range(1, amount + 1):
        for coin in coins:
            if coin <= total:
                dp[total] = min(dp[total], dp[total - coin] + 1)
    return dp[amount] if dp[amount] <= amount else -1


if __name__ == "__main__":
    assert coin_change([1, 2, 5], 11) == 3
    print(coin_change([1, 2, 5], 11))
    assert coin_change([2], 3) == -1
    print(coin_change([2], 3))
