"""Day 5: 二分查找 (binary search).

在一个升序列表里用二分查找找目标值，返回它的下标，找不到返回 -1。
每次比较中间元素，排除一半的区间，所以时间复杂度是 O(log n)。
"""


def binary_search(values: list[int], target: int) -> int:
    """在升序列表 values 中查找 target，返回下标，找不到返回 -1。"""
    left, right = 0, len(values) - 1
    while left <= right:
        mid = (left + right) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


if __name__ == "__main__":
    # Self-tests
    assert binary_search([], 5) == -1
    assert binary_search([5], 5) == 0
    assert binary_search([5], 3) == -1
    assert binary_search([1, 3, 5, 7, 9], 1) == 0
    assert binary_search([1, 3, 5, 7, 9], 9) == 4
    assert binary_search([1, 3, 5, 7, 9], 5) == 2
    assert binary_search([1, 3, 5, 7, 9], 4) == -1
    assert binary_search([1, 3, 5, 7, 9], 0) == -1
    assert binary_search([1, 3, 5, 7, 9], 10) == -1
    assert binary_search(list(range(0, 100, 2)), 42) == 21
    sample = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    print(binary_search(sample, 23))
    print(binary_search(sample, 100))
