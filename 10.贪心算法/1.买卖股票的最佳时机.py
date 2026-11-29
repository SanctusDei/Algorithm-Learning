"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 买卖股票的最佳时机
Link: https://leetcode.cn/problems/best-time-to-buy-and-sell-stock/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Array, Greedy
Approach: One-pass Greedy
维护历史最低买入价格，每天计算当前卖出的最大利润，
并更新历史最低价格。

Time Complexity: O(n)
Space Complexity: O(1)
"""


from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:

    def maxProfit(self, prices: list[int]) -> int:
        price_min = prices[0]
        ans = 0  

        for price in prices[1:]:

            ans = max(ans, price - price_min)
            price_min = min(price_min, price)
                 
        return ans
     




    def solve(self) -> None:
        prices1 = [7, 6, 4, 3, 1]
        prices2 = [7,1,5,3,6,4]
        print(self.maxProfit(prices1))
        print(self.maxProfit(prices2))


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
