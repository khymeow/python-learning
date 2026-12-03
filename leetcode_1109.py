"""
LeetCode 1109：航班预订统计
英文名称：Corporate Flight Bookings
难度：Medium
题目地址：https://leetcode.cn/problems/corporate-flight-bookings/

有 n 个航班，编号从 1 到 n。每条 [first, last, seats] 记录为编号在
[first, last] 闭区间内的每个航班增加 seats 个预订座位。返回各航班
最终的预订座位数。

差分数组长度为 n+1，航班编号直接对应下标，累加从下标 1 开始。
每条记录在 first 增加 seats，并在 last+1 抵消。last 等于 n 时，
抵消点已在最后一个航班之后，可以省略。处理完预订后，逐项累加差分，
把每个航班的结果追加到 seat。第 1094 题在目的地已下车，因此在 to
抵消，且道路位置可以从 0 开始。

学习复盘
用户主动询问如何遍历二维列表 bookings。讲解中介绍了逐条取值和
直接拆包两种方式，最终实现保留逐条读取三个下标的写法。

初版还原时执行 seat.append(total+diff[i+1])，每轮都使用初始的
total=0，只将单个差分值追加到了结果。以差分 [0, 10, 45, -10, -20, 0]
为例，该写法得到 [10, 45, -10, -20, 0]。经提示，用户先更新
total，再追加，累计结果为 [10, 55, 45, 25, 25]。

设 m 为预订记录数。初始化和还原各用 O(n) 时间，处理记录用 O(m)
时间。总时间 O(m+n)，差分数组占 O(n) 额外空间。
完成方式：独立完成差分算法主体，询问二维列表遍历方式，
经提示修正累计变量未更新的问题后完成。
"""


class Solution:
    def corpFlightBookings(
        self, bookings: list[list[int]], n: int
    ) -> list[int]:

        diff=[0]*(n+1)
        seat=[]
        total=0
        for booking in bookings:
            first=booking[0]
            last=booking[1]
            seats=booking[2]
            diff[first]+=seats
            if last<n:
                diff[last+1]-=seats
        for i in range (n):
            total+=diff[i+1]
            seat.append(total)
        return seat
