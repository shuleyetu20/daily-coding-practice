"""Day 23: longest increasing subsequence."""

from bisect import bisect_left


def length_of_lis(nums):
    """Length of the longest strictly increasing subsequence."""
    tails = []
    for value in nums:
        index = bisect_left(tails, value)
        if index == len(tails):
            tails.append(value)
        else:
            tails[index] = value
    return len(tails)


if __name__ == "__main__":
    assert length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    print(length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]))
    assert length_of_lis([0, 1, 0, 3, 2, 3]) == 4
    print(length_of_lis([0, 1, 0, 3, 2, 3]))
