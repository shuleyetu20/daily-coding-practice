"""Day 11: 最长无重复子串 (longest substring without repeating characters).

在字符串里找一段连续子串，里面没有重复字符，返回这段子串的长度。
用滑动窗口一次遍历：时间 O(n)，空间 O(n)。
"""


def longest_substring(s: str) -> int:
    """返回最长无重复字符子串的长度；空字符串返回 0。"""
    last_seen: dict[str, int] = {}
    left = 0
    best = 0
    for right, char in enumerate(s):
        # 这个字符之前出现过，且在当前窗口里，就把窗口左端移到它之后
        if char in last_seen and last_seen[char] >= left:
            left = last_seen[char] + 1
        last_seen[char] = right
        best = max(best, right - left + 1)
    return best


if __name__ == "__main__":
    # Self-tests
    assert longest_substring("abcabcbb") == 3  # "abc"
    assert longest_substring("bbbbb") == 1  # "b"
    assert longest_substring("pwwkew") == 3  # "wke"
    assert longest_substring("") == 0
    assert longest_substring("abcdef") == 6  # 全不重复
    assert longest_substring("abba") == 2  # "ab" 或 "ba"
    assert longest_substring("dvdf") == 3  # "vdf"
    assert longest_substring("aab") == 2  # "ab"
    print(longest_substring("abcabcbb"))
    print(longest_substring("pwwkew"))
