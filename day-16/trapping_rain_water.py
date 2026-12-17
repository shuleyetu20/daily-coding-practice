"""Day 16: 接雨水 (trapping rain water).

给定数组 height 表示柱子高度，下雨后能接多少水。每个位置能存的水
等于它左右两侧最高柱子中较矮的那根，减去自身高度（不小于 0）。

双指针：左右指针从两端向中间走，同时维护 left_max 和 right_max。
哪一侧的最高柱子更矮，哪一侧的水位就由那根矮柱决定，可以先结算
那一侧并移动指针——和 Day 15 盛最多水的容器一样，每次移动受限
的那一边。时间 O(n)，空间 O(1)。
"""


def trap(height: list[int]) -> int:
    """返回能接的雨水总量，少于三根柱子时返回 0。"""
    left, right = 0, len(height) - 1
    left_max = right_max = 0
    total = 0
    while left < right:
        if height[left] < height[right]:
            left_max = max(left_max, height[left])
            total += left_max - height[left]
            left += 1
        else:
            right_max = max(right_max, height[right])
            total += right_max - height[right]
            right -= 1
    return total


if __name__ == "__main__":
    # Self-tests
    assert trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6  # 经典例子
    assert trap([4, 2, 0, 3, 2, 5]) == 9
    assert trap([]) == 0
    assert trap([1]) == 0
    assert trap([1, 2]) == 0
    assert trap([3, 0, 3]) == 3  # 中间凹槽
    assert trap([1, 2, 3, 4]) == 0  # 单调递增，存不住
    assert trap([4, 3, 2, 1]) == 0  # 单调递减，存不住
    assert trap([2, 0, 2]) == 2
    print(trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))
    print(trap([4, 2, 0, 3, 2, 5]))
