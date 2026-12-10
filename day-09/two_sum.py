"""Day 9: 两数之和 (two sum).

在列表里找两个不同位置的数，使它们的和等于 target，
返回这两个数的下标；找不到时返回 None。
用 dict 记录见过的值，时间 O(n)，空间 O(n)。
"""


def two_sum(nums: list[int], target: int) -> tuple[int, int] | None:
    """返回 (i, j)，满足 i < j 且 nums[i] + nums[j] == target；无解返回 None。"""
    seen: dict[int, int] = {}
    for j, value in enumerate(nums):
        complement = target - value
        if complement in seen:
            return (seen[complement], j)
        seen[value] = j
    return None


if __name__ == "__main__":
    # Self-tests
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([3, 2, 4], 6) == (1, 2)
    assert two_sum([3, 3], 6) == (0, 1)
    assert two_sum([1, 2, 3], 7) is None
    assert two_sum([], 0) is None
    assert two_sum([5], 10) is None
    assert two_sum([-1, -2, -3, -4, -5], -8) == (2, 4)
    print(two_sum([2, 7, 11, 15], 9))
    print(two_sum([3, 2, 4], 6))
