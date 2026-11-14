"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 环形链表
Link: https://leetcode.cn/problems/linked-list-cycle/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Linked List、Hash Table、Two Pointers、Floyd's Cycle Detection

Approach 1：Hash Set

遍历链表，使用哈希集合记录已经访问过的节点。每次访问节点时，先检查其是否存在于集合中。如果存在，说明该节点被重复访问，链表存在环；否则将其加入集合并继续遍历。如果最终到达 None，则不存在环。
- Time Complexity: \(O(n)\)
- Space Complexity: \(O(n)\)
Approach 2：Floyd's Cycle Detection

使用快慢指针，慢指针每次移动一步，快指针每次移动两步。如果链表存在环，两个指针进入环后，快指针会不断缩短与慢指针之间的相对距离，最终必然相遇；如果不存在环，快指针会先到达链表末尾。
- Time Complexity: \(O(n)\)
- Space Complexity: \(O(1)\)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf

class ListNode:
    def __init__(self, x):

        self.val = x
        self.next = None

class Solution:

    def hasCycle(self, head: ListNode | None ) -> bool:
        """哈希表"""

        p = head
        
        group = set()
        # 不变式p每次前进一格
        
        while p:
            
            if p in group:
                return True

            group.add(p)
            p = p.next

        return False

    def hasCycle2(self, head: ListNode | None) -> bool:
        """双指针: 快慢指针"""

        if head == None or head.next == None:
            return False
        
        fast = slow = head
        # 不变式 快指针始终走两格，慢指针始终走一格
        
        while fast and fast.next: 

            slow = slow.next
            fast = fast.next.next

            if fast is slow:
                return True
        return False 
    def solve(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
