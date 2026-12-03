"""
LeetCode 228：汇总区间
英文名称：Summary Ranges
难度：Easy
题目地址：https://leetcode.cn/problems/summary-ranges/

将升序且无重复的整数列表划分成连续区间。单个整数用 "a" 表示，
多个连续整数用 "a->b" 表示，按起点顺序返回字符串列表。

found 表示当前段是否已记录起点 left，tar 表示当前段是否含多个
数字。当前元素与下一项不连续或已经到达末尾时，按 tar 选择输出
格式，多元素区间以 right 保存终点。输出后重置标志，进入下一段。
and 的左侧先判断是否还有下一项，最后一个元素不会访问 nums[i+1]。
空列表不进入循环，直接返回空结果。

学习复盘
自行用两个布尔标志维护循环状态，期间只询问 f-string 语法。
f"{left}" 插入单个整数，f"{left}->{right}" 插入两个端点。
首次提供的完整实现正确。

可选简化：AI 建议在结束一段时直接比较 left 和 nums[i]。相等时
输出一个数，否则输出两个端点，由此可省去 tar 和 right。当前保留
用户的双标志变量实现。

时间 O(n)，不计输出时额外空间 O(1)。
完成方式：独立完成核心算法，仅询问 f-string 语法。
"""


class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        left=0
        right=0
        found=False
        tar=False
        result=[]
        for i in range (len(nums)):
            if not found:
                left=nums[i]
                found= True
            if i != len(nums)-1 and nums[i]+1==nums[i+1]:
                tar=True
            else:
                if not tar:
                    result.append(f"{left}")
                else:
                    right=nums[i]
                    result.append(f"{left}->{right}")
                    tar=False
                found=False
        return result
