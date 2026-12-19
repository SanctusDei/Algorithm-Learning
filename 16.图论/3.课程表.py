"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 课程表
Link: https://leetcode.cn/problems/course-schedule/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Graph, DFS, Topological Sort
Approach: DFS with Three-Color Marking (Cycle Detection)
Time Complexity: O(V + E)
Space Complexity: O(V + E)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:

        graph = [[] for _ in range(numCourses)]

        for a, b in prerequisites:
            graph[b].append(a)

        state = [0] * numCourses

        # order = []

        def dfs(u: int) -> bool:

            state[u] = 1

            for v in graph[u]:
                if state[v] == 1:
                    return False

                if state[v] == 0 and not dfs(v):
                    return False

            state[u] = 2

            # order.append(u)

            return True

        for u in range(numCourses):
            if state[u] == 0 and not dfs(u):
                return False

        return True

    def solve(self) -> None:

        numCourses = 2
        prerequisites = [[1, 0]]
        print(self.canFinish(numCourses, prerequisites))

        numCourses = 2
        prerequisites = [[1, 0], [0, 1]]
        print(self.canFinish(numCourses, prerequisites))


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
