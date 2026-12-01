"""
LeetCode 304：二维区域和检索：矩阵不可变
英文名称：Range Sum Query 2D - Immutable
难度：Medium
题目地址：https://leetcode.cn/problems/range-sum-query-2d-immutable/

NumMatrix 预处理非空整数矩阵。sumRegion 返回左上角与右下角指定的
矩形区域和，包含边界，单次查询 O(1)。

prefix[i][j] 表示原矩阵前 i 行、前 j 列的矩形和。对于 m 行 n 列，
创建 (m+1) × (n+1) 的前缀和矩阵，用首行和首列的 0 统一边界。
构造时加上方与左侧矩形、减去重复的左上区域、加上当前元素。
用户主动要求逐区域推导该容斥公式，然后进行了基础构造练习。

例如原矩阵为 [[1, 2, 3], [4, 5, 6], [7, 8, 9]]，前缀和矩阵是
[[0, 0, 0, 0], [0, 1, 3, 6], [0, 5, 12, 21], [0, 12, 27, 45]]。
构造 prefix[2][2] 时计算 3 + 5 - 1 + 5 = 12。查询 (1, 1) 到
(2, 2) 时，从到达目标右下角的完整矩形减去上方及左侧，再加回
左上重叠区域，即 45 - 6 - 12 + 1 = 28。

学习复盘
基础练习曾使用 range(m+1) 和 range(n+1) 遍历原矩阵，导致下标超出
正确范围，展示的函数也缺少 return prefix。修正时按原矩阵维度遍历
range(m) 和 range(n)，由递推式处理前缀和的下标偏移。经提示后，
用户报告完成基础构造练习。以下是当时展示的代码。

def build_prefix(matrix: list[list[int]]) -> list[list[int]]:
    m=len(matrix)
    n=len(matrix[0])
    prefix=[[0]*(n+1) for _ in range(m+1)]
    for i in range(m+1):
        for j in range(n+1):
            prefix[i+1][j+1]=prefix[i+1][j]+prefix[i][j+1]-prefix[i][j]+matrix[i][j]

教学补充：列表推导式为每行创建独立列表。用乘法重复同一个行列表
会让各行共享引用，改一行会影响其他行。

正式题目中，用户自行写出了正确的 NumMatrix。收到编程习惯方面的
建议后，用户删除了查询用不到的 self.matrix，并将会遮蔽内置 sum()
的局部变量 sum 改为 result。

初始化时间 O(mn)，单次查询 O(1)，额外空间 O(mn)。
完成方式：学习二维前缀和原理并经提示修正基础练习后，自行完成正式题，
随后调整属性和变量命名。
"""


class NumMatrix:
    def __init__(self, matrix: list[list[int]]):
        m=len(matrix)
        n=len(matrix[0])
        self.prefix=[[0]*(n+1) for _ in range(m+1)]
        for i in range(m):
            for j in range(n):
                self.prefix[i+1][j+1]=self.prefix[i+1][j]+self.prefix[i][j+1]-self.prefix[i][j]+matrix[i][j]


    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        result=self.prefix[row2+1][col2+1]-self.prefix[row2+1][col1]-self.prefix[row1][col2+1]+self.prefix[row1][col1]
        return result
