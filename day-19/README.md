# Day 19：除自身以外数组的乘积

给定数组 `nums`，返回数组 `answer`，其中 `answer[i]` 等于 `nums` 中除 `nums[i]` 之外其余各元素的乘积，不使用除法。

## 做法

两次遍历：第一次从左到右，`result[i]` 先记下它左边所有元素的乘积；第二次从右到左，乘上它右边所有元素的乘积。时间 O(n)，除结果数组外额外空间 O(1)。

## 运行

```bash
python3 day-19/product_except_self.py
```
