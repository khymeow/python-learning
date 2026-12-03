"""
LeetCode 1094：拼车
英文名称：Car Pooling
难度：Medium
题目地址：https://leetcode.cn/problems/car-pooling/

汽车沿单向道路行驶，容量为 capacity。每条 [num, from, to] 记录
表示 num 名乘客在 from 上车、在 to 下车，实际占用区间为 [from, to)。
同一位置可以同时发生上下车。判断沿途载客人数是否始终不超过容量。

用 max_stop 确定差分数组长度。每条记录在 fromm 增加人数，在 to
扣减人数。在同一位置的变化合并后，从位置 0 起累加，超载即返回
False。最终版不检查 max_stop（此处只会下车），因此也无需在此处
记录最后一次扣减。第 1109 题的航班预订包含 last，抵消在 last+1，
并从下标 1 开始还原。

学习复盘
用户提出：“主要我不知道有多少站，这个差分方程初始化元素数我无法确定。”
经提示，使用生成器表达式依次取 trip[2]，由 max() 找到最远下车位置。
default=0 处理空记录。分配 max_stop+1 个元素可覆盖从 0 到最远站点
的全部下标。

下面是初版代码，保留用于复盘。

class Solution:
    def carPooling(
        self, trips: list[list[int]], capacity: int
    ) -> bool:

        max_stop=max((trip[2] for trip in trips),default=0)
        diff = [0]*(max_stop+1)
        pnum=0
        for trip in trips:
            num=trip[0]
            fromm=trip[1]
            to=trip[2]
            diff[fromm]+=num
            if to<max_stop:
                diff[to+1]-=num
        for i in range(max_stop):
            pnum+=diff[i+1]
            if pnum>capacity:
                return False
        return True

初版沿用了第 1109 题的 to+1，使乘客晚一个位置下车。例如
trips = [[2, 1, 5], [3, 5, 7]]、capacity = 3 时，位置 5 本应
先有 2 人下车并上来 3 人，载客人数为 3。推迟下车会数成 5 人。
用户经提示改为在 to 处记录下车。

初版还通过 diff[i+1] 跳过下标 0。如果 4 名乘客在 0 上车，
容量为 3，跳过 diff[0] 就会漏判这次超载。用户经提示改为读取 diff[i]。

设 m 为乘车记录数、L 为最远下车位置。确定 L 和处理记录各用 O(m)
时间，初始化和累加共用 O(L+1) 时间。总时间 O(m+L+1)，
额外空间 O(L+1)。

完成方式：自行完成差分算法主体，经数组长度、右端点和累加起点的
提示后自行修改，随后报告通过。
"""


class Solution:
    def carPooling(
        self, trips: list[list[int]], capacity: int
    ) -> bool:

        max_stop=max((trip[2] for trip in trips),default=0)
        diff = [0]*(max_stop+1)
        pnum=0
        for trip in trips:
            num=trip[0]
            fromm=trip[1]
            to=trip[2]
            diff[fromm]+=num
            if to<max_stop:
                diff[to]-=num
        for i in range(max_stop):
            pnum+=diff[i]
            if pnum>capacity:
                return False
        return True
