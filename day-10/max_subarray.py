"""Day 10: 最大子数组和 (maximum subarray).

在整数列表里找一段连续子数组，使它的元素和最大，返回这个最大和。
用 Kadane 算法一次遍历：时间 O(n)，空间 O(1)。
"""


def max_subarray(nums: list[int]) -> int:
    """返回连续子数组的最大和；空列表没有子数组，抛出 ValueError。"""
    if not nums:
        raise ValueError("nums must not be empty")
    best = current = nums[0]
    for value in nums[1:]:
        # 要么把 value 接在当前段后面，要么从 value 重新开始一段
        current = max(value, current + value)
        best = max(best, current)
    return best


if __name__ == "__main__":
    # Self-tests
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6  # [4, -1, 2, 1]
    assert max_subarray([1]) == 1
    assert max_subarray([5, 4, -1, 7, 8]) == 23
    assert max_subarray([-3, -1, -2]) == -1  # 全是负数时取最大的那个
    assert max_subarray([2, -1, 2]) == 3
    assert max_subarray([-2, -1]) == -1
    try:
        max_subarray([])
    except ValueError:
        pass
    else:
        raise AssertionError("empty list should raise ValueError")
    print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
    print(max_subarray([5, 4, -1, 7, 8]))
