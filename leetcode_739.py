"""
LeetCode 739：每日温度
英文名称：Daily Temperatures
难度：Medium
题目地址：https://leetcode.cn/problems/daily-temperatures/

对每一天，返回距下一次气温严格升高还需等待的天数。以后没有
更高温度时记为 0。

current 按温度非递增保存尚未找到更暖日期的 [温度, 原始下标]。
遇到更高温度时，逐个弹出可确定答案的日期，把当前下标与原下标
的差写入 dic。按原始下标取出各天的答案，默认值为 0。

学习复盘
最初只把温度存入栈，尝试用 day-len(current) 推算历史下标、
用 len(current) 作为等待天数。栈只保留待处理日期，长度与原始
日期下标没有固定关系。例如 [80, 60, 70, 90] 的答案为 [3, 1, 1, 0]。
经提示，改用 [温度, 原始下标]。一度尝试用从 1 开始的计数变量 a
在每次弹栈后递增。弹栈次数无法表示实际日期间隔，最终改用两个
原始日期下标相减。学习中还讨论过
'builtin_function_or_method' object is not subscriptable 报错，
具体出错位置未确认。

每个日期最多入栈、出栈各一次，答案列表再遍历一次。按字典操作
平均 O(1) 计，时间 O(n)，额外空间 O(n)。
AI 简化说明：可以预先建立全零结果列表，直接按原始下标填入天数。
栈也可只存下标，从 temperatures 读取对应温度。
完成方式：自行实现单调栈主体，经原始下标和距离计算提示后完成。
"""


class Solution:
    def dailyTemperatures(
        self, temperatures: list[int]
    ) -> list[int]:
        dic={}
        current=[]
        result=[]
        for day,tem in enumerate(temperatures):
            while current and tem>current[-1][0]:
                dic[current[-1][1]]=day-current[-1][1]
                current.pop()
            current.append([tem,day])
        for i in range(len(temperatures)):
            result.append(dic.get(i,0))
        return result
