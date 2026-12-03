"""
LeetCode 56：合并区间
英文名称：Merge Intervals
难度：Medium
题目地址：https://leetcode.cn/problems/merge-intervals/

输入为非空、顺序任意的闭区间列表。合并所有重叠区间，
端点相接也算重叠。

按字典序排序后，先将首个区间放入 result。每次只比较当前区间
与 result[-1]。当前起点不超过最后一个结果的终点时，两者重叠。
完全包含时保持原终点，部分重叠时延长终点。区间分离时追加新项。

学习复盘
最初自行提出排序后比较相邻区间，用 while 反复合并。
at 初始化为 0 使 while at!=0 无法进入，每轮未重置计数也有
死循环风险。还出现了 result 使用前未初始化、for i in len(intervals)
遍历整数，以及访问 intervals[i+1] 可能越界的问题。
最初没有区分包含、部分重叠和分离，直接用 continue 处理包含关系
可能漏掉应保留的区间。反复排序和比较原数组相邻项也增加了开销。
经提示，改为一次排序后与最后一个已合并区间比较，再自行完成实现。

list.sort() 原地排序并返回 None，sorted() 返回新列表。Python
排序是稳定的。二维列表默认按字典序比较，也可用 key=lambda x: x[0]
或 key=lambda x: x[1] 指定按起点或终点排序。
可选简化：确认重叠后，可用 max(result[-1][1], intervals[i][1])
更新终点，替代内层判断。

排序加一次扫描，最坏时间 O(n log n)。Python 排序最坏需要 O(n)
辅助空间，返回列表最坏也占 O(n) 空间。实现会原地排序，并可能修改
原列表中的内部区间。
完成方式：自主提出排序和合并思路，纠正错误并获得算法提示后自行完成。
"""


class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()
        result = [intervals[0]]

        for i in range(1, len(intervals)):
            if intervals[i][0] <= result[-1][1]:
                if result[-1][1]<intervals[i][1]:
                    result[-1][1]=intervals[i][1]
            else:
                result.append(intervals[i])
        return result
