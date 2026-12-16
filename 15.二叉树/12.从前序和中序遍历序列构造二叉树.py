"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 从前序与中序遍历序列构建二叉树
Link: https://leetcode.cn/problems/construct-binary-tree-from-preorder-and-inorder-traversal/
Tags: Binary Tree, DFS, Divide and Conquer, Stack, Hash Table
Approach:
    1. Iterative + Stack
    2. Recursive + Divide and Conquer
    3. Recursive + Hash Table + Index

Time Complexity:
    Approach 1: O(n)
    Approach 2: O(n²) worst case
    Approach 3: O(n)

Space Complexity:
    Approach 1: O(h)
    Approach 2: O(n²) worst case
    Approach 3: O(n)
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
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:

        if not preorder:
            return None

        root = TreeNode(preorder[0])

        stack = [root]

        index = 0

        for val in preorder[1:]:
            node = TreeNode(val)

            if stack[-1].val != inorder[index]:
                # 左子树尚未完成
                stack[-1].left = node

            else:
                # 左子树以及完成，向上回溯
                while stack and stack[-1].val == inorder[index]:
                    parent = stack.pop()
                    index += 1

                # 开始构建右子树
                parent.right = node

            stack.append(node)

        return root

    def buildTree2(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        """dfs"""

        if not preorder:
            return None

        root = TreeNode(preorder[0])

        k = inorder.index(root.val)

        root.left = self.buildTree2(preorder[1 : k + 1], inorder[:k])

        root.right = self.buildTree2(preorder[k + 1 :], inorder[k + 1 :])

        return root

    def buildTrlee3(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:

        pos = {val: i for i, val in enumerate(inorder)}
        index = 0

        def dfs(left: int, right: int) -> TreeNode | None:

            if left > right:
                return None

            nonlocal index

            val = preorder[index]
            index += 1

            root = TreeNode(val)
            k = pos[val]

            root.left = dfs(left, k - 1)
            root.right = dfs(k + 1, right)

            return root

        return dfs(0, len(inorder) - 1)

    def solve(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
