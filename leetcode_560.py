"""
LeetCode 560：和为 K 的子数组
英文名称：Subarray Sum Equals K
难度：Medium
题目地址：https://leetcode.cn/problems/subarray-sum-equals-k/

统计和为 k 的连续非空子数组。输入允许负数，窗口扩缩时区间和
可能双向变化，普通滑动窗口无法据区间和决定移动方向。

第一版独立构造前缀和并枚举所有 j < i 的组合。常量时间判断
premix[i]-premix[j] == k，对应 nums[j:i]。range(i) 保证区间非空，
每对端点只计一次。时间 O(n²)，额外空间 O(n)。
逐个区间重新求和的 O(n³) 方法仅在学习时讨论。

从 P[i] - P[j] = k 移项得到 P[j] = P[i] - k。用字典查询目标
前缀和的出现次数，平均查找时间 O(1)，相同前缀和可对应多个左端点。

首次尝试哈希表时提前统计了全部前缀和。用户在交出该版本时就指出：
“我知道一个问题，在遍历时前面的应该保留，后面的不应该要，但是字典提前做好了就包括全部的了。”
字典还包含当前前缀和，导致 j < i 无法保证。k 为 0 时，当前项
会与自身匹配，把空区间计入答案。这次尝试平均时间 O(n)，额外空间
O(n)。以下代码用于复盘这个错误。

class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        premix=[0]
        count=0
        for num in nums:
            premix.append(premix[-1]+num)
        dic={}
        for num in premix:
            if num in dic:
                dic[num]+=1
            else:
                dic[num]=1
        for i in range(len(premix)):
            minus=premix[i]-k
            if minus in dic:
                count+=dic[minus]
        return count

第二版经提示合并字典查询与记录。每轮先累加历史频次，再记录当前项，
确保查询时字典只含 j < i 的前缀和。premix 已有初始 0，从空字典开始
即可在第一轮记录它。构造与查询两个循环顺序执行，平均时间 O(n)，
额外空间 O(n)。

最终版进一步改用 prefix 动态累加，仅遍历原数组一次。字典用
{0: 1} 记录遍历前的初始前缀和，才能统计从下标 0 开始的区间。
例如 nums = [1, 2]、k = 3 时，前缀和为 3 后需查到 3 - 3 = 0。
先查询，再记录当前前缀和。平均时间 O(n)，额外空间 O(n)，最多
记录 n+1 个不同的前缀和。这一版省去了完整的前缀和数组。

完成方式：独立完成基础算法，自主发现一次性统计全部前缀和的问题，
经提示自行完成两个平均 O(n) 的正确版本。
"""


class SolutionWithNestedLoops:
    def subarraySum(self, nums: list[int], k: int) -> int:
        premix=[0]
        count=0
        for num in nums:
            premix.append(premix[-1]+num)
        for i in range(len(premix)):
            for j in range(i):
                if premix[i]-premix[j]==k:
                    count+=1
        return count


class SolutionWithPrefixArray:
    def subarraySum(self, nums: list[int], k: int) -> int:
        premix=[0]
        count=0
        for num in nums:
            premix.append(premix[-1]+num)
        dic={}
        for i in range(len(premix)):
            minus=premix[i]-k
            if minus in dic:
                count+=dic[minus]
            if premix[i] in dic:
                dic[premix[i]]+=1
            else:
                dic[premix[i]]=1
        return count


class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        prefix = 0
        count = 0
        dic = {0: 1}
        for num in nums:
            prefix+=num
            minus=prefix-k
            if minus in dic:
                count+=dic[minus]
            if prefix in dic:
                dic[prefix]+=1
            else:
                dic[prefix]=1
        return count
