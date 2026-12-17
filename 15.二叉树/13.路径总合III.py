"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 路径总合
Link: https://leetcode.cn/problems/path-sum-iii/description/?envType=study-plan-v2&envId=top-100-liked
Tag: Linked List, Tree, DFS, Binary Trees:
Approach: 双 DFS / 前缀和 + 哈希表 + DFS 回溯
Time Complexity: 双 DFS O(nh)（最坏 O(n²)）/ 前缀和 O(n)（平均）
Space Complexity: 双 DFS O(h) / 前缀和 O(n)（哈希表保留计数为 0 的键）
n 为节点数，h 为树高。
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
    def pathSum(self, root: TreeNode, targetSum: int) -> int:
        """双dfs"""

        def pathSumFrom(node: TreeNode | None, target: int) -> int:

            if not node:
                return 0

            ans = int(node.val == target)

            return (
                ans
                + pathSumFrom(node.left, target - node.val)
                + pathSumFrom(node.right, target - node.val)
            )

        def dfs(node: TreeNode | None) -> int:

            if not node:
                return 0

            return pathSumFrom(node, targetSum) + dfs(node.left) + dfs(node.right)

        return dfs(root)

    def pathSum2(self, root: TreeNode, targetSum: int) -> int:
        """前缀和 + 哈希表 + DFS 回溯"""
        prefix = defaultdict(int)
        prefix[0] = 1

        def dfs(node: TreeNode | None, curr_sum: int) -> int:

            if not node:
                return 0

            curr_sum += node.val

            ans = prefix[curr_sum - targetSum]

            prefix[curr_sum] += 1

            ans += dfs(node.left, curr_sum) + dfs(node.right, curr_sum)

            prefix[curr_sum] -= 1

            return ans

        return dfs(root, 0)

    def solve(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
