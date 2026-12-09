"""Day 8: 斐波那契数列 (Fibonacci).

返回第 n 个斐波那契数（从 F(0)=0, F(1)=1 开始），
以及前 n 个斐波那契数组成的列表。
用迭代实现，时间 O(n)，空间 O(1)，避免递归重复计算。
"""


def fib(n: int) -> int:
    """返回第 n 个斐波那契数。n < 0 时抛出 ValueError。"""
    if n < 0:
        raise ValueError("n must be non-negative")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def fib_sequence(n: int) -> list[int]:
    """返回前 n 个斐波那契数，即 F(0) 到 F(n-1)。"""
    if n < 0:
        raise ValueError("n must be non-negative")
    result = []
    a, b = 0, 1
    for _ in range(n):
        result.append(a)
        a, b = b, a + b
    return result


if __name__ == "__main__":
    # Self-tests
    assert fib(0) == 0
    assert fib(1) == 1
    assert fib(2) == 1
    assert fib(10) == 55
    assert fib(20) == 6765
    assert fib_sequence(0) == []
    assert fib_sequence(1) == [0]
    assert fib_sequence(2) == [0, 1]
    assert fib_sequence(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    try:
        fib(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("fib(-1) should raise ValueError")
    print(fib_sequence(10))
    print(fib(20))
