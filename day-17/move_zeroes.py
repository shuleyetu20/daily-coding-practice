"""Day 17: move zeroes."""


def move_zeroes(nums):
    """Move all 0s to the end in place, keeping the order of the rest."""
    write = 0
    for value in nums:
        if value != 0:
            nums[write] = value
            write += 1
    for i in range(write, len(nums)):
        nums[i] = 0
    return nums


if __name__ == "__main__":
    a = [0, 1, 0, 3, 12]
    assert move_zeroes(a) == [1, 3, 12, 0, 0]
    print(a)
    b = [0]
    assert move_zeroes(b) == [0]
    print(b)
