"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 相交链表
Link: https://leetcode.cn/problems/intersection-of-two-linked-lists/

Tags: Linked List, Two Pointers, Hash Table

Approach:
    方法一：双指针
    1. p、q 分别从链表 A、B 的头节点出发。
    2. 到达 None 后切换到另一条链表的头节点。
    3. 通过遍历 A+B 和 B+A 抵消两条链表的长度差。
    4. 两指针最终在相交节点或 None 处相遇。

    方法二：哈希表
    1. 遍历链表 A，将节点对象存入哈希集合。
    2. 遍历链表 B，检查节点是否存在于集合中。
    3. 返回第一个共享节点，否则返回 None。

Time Complexity:
    双指针：O(m+n)
    哈希表：O(m+n)（平均）

Space Complexity:
    双指针：O(1)
    哈希表：O(m)
"""
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf
from typing import Optional

class ListNode:
    
    def __init__(self, x):

        self.val = x
        self.next = None

class Solution:

    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> ListNode | None:

        """双指针，交换位置抵消列表长度差"""
        # 状态量
        p, q = headA, headB

        # 不变式: p和q始终移动相同次数, 分别沿着 A->B 和 B->A 前进
        while p is not q:
            """时间复杂度 O(m + n) / 空间复杂度 O(1)"""
            # 转移状态
            p = p.next if p else headB
            q = q.next if q else headA
        
        return p
    
    def getIntersectionNode2(self, headA:ListNode, headB:ListNode) -> ListNode | None:
        """哈希表"""

        visited = set()

        # 遍历链表A, 记录所有节点
        p = headA
        while p:
            visited.add(p)
            p = p.next

        # 遍历链表B,寻找第一个共享节点
        q = headB
        while q:
            if q in visited:
                return q

            q = q.next
        
        return None

        
    def solve(self) -> None:
        
        pass


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
