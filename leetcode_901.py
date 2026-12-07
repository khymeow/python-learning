"""
LeetCode 901：股票价格跨度
英文名称：Online Stock Span
难度：Medium
题目地址：https://leetcode.cn/problems/online-stock-span/

StockSpanner 每次接收当天价格，返回从当天向前连续不高于当天
价格的天数，包含当天。使用 self.current 在多次 next 调用间保存
状态，输入价格逐个到达。

暴力版存下所有价格，每次从当天往回逐个检查。单次最坏 O(n)，
连续 n 次最坏 O(n²)，额外空间 O(n)。用户独立完成，期间只问过
语法和边界判断。

历史跨度跳跃版保留所有记录。最初直接拿前一天的跨度加 1，会漏算
更早仍符合条件的日期。得知可用历史跨度后，用户自行推导了按已存
的跨度回跳的方法，之后把返回值从 num 改为 num+1 以计入当天。
原稿在跳跃分支存 [price,num]，返回 num+1。所存跨度可能少覆盖一天，
后续可能多做检查。单次最坏 O(n)，连续 n 次可保守给出 O(n²) 总时间
上界，额外空间 O(n)。补充分析：若统一存完整跨度 [price,num+1]，
跳跃就会越过各价格所代表的整个区间，相当于通过下标隐式维护栈，
连续 n 次总时间 O(n)，额外空间仍为 O(n)。

最终版从栈底到栈顶维护严格递减的价格，每项同时记录该价格所代表
的历史跨度。当天价格大于或等于栈顶价格时，弹出并把对应跨度加到
当天的 num，然后把当天价格和合并后的跨度存回栈中。相同价格也
计入跨度。每条记录最多入栈、出栈各一次，单次最坏 O(n)，均摊
O(1)，连续 n 次总时间 O(n)，额外空间 O(n)。
AI 简化说明：在空栈或新价小于栈顶时，while 自然跳过，可以用
初始跨度 1 统一处理这些情况。

学习复盘：起初疑惑在不知道后续价格时如何提前建栈，后来理解可以
随每次调用动态维护状态。一度从递增栈出发，遇到弹出的历史价格
无法直接参与跨度计算的问题。经讲解，理解了向递减栈的栈顶合并
历史跨度。学习中遇到过 'int' object is not subscriptable，具体
出错位置未确认。向后索引前要先检查长度，利用 and 短路避免越界。

完成方式：暴力版独立完成，跨度跳跃版经优化思想启发后自主推导，
最终版经栈方向、跨度合并和关键语句提示后自行实现。
"""


class StockSpannerBruteForce:

    def __init__(self):
        self.current=[]
    def next(self, price: int) -> int:
        i=0
        self.current.append(price)
        while i<len(self.current) and self.current[-1-i]<=price:
            i+=1
        return i


class StockSpannerWithSpanJumps:

    def __init__(self):
        self.current=[]
    def next(self, price: int) -> int:
        if not self.current or price<self.current[-1][0]:
            self.current.append([price,1])
            return 1
        else:
            num=self.current[-1][1]
            while num<len(self.current) and price>=self.current[-1-num][0]:
                num+=self.current[-1-num][1]
            self.current.append([price,num])
            return num+1


class StockSpanner:

    def __init__(self):
        self.current=[]
    def next(self, price: int) -> int:
        if not self.current or price<self.current[-1][0]:
            self.current.append([price,1])
            return 1
        else:
            num=1
            while self.current and price>=self.current[-1][0]:
                num+=self.current.pop()[1]
            self.current.append([price,num])
            return num
