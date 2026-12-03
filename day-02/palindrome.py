"""Day 2: 回文判断 (palindrome check).

判断一个字符串在忽略大小写、空格和标点后是否为回文，
即正着读和反着读相同，例如 "A man, a plan, a canal: Panama"。
"""


def is_palindrome(text: str) -> bool:
    """忽略大小写与非字母数字字符后，判断 text 是否为回文。"""
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


def main() -> None:
    examples = [
        "racecar",
        "A man, a plan, a canal: Panama",
        "No 'x' in Nixon",
        "hello",
        "Python",
    ]
    for example in examples:
        print(f"{example!r}: {is_palindrome(example)}")


if __name__ == "__main__":
    assert is_palindrome("racecar")
    assert is_palindrome("RaceCar")
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert is_palindrome("No 'x' in Nixon")
    assert is_palindrome("Was it a car or a cat I saw?")
    assert is_palindrome("")
    assert is_palindrome("a")
    assert not is_palindrome("hello")
    assert not is_palindrome("Python")
    assert not is_palindrome("ab")
    main()
