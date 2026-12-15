"""Day 14: 买卖股票的最佳时机 (best time to buy and sell stock).

给定每天的股价，只能买入一次、卖出一次（买入必须在卖出之前），
求能获得的最大利润；如果一直跌，利润为 0（不交易）。

一次遍历：维护至今见过的最低价，每天用当天价格减最低价得到
"今天卖出"的利润，取最大值。时间 O(n)，空间 O(1)。
"""


def max_profit(prices: list[int]) -> int:
    """返回一次买卖能获得的最大利润，无法盈利时返回 0。"""
    if not prices:
        return 0
    lowest = prices[0]
    best = 0
    for price in prices:
        if price < lowest:
            lowest = price
        elif price - lowest > best:
            best = price - lowest
    return best


if __name__ == "__main__":
    # Self-tests
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5  # 1 买 6 卖
    assert max_profit([7, 6, 4, 3, 1]) == 0  # 一直跌，不交易
    assert max_profit([]) == 0
    assert max_profit([5]) == 0
    assert max_profit([1, 2]) == 1
    assert max_profit([2, 1]) == 0
    assert max_profit([3, 3, 3]) == 0
    assert max_profit([2, 4, 1, 7]) == 6  # 最低价出现在后面也能抓住
    print(max_profit([7, 1, 5, 3, 6, 4]))
    print(max_profit([7, 6, 4, 3, 1]))
