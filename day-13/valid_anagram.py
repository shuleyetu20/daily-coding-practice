"""Day 13: 有效的字母异位词 (valid anagram).

判断两个字符串是否为字母异位词：字符种类和每个字符的出现次数
都完全相同，只是顺序不同。长度不同直接返回 False。
用字典计数一次遍历：时间 O(n)，空间 O(k)（k 为不同字符数）。
"""


def is_anagram(s: str, t: str) -> bool:
    """s 和 t 互为字母异位词时返回 True。"""
    if len(s) != len(t):
        return False
    counts: dict[str, int] = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in t:
        if counts.get(ch, 0) == 0:
            return False
        counts[ch] -= 1
    return True


if __name__ == "__main__":
    # Self-tests
    assert is_anagram("anagram", "nagaram") is True
    assert is_anagram("rat", "car") is False
    assert is_anagram("", "") is True
    assert is_anagram("a", "a") is True
    assert is_anagram("a", "b") is False
    assert is_anagram("ab", "a") is False  # 长度不同
    assert is_anagram("aacc", "ccac") is False  # 次数不同
    assert is_anagram("listen", "silent") is True
    print(is_anagram("anagram", "nagaram"))
    print(is_anagram("rat", "car"))
