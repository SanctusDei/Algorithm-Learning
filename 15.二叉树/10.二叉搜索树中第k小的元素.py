"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 二叉搜索树中第 K 小的元素
Link: https://leetcode.cn/problems/kth-smallest-element-in-a-bst/?envType=study-plan-v2&envId=top-100-liked
Tags: Tree, Binary Search Tree, DFS, Inorder Traversal, Recursion
Approach: 中序遍历 + 提前终止
Time Complexity: O(h + k)
Space Complexity: O(h)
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
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:

        ans = 0
        num = 0

        def dfs(node: TreeNode | None) -> None:
            nonlocal ans, num

            if not node:
                return

            dfs(node.left)

            if num == k:
                return

            num += 1

            if num == k:
                ans = node.val
                return

            dfs(node.right)

        dfs(root)
        return ans

    def kthSmallest2(self, root: TreeNode | None, k: int) -> int:

        def dfs(node: TreeNode | None) -> TreeNode | None:

            nonlocal k

            if not node:
                return None

            left = dfs(node.left)

            if left:
                return left

            k -= 1

            if k == 0:
                return node

            return dfs(node.right)

        return dfs(root).val

    def kthSmallest3(self, root: TreeNode | None, k: int) -> int:

        stack = []
        cur = root

        while cur or stack:
            while cur:
                stack.append(cur)
                cur = cur.left

            cur = stack.pop()
            k -= 1

            if k == 0:
                return cur.val

            cur = cur.right

    def solve(self) -> None:

        pass


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
