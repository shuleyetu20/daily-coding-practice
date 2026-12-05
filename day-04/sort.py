"""Day 4: 排序 (sorting).

用冒泡排序把一列整数从小到大排好，不改动原列表。
冒泡排序每轮把当前最大的数“冒泡”到末尾，提前有序就提前停。
"""


def bubble_sort(values: list[int]) -> list[int]:
    """返回 values 升序排列的新列表。"""
    result = list(values)
    n = len(result)
    for end in range(n - 1, 0, -1):
        swapped = False
        for i in range(end):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True
        if not swapped:
            break
    return result


if __name__ == "__main__":
    # Self-tests
    assert bubble_sort([]) == []
    assert bubble_sort([1]) == [1]
    assert bubble_sort([3, 1, 2]) == [1, 2, 3]
    assert bubble_sort([5, 2, 9, 1, 5, 6]) == [1, 2, 5, 5, 6, 9]
    assert bubble_sort([1, 2, 3]) == [1, 2, 3]
    assert bubble_sort([3, 2, 1]) == [1, 2, 3]
    assert bubble_sort([-3, 0, -1, 2]) == [-3, -1, 0, 2]
    sample = [64, 34, 25, 12, 22, 11, 90]
    assert bubble_sort(sample) == sorted(sample)
    print(bubble_sort(sample))
