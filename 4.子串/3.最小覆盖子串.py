"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 最小覆盖子串
Link: https://leetcode.cn/problems/minimum-window-substring/description/?envType=study-plan-v2&envId=top-100-liked
**Tags:** Hash Table, String, Sliding Window, Counter, Two Pointers

**Approach:**
1. 使用 `Counter(t)` 记录目标字符串中每种字符需要出现的次数，并通过 `window` 维护当前窗口内的字符频率。
2. 使用左右双指针构建动态滑动窗口，右指针负责扩大窗口，左指针负责缩小窗口。
3. 使用 `valid` 记录已经满足频率要求的字符种类数量，避免每次遍历整个 Counter。
4. 当 `valid == len(need)` 时，说明当前窗口已经覆盖目标字符串。此时不断移动左指针，尝试寻找更短的有效窗口，并更新最优解。
5. 移除左边界字符时，只有当对应字符的出现次数低于要求，才减少 `valid`。
6. 遍历结束后，根据记录的最优起点和长度返回子串；如果不存在有效窗口，返回空字符串。

**Time Complexity: O(n + m)**

其中 `n = len(s)`，`m = len(t)`。构建 Counter 需要 O(m)，滑动窗口中左右指针各最多移动 n 次，因此总时间复杂度为 O(n + m)。

**Space Complexity: O(m)**

两个 Counter 只维护目标字符串中出现的字符，最多存储 O(m) 个不同字符的频率信息。
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf

class Solution:

    def minWindow(self, s: str, t: str) -> str:
        """废弃"""
        cnt_t = Counter(t)
        cnt_s = {}
        pos: dict[str: int] = {}
        t_list = sorted(t)
        t_set = set(t)
        for i in t_set:
            cnt_s[i] = 0
        for i in range(len(s)):
            if s[i] in set:
                index = cnt_s[s[i]] % (cnt_t[s[i]])
                key = f"{s[i]}_{index}"
                pos[key] = i

    def minWindow2(self, s: str, t: str) -> str:
        """Window Slide + Counter"""

        need = Counter(t)
        window = Counter()

        left = 0
        valid = 0

        best_len = float("inf")
        best_start = 0

        for right, ch in enumerate(s):

            # 1. 将ch 加入窗口
            # 更新 window 和valid
            if ch in need:
                window[ch] += 1
                if window[ch] == need[ch]:
                    valid += 1

            # 2. 如果窗口满足条件
            while valid == len(need):

                # 记录当前窗口长度
                # 更新最优答案
                current_len = right - left + 1
                
                if current_len < best_len:
                    best_len = current_len
                    best_start = left

                # 3. 移除左边字符
                # 更新 window 和 valid
                out = s[left]

                if out in need:
                    if window[out] == need[out]:
                        valid -= 1
                    window[out] -= 1
                left += 1
       
        if best_len == float("inf"):
            return ""
       
       # 根据 best_start 和 best_len 返回结果
        return s[best_start: best_start + best_len ]
             

        



    def solve(self) -> None:
        
        s1 = "ADOBECODEBANC"
        t1 = "ABC"

        s2 = "a"
        t2 = "a"
        
        s3 = "a"
        t3 = "aa"
        
        ans1 = self.minWindow2(s1, t1)
        ans2 = self.minWindow2(s2, t2)
        ans3 = self.minWindow2(s3, t3)
        
        print(ans1)
        print(ans2)
        print(ans3)

if __name__ == "__main__":
    solution = Solution()
    solution.solve()
