"""Day 15: 盛最多水的容器 (container with most water).

给定数组 height，第 i 条垂线的高度为 height[i]。任选两条垂线与
x 轴围成容器，容量 = 两线距离 × 较矮一边的高度，求最大容量。

双指针：左右指针从两端开始，每次移动较矮的那一边——因为容量被
矮边限制，移动高边只会让距离变小、容量不可能变大；移动矮边才
有可能遇到更高的边。时间 O(n)，空间 O(1)。
"""


def max_area(height: list[int]) -> int:
    """返回两条垂线能围成的最大容量，少于两条线时返回 0。"""
    left, right = 0, len(height) - 1
    best = 0
    while left < right:
        area = (right - left) * min(height[left], height[right])
        if area > best:
            best = area
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    return best


if __name__ == "__main__":
    # Self-tests
    assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49  # 8 与 7，距离 7
    assert max_area([1, 1]) == 1
    assert max_area([]) == 0
    assert max_area([5]) == 0
    assert max_area([4, 3, 2, 1, 4]) == 16  # 两端 4 与 4，距离 4
    assert max_area([1, 2, 1]) == 2
    assert max_area([2, 3, 4, 5, 18, 17, 6]) == 17
    print(max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]))
    print(max_area([1, 1]))
