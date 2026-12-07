"""
LeetCode 496：下一个更大元素 I
英文名称：Next Greater Element I
难度：Easy
题目地址：https://leetcode.cn/problems/next-greater-element-i/

nums1 是 nums2 的子集，数组内元素互不相同。对 nums1 中的每个
元素，在 nums2 中寻找位于它右侧的第一个严格更大的元素。找不到时
返回 -1，答案顺序与 nums1 一致。

暴力版逐个查询 nums1 的元素，在 nums2 中找到它后用 found 标记，
继续扫描至首个更大值。扫描结束仍未找到更大值时追加 -1。
设 m = len(nums1)、n = len(nums2)，耗时 O(mn)，不计输出时
额外空间 O(1)。

单调栈版用 current 保存尚待确定答案的值，栈底到栈顶严格递减。
新值大于栈顶时，弹出栈顶并记录其答案，直到栈空或栈顶更大。
数值互异，可以直接用值作字典键。每个元素最多入栈、出栈各一次，
再按 nums1 的顺序查字典，平均时间 O(n+m)，额外空间 O(n)。
查询也可以用字典 get 设置默认值 -1。

学习复盘：先独立用 found 和双层遍历完成暴力版，再学习通过出栈
批量确定待查元素的答案。单调栈版经算法方向提示后自行实现。
"""


class SolutionBruteForce:
    def nextGreaterElement(
        self, nums1: list[int], nums2: list[int]
    ) -> list[int]:
        result=[]
        for i in nums1:
            found=False
            for num in nums2:
                if num==i:
                    found=True
                if found and num>i:
                    result.append(num)
                    found=False
                    break
            if found:
                result.append(-1)
        return result


class Solution:
    def nextGreaterElement(
        self, nums1: list[int], nums2: list[int]
    ) -> list[int]:
        dic={}
        current=[]
        result=[]
        for num in nums2:
            while current and num>current[-1]:
                x=current.pop()
                dic[x]=num
            current.append(num)
        for i in nums1:
            if i in dic:
                result.append(dic[i])
            else:
                result.append(-1)
        return result
