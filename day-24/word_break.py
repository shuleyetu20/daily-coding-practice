"""Day 24: word break."""


def word_break(text, word_dict):
    """Whether text can be split into dictionary words."""
    words = set(word_dict)
    reachable = [False] * (len(text) + 1)
    reachable[0] = True
    for end in range(1, len(text) + 1):
        for start in range(end):
            if reachable[start] and text[start:end] in words:
                reachable[end] = True
                break
    return reachable[len(text)]


if __name__ == "__main__":
    assert word_break("leetcode", ["leet", "code"]) is True
    print(word_break("leetcode", ["leet", "code"]))
    assert word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]) is False
    print(word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]))
