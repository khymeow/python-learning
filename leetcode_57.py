"""
LeetCode 57：插入区间
英文名称：Insert Interval
难度：Medium
题目地址：https://leetcode.cn/problems/insert-interval/

原区间按起点升序排列且互不重叠。插入新区间并合并重叠部分，
返回仍按起点升序排列的区间列表。

最终版把 newInterval 追加到 intervals，直接调用 self.merge()
复用第 56 题。即使原列表为空，追加后 merge 也有首个区间可用。

学习复盘
最初用 found 标志记录首次重叠，尝试找出 first 和 last，切片后
加入新区间、调用 merge，再将合并结果放回。标志变量可控制循环中
一部分逻辑继续执行。初版从下标 1 开始，漏掉首个区间，后来改从 0
开始。用于确定 first 和 last 的条件与重叠端点不对应，也缺少空列表、
无重叠和变量未初始化时的处理。类内调用需要写 self.merge(period)。

[intervals[first:last+1], newInterval] 多包了一层列表。
intervals[first:last+1] + newInterval 会把整数混入区间列表，
导致排序时出现 TypeError: '<' not supported between instances of 'int' and 'list'。
拼接时写 + [newInterval] 可以保持二维结构。用 append 放回合并结果
也会增加嵌套并破坏原有位置，后来学习了用切片赋值替换区间。
切片是左闭右开的。intervals[i] 取出一个区间，intervals[i:i+1] 保留
外层列表。del intervals[first:last] 删除一段，切片赋值可替换一段，
intervals[i:i] = [newInterval] 则在指定位置插入。

最终自行提出追加后合并的复用方案。初次复用时还调用 sorted(result)，
经提示确认 merge 已经返回有序结果，删除了第二次排序。

设 n 为原区间数。按通用排序上界，最终实现耗时 O(n log n)。
在本题中，输入已排序，只有一个新区间追加在末尾。CPython 的自适应
排序可以利用这段有序输入，整体可达 O(n)。结果列表和排序辅助空间
的通用上界均为 O(n)。实现会修改输入列表及部分内部区间。

AI 参考方法一：局部切片合并
last 是切片的右侧边界。没有重叠时 first == last，切片赋值直接
插入新区间。设 k 为重叠区间数量，通用时间上界为 O(n + k log(k+1))，
在本题的 CPython 有序输入条件下可达 O(n)。切片和局部合并需要
O(k+1) 临时空间，此方法会修改原列表。

def insert(
    self, intervals: list[list[int]], newInterval: list[int]
) -> list[list[int]]:

    n = len(intervals)
    first = 0

    while first < n and intervals[first][1] < newInterval[0]:
        first += 1

    last = first

    while last < n and intervals[last][0] <= newInterval[1]:
        last += 1

    period = intervals[first:last] + [newInterval]

    intervals[first:last] = self.merge(period)

    return intervals

AI 参考方法二：三阶段线性扫描
三个循环共享下标 i，依次处理左侧非重叠区间、重叠区间和右侧非重叠
区间，每个原区间最多被处理一次。扫描耗时 O(n)，不计返回结果时额外
空间 O(1)。方法会更新传入的 newInterval，原列表结构保持原样。

def insert(
    self, intervals: list[list[int]], newInterval: list[int]
) -> list[list[int]]:

    result = []
    i = 0
    n = len(intervals)

    while i < n and intervals[i][1] < newInterval[0]:
        result.append(intervals[i])
        i += 1

    while i < n and intervals[i][0] <= newInterval[1]:
        newInterval[0] = min(newInterval[0], intervals[i][0])
        newInterval[1] = max(newInterval[1], intervals[i][1])
        i += 1

    result.append(newInterval)

    while i < n:
        result.append(intervals[i])
        i += 1

    return result

完成方式：经多次尝试和 Python 语法纠正后，自行提出并实现最终的算法
复用方案。局部切片合并与三阶段扫描为已学习的 AI 参考方法。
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
    def insert(
        self, intervals: list[list[int]], newInterval: list[int]
    ) -> list[list[int]]:
        intervals.append(newInterval)

        return self.merge(intervals)
