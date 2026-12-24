"""Day 20: climbing stairs."""


def climb_stairs(n):
    """Ways to climb n steps taking 1 or 2 steps at a time."""
    a, b = 1, 1
    for _ in range(n):
        a, b = b, a + b
    return a


if __name__ == "__main__":
    assert climb_stairs(2) == 2
    print(climb_stairs(2))
    assert climb_stairs(3) == 3
    print(climb_stairs(3))
    assert climb_stairs(5) == 8
    print(climb_stairs(5))
