# Day 2：回文判断

## 做法

`is_palindrome(text)` 先把字符串清洗为只保留字母和数字、全部小写，
再把清洗后的字符串与它的反转比较，相等即为回文。

- 清洗：`ch.isalnum()` 过滤空格和标点，`ch.lower()` 统一大小写。
- 比较：`cleaned == cleaned[::-1]`，用切片反转。

## 运行

```bash
python3 day-02/palindrome.py
```

脚本内置了 `assert` 自测（包括 `"A man, a plan, a canal: Panama"`、
`"No 'x' in Nixon"` 等典型回文和 `"hello"` 等非回文），
自测通过后会打印几个示例的判断结果。
