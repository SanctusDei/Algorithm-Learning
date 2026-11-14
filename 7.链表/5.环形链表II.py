"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 环形链表II
Link:https://leetcode.cn/problems/linked-list-cycle-ii/description/?envType=study-plan-v2&envId=top-100-likedTags:
Approach: 使用 Floyd 快慢指针算法。首先让慢指针每次移动一步，快指针每次移动两步。如果存在环，两者必然相遇。随后将一个指针重新指向 head，另一个指针留在相遇点，两个指针每次各移动一步，最终相遇的位置就是环的入口节点。如果不存在环，则返回 None。

Time Complexity: \(O(n)\)，快慢指针寻找相遇点和定位环入口均为线性时间复杂度。

Space Complexity: \(O(1)\)，只使用固定数量的指针，不需要额外存储空间。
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
    
    def detectCycle(self, head: ListNode | None) -> ListNode | None:
        """依旧快慢指针"""

        if head is None or head.next is None:
            
            return None

        fast = slow = head
        
        while fast and fast.next:

            slow = slow.next
            fast = fast.next.next

            if slow is fast:
                break 

        if fast is not slow:
            return None
        
        slow = head
        while slow is not fast:
            slow = slow.next
            fast = fast.next
        return slow 
        

    def solve(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
