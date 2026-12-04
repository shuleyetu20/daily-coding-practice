"""Day 3: 素数判断 (prime check).

判断一个整数是否为素数，并列出 100 以内的所有素数。
素数是大于 1、且只有 1 和自身两个正因数的整数。
"""


def is_prime(n: int) -> bool:
    """试除法判断 n 是否为素数，只需试到 sqrt(n)。"""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2
    return True


def primes_up_to(limit: int) -> list[int]:
    return [n for n in range(2, limit + 1) if is_prime(n)]


if __name__ == "__main__":
    # Self-tests
    assert not is_prime(0)
    assert not is_prime(1)
    assert is_prime(2)
    assert is_prime(3)
    assert not is_prime(4)
    assert is_prime(17)
    assert not is_prime(25)
    assert is_prime(97)
    assert not is_prime(100)
    assert primes_up_to(20) == [2, 3, 5, 7, 11, 13, 17, 19]
    print(primes_up_to(100))
