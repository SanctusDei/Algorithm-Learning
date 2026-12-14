"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 将有序数组转换为二叉搜索树
Link: https://leetcode.cn/problems/convert-sorted-array-to-binary-search-tree/
Tags: Array, Binary Tree, BST, DFS, Recursion, Divide and Conquer
Approach: Recursive Divide and Conquer (Midpoint Selection)
Time Complexity: O(n)
Space Complexity: O(log n)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:

        def dfs(left: int, right: int) -> TreeNode | None:

            if left >= right:
                return None

            mid = (left + right) // 2

            node = TreeNode(nums[mid])

            node.left = dfs(left, mid)
            node.right = dfs(mid + 1, right)

            return node

        return dfs(0, len(nums))

    def solve(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
