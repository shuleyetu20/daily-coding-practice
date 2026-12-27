# Day 23：最长递增子序列

给定一个整数数组，求最长严格递增子序列的长度（子序列不要求连续）。

## 做法

维护 `tails` 数组，`tails[i]` 是长度为 `i+1` 的递增子序列可能的最小结尾值。对每个数用二分查找找到它能替换的位置（或追加到末尾），`tails` 的长度就是答案。时间 O(n log n)，空间 O(n)。

## 运行

```bash
python3 day-23/longest_increasing_subsequence.py
```
