"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 二叉树的层序遍历
Link: https://leetcode.cn/problems/binary-tree-level-order-traversal/
Tags: Binary Tree, BFS, Queue
Approach: Breadth-First Search (Level-by-Level Traversal)
Time Complexity: O(n)
Space Complexity: O(w), O(n) in the worst case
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
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:

        if not root:
            return []

        q = deque()

        ans = []

        q.append(root)

        while q:
            num = 0

            temp = []

            size = len(q)

            while num < size:
                node = q.popleft()

                if node.left:
                    q.append(node.left)

                if node.right:
                    q.append(node.right)

                temp.append(node.val)
                num += 1

            ans.append(temp)

        return ans

    def solve(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
