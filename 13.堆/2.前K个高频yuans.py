"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 前K个高频元素
Link: https://leetcode.cn/problems/top-k-frequent-elements/?envType=study-plan-v2&envId=top-100-liked
Tags: Hash Table, Bucket Sort

Approach:
    1. 使用哈希表统计元素频率。
    2. 利用频率具有有限整数值域的性质。
    3. 将频率作为桶的下标，存储对应元素。
    4. 从高频桶向低频桶遍历。
    5. 收集 K 个元素后返回。

Time Complexity: O(n)
Space Complexity: O(n)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush, heapreplace
from math import gcd, inf


class Solution:
    
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        """哈希表 + 快排"""

        hashmap = {}

        for num in nums:

            if num not in hashmap:
                hashmap[num] = 1
                continue
            hashmap[num] += 1
        return sorted(hashmap, key= lambda x: hashmap[x] ,reverse= True)[:k]

    def topKFrequent2(self, nums: list[int], k: int) -> list[int]:

        hashmap = Counter(nums)

        heap = []

        for num, freq in hashmap.items():
            if len(heap) < k:
                heappush(heap, (freq, num))

            elif freq > heap[0][0]:
                heapreplace(heap, (freq, num))

        return [num for freq, num in heap ]

    def topKFrequent3(self, nums: list[int], k: int) -> list[int]:
        """哈希表 + 桶排序"""

        hashmap = Counter(nums)

        buckets = [[] for _ in range(len(nums) + 1)]

        for num, freq in hashmap.items():

            buckets[freq].append(num)
        
        ans = []

        for freq in range(len(nums), 0, -1):
            for num in buckets[freq]:
                ans.append(num)

                if len(ans) == k:
                    return ans

        return ans


                





    def solve(self) -> None:
        nums = [1, 1, 1, 2, 2, 3]
        k = 2
        print(self.topKFrequent(nums, k))
        nums = [1]
        k = 1
        print(self.topKFrequent(nums, k))
        nums = [1, 2, 1, 2, 1, 2, 3, 1, 3, 2]
        k = 2
        print(self.topKFrequent(nums, k))
if __name__ == "__main__":
    solution = Solution()
    solution.solve()
