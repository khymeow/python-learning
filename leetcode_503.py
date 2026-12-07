"""
LeetCode 503：下一个更大元素 II
英文名称：Next Greater Element II
难度：Medium
题目地址：https://leetcode.cn/problems/next-greater-element-ii/

数组首尾相接。返回每个位置沿向右方向遇到的第一个严格更大值。
绕一圈仍找不到时记为 -1。数组允许重复值。

把数组遍历两轮来处理回绕，栈中保存 [原始下标, 数值]。遇到更大的
数值时弹出较小的栈顶，用字典记录相应下标的答案。用户用
if x not in dic 保留每个位置第一次找到的更大值。最后用列表推导式
按下标查询字典，缺失时由 get 返回 -1。

学习复盘
用户自主提出双轮遍历。初版用 sorted(nums)[-1] 找最大值，打算在
第二轮前删除栈底最大值。严格更大的比较已保证最大值不会被弹出，
去掉这次排序也省去了 O(n log n) 的开销。
起初用数值作字典键会混淆重复元素。例如 [3, 1, 2, 4, 2] 中，
两个 2 的答案依次为 4 和 3。经提示改用原始下标作键。曾写过
for i in len(nums)，整数不能迭代，改为 range(len(nums))。
改键后还一度按原数组的值查字典，最终改为逐下标查询。

两轮共入栈 2n 次，弹栈次数不超过入栈次数。按字典操作平均 O(1)
计，时间 O(n)，额外空间 O(n)。AI 优化说明：可以只在第一轮入栈，
第二轮处理仍在栈中的下标。这样每个下标最多出栈一次，可以省去
防覆盖判断。也可通过 enumerate 同时获取下标和值。
完成方式：自主提出双轮遍历，经重复元素与下标使用提示后完成。
"""


class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        dic={}
        current=[]
        for _ in range(2):
            for i in range(len(nums)):
                while current and nums[i]>current[-1][1]:
                    x=current.pop()[0]
                    if x not in dic:
                        dic[x]=nums[i]
                current.append([i,nums[i]])
        result = [dic.get(i,-1) for i in range(len(nums))]
        return result
