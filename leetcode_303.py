"""
LeetCode 303：区域和检索：数组不可变
英文名称：Range Sum Query - Immutable
难度：Easy
题目地址：https://leetcode.cn/problems/range-sum-query-immutable/

NumArray 接收整数数组 nums，sumRange(left, right) 返回包含左右端点的区间和。

prefix[i] 保存原数组前 i 个元素的总和。以 0 开头，每次把上一项与
当前元素相加并追加。区间和为 prefix[right+1] - prefix[left]，
因此 left 为 0 时也可以直接套用公式。

学习复盘
第一版独立实现了前缀和与区间公式，但每次查询都重新构造前缀和，
单次查询需要 O(n) 时间。这个问题类似第 703 题在每次 add 时重复
执行 heapify。经提示，将构造移至 __init__，用 self.prefix 保存
预处理结果供后续查询复用。最终实现保留原来的 self.nums 引用。

第一版代码
class NumArray:
    def __init__(self, nums: list[int]):
        self.nums=nums
    def sumRange(self, left: int, right: int) -> int:
        prefix=[0]
        for num in self.nums:
            prefix.append(prefix[-1]+num)
        sumn=prefix[right+1]-prefix[left]
        return sumn

最终版初始化时间 O(n)，单次查询 O(1)，初始化及 q 次查询合计
O(n+q)，前缀和占 O(n) 额外空间。
完成方式：独立完成前缀和构造与区间公式，经提示修正预处理位置。
"""


class NumArray:
    def __init__(self, nums: list[int]):
        self.nums=nums
        self.prefix=[0]
        for num in self.nums:
            self.prefix.append(self.prefix[-1]+num)
    def sumRange(self, left: int, right: int) -> int:
        sumn=self.prefix[right+1]-self.prefix[left]
        return sumn
