"""
LeetCode 435：无重叠区间
英文名称：Non-overlapping Intervals
难度：Medium
题目地址：https://leetcode.cn/problems/non-overlapping-intervals/

给定区间列表，求最少删除多少个区间才能使剩余区间互不重叠。
端点相接允许同时保留，例如 [1, 2] 和 [2, 3]。

按起点排序，遇到重叠时保留右端点较小的区间，为之后的区间留出
更多位置。删除版通过 del 修改输入列表，发生删除后继续比较同一
位置。优化版用 end 保存最后一个保留区间的右端点。重叠时增加
deln 并保留较小的右端点，相离或端点相接时把 end 更新为当前终点。

学习复盘
最初自主提出优先删除较长区间。在 [[1, 4], [3, 5], [4, 6]] 中，
删除较长的 [1, 4] 后仍有一处重叠。只删除 [3, 5] 就能保留另外
两个区间。经讲解理解了优先保留较早结束的区间，自行完成删除版。

最初将 intervals.sort() 写成 intervals.sort，只取到方法对象，
补上括号后才执行排序。也复习了 for 循环的下标由迭代器控制，
修改 i 不影响下一轮赋值，于是用 while 控制下一次比较的位置。
删除列表中间的元素需要移动后续元素，引出了只维护计数和右端点
的优化。初次优化时遗漏了无重叠时更新 end。对于
[[1, 3], [4, 6], [5, 8]]，如果 end 一直是 3，就会漏掉后两个
区间的重叠。随后在无重叠分支补上 end 更新。

两个版本都原地排序，排序耗时 O(n log n)，Python 排序最坏辅助
空间 O(n)。删除版遍历与删除最坏耗时 O(n²)，总时间 O(n²)。
优化版扫描耗时 O(n)，总时间 O(n log n)。两版扫描均使用 O(1)
辅助空间。

AI 参考思路：按右端点升序排序后，当前区间若与已选区间重叠，
可以直接放弃当前区间，因为已选区间的终点更早或相同。
第 452 题也在相交时保留较小的右端点，但它维护的是整组气球的
公共交集，交集消失时才增加箭数，端点相接可共用一支箭。

完成方式：经贪心策略提示后自行完成删除版。经性能和状态维护
提示后自行完成优化版，并修正无重叠时遗漏更新的问题。
"""


class SolutionWithDeletion:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        deln=0
        intervals.sort()
        i=0
        while i <len(intervals)-1:
            if intervals[i][1]>intervals[i+1][0]:
                if intervals[i][1]>intervals[i+1][1]:
                    del intervals[i]
                else:
                    del intervals[i+1]
                deln+=1
                i -= 1
            i+=1
        return deln


class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        deln=0
        intervals.sort()
        i=0
        end=intervals[0][1]
        while i <len(intervals)-1:
            if end>intervals[i+1][0]:
                if end>intervals[i+1][1]:
                    end=intervals[i+1][1]
                deln+=1
            else:
                end=intervals[i+1][1]
            i+=1
        return deln
