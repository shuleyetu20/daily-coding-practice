"""Day 7: 字典统计 (word count).

统计一段文字里每个单词出现的次数，返回按次数从高到低排好的结果。
用 dict / Counter 做统计：单词统一小写，去掉标点。
"""

from collections import Counter


def word_count(text: str) -> dict[str, int]:
    """统计 text 中每个单词的出现次数，返回 {单词: 次数}。"""
    words = []
    current = []
    for ch in text.lower():
        if ch.isalnum():
            current.append(ch)
        elif current:
            words.append("".join(current))
            current = []
    if current:
        words.append("".join(current))
    return dict(Counter(words))


def top_words(text: str, n: int = 5) -> list[tuple[str, int]]:
    """返回出现次数最多的前 n 个单词，按次数降序、单词升序排列。"""
    counts = word_count(text)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:n]


if __name__ == "__main__":
    # Self-tests
    assert word_count("") == {}
    assert word_count("hello hello world") == {"hello": 2, "world": 1}
    assert word_count("Hello, hello! HELLO?") == {"hello": 3}
    assert word_count("a b a c b a") == {"a": 3, "b": 2, "c": 1}
    assert top_words("a b a c b a", 2) == [("a", 3), ("b", 2)]
    assert top_words("the cat sat on the mat the cat", 2) == [
        ("the", 3),
        ("cat", 2),
    ]
    sample = "the quick brown fox jumps over the lazy dog the fox"
    print(word_count(sample))
    print(top_words(sample, 3))
