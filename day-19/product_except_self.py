"""Day 19: product of array except self."""


def product_except_self(nums):
    """Return an array where each entry is the product of all other entries."""
    n = len(nums)
    result = [1] * n
    prefix = 1
    for i in range(n):
        result[i] = prefix
        prefix *= nums[i]
    suffix = 1
    for i in range(n - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]
    return result


if __name__ == "__main__":
    assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
    print(product_except_self([1, 2, 3, 4]))
    assert product_except_self([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
    print(product_except_self([-1, 1, 0, -3, 3]))
