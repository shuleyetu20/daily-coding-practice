"""Day 12: 合并区间 (merge intervals).

给一组区间 [start, end]，把重叠或首尾相接的区间合并成一段，
返回合并后的区间列表，按起点从小到大排列。空列表返回 []。
先按起点排序再一次遍历：时间 O(n log n)，空间 O(n)。
"""


def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:
    """合并重叠区间；不修改传入的列表。"""
    if not intervals:
        return []
    ordered = sorted(intervals, key=lambda pair: pair[0])
    merged = [list(ordered[0])]
    for start, end in ordered[1:]:
        last = merged[-1]
        if start <= last[1]:
            # 和上一段重叠或相接：把上一段的右端往右扩（可能被完全包含）
            last[1] = max(last[1], end)
        else:
            merged.append([start, end])
    return merged


if __name__ == "__main__":
    # Self-tests
    assert merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert merge_intervals([[1, 4], [4, 5]]) == [[1, 5]]  # 首尾相接也合并
    assert merge_intervals([]) == []
    assert merge_intervals([[5, 7]]) == [[5, 7]]
    assert merge_intervals([[8, 10], [1, 3], [2, 6]]) == [[1, 6], [8, 10]]  # 未排序输入
    assert merge_intervals([[1, 10], [2, 3], [4, 5]]) == [[1, 10]]  # 完全被包含
    assert merge_intervals([[1, 2], [3, 4]]) == [[1, 2], [3, 4]]  # 不重叠
    original = [[2, 6], [1, 3]]
    merge_intervals(original)
    assert original == [[2, 6], [1, 3]]  # 不改动输入
    print(merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))
    print(merge_intervals([[1, 4], [4, 5]]))
