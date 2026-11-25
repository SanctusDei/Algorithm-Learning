"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 零钱充换
Link: https://leetcode.cn/problems/coin-change/description/?envType=study-plan-v2&envId=top-100-liked
Tags: 动态规划、完全背包、广度优先搜索
Approach: 恰好装满的完全背包求最小物品数。二维视角下，状态定义为 dp[i][j]（前 i 种硬币凑出金额 j 的最少枚数），转移时若选当前硬币则向左看同一行 dp[i][j - coin] + 1 以实现硬币的无限叠加。空间压缩为一维数组后，外层枚举硬币、内层从 coin 正序枚举容量（消除越界判断），并用 amount + 1 代替 float('inf')、条件判断代替 min() 以减少开销。
Time Complexity: O(amount * n)，其中 n 为硬币种类数。
Space Complexity: O(amount)（若保留二维表格则为 O(amount * n)，使用滚动数组可进一步优化至 O(max(coins))）。
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf



class Solution:
    
    def coinChange(self, coins: list[int], amount: int) -> int:
        
        dp = [0 if i == 0 else float("inf") for i in range(amount+1)]

        for i in range(1, amount + 1):

            for num in coins:
                
                if num > i:
                    continue
                
                dp[i] = min(dp[i-num] + 1, dp[i])

        return dp[amount] if dp[amount] != float("inf") else -1

    def coinChange2(self, coins: list[int], amount: int)  -> int:
        INF = amount + 1
        dp = [INF] * (amount + 1)
        dp[0] = 0

        coins.sort()
        for coin in coins:
            if coin > amount:
                break
            for i in range(coin, amount + 1):
                if dp[i - coin] + 1 < dp[i]:
                    dp[i] = dp[i - coin] + 1
 
        return dp[amount] if dp[amount] != INF else -1
        


    def solve(self) -> None:

        coins = [1, 2, 5]
        amount = 11

        print(self.coinChange(coins, amount))
        coins2 = [2]
        amount2 = 3

        print(self.coinChange(coins2, amount2))


        pass


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
