"""Day 6: 括号匹配（栈）

用栈判断字符串里的括号是否成对匹配，支持 () [] {} 三种。
"""

PAIRS = {")": "(", "]": "[", "}": "{"}


def is_balanced(s: str) -> bool:
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or stack.pop() != PAIRS[ch]:
                return False
    return not stack


if __name__ == "__main__":
    assert is_balanced("") is True
    assert is_balanced("()") is True
    assert is_balanced("([])") is True
    assert is_balanced("{[()]}") is True
    assert is_balanced("([{}])") is True
    assert is_balanced("([)]") is False
    assert is_balanced("(") is False
    assert is_balanced(")") is False
    assert is_balanced("([)") is False
    print("all tests passed")
