"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 随机链表的复制
Link: https://leetcode.cn/problems/copy-list-with-random-
pointer/description/?envType=study-plan-v2&envId=top-100-
liked
Tags: Linked List, Hash Table
Approach: Two-Pass Iteration with Hash Table
Time Complexity: O(n)
Space Complexity: O(n)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Node:
    def __init__(self, x: int, next: "Node" = None, random: "Node" = None):
        self.val = int(x)
        self.next = next
        self.random = random


class Solution:
    def copyRandomList(self, head: Node | None) -> Node | None:

        hashmap = {}
        cur = head

        while cur:
            hashmap[cur] = Node(cur.val)

            cur = cur.next

        cur = head

        while cur:
            hashmap[cur].next = hashmap.get(cur.next)
            hashmap[cur].random = hashmap.get(cur.random)
            cur = cur.next

        return hashmap.get(head)

    def solve(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
