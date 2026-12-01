"""
LeetCode 724：寻找数组的中心下标
英文名称：Find Pivot Index
难度：Easy
题目地址：https://leetcode.cn/problems/find-pivot-index/

返回最靠左的中心下标。中心元素两侧的元素和必须相等，中心元素
不计入两侧。不存在时返回 -1。

第一版使用前缀和数组。删除开头的 0 后，prefix[i] 表示截至下标 i
的累计和。左侧为 prefix[i-1]，i 为 0 时左侧为 0。右侧为
prefix[-1]-prefix[i]。从左向右查找。时间 O(n)，额外空间 O(n)。

学习复盘
用户主动询问如何同时取得下标和值，以及如何按下标删除元素。
enumerate(nums) 依次产生 (下标, 值)，可用 i, num 拆包。
pop(i) 按位置删除并返回元素，del 按位置删除，remove(x) 按值删除
首次匹配的元素。删除列表首部或中间元素需要移动后续元素。
第一版的 del prefix[0] 还引入了 i == 0 的分支。讲解中给出保留
初始 0 的统一公式：左侧为 prefix[i]，右侧为 prefix[-1]-prefix[i+1]。

最终版用 total 和 left 动态维护两侧和。total 从数组总和出发，每轮
先减去当前元素，使其表示右侧和，再与 left 比较。比较后才把当前
元素加到 left。用户自行选择逐轮减去当前值的写法。时间 O(n)，
额外空间 O(1)。

完成方式：独立完成第一版并复习了 Python 基础操作，经空间优化
方向提示后自行完成 O(1) 空间版本。
"""


class SolutionWithPrefixArray:
    def pivotIndex(self, nums: list[int]) -> int:
        prefix=[0]
        for num in nums:
            prefix.append(prefix[-1]+num)
        del prefix[0]
        for i in range(len(prefix)):
            if i == 0:
                if prefix[-1]-prefix[0]==0:
                    return 0
            else:
                if prefix[-1]-prefix[i]==prefix[i-1]:
                    return i
        return -1


class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        total = sum(nums)
        left = 0
        for i, num in enumerate(nums):
            total-=num
            if total==left:
                return i
            left+=num
        return -1
