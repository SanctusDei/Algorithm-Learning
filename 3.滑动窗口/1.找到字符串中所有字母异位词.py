class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        
        len_p = len(p)
        len_s = len(s)
        # print(length)
        p_sorted = "".join(sorted(p))
        #  print(p_sorted)
        answer = []

        if len_p > len_s:
            return []
        for pos in range(len_s - len_p + 1):
            port_sorted = "".join(sorted(s[pos: pos + len_p]))
            if port_sorted == p_sorted:
                answer.append(pos)
        
        return answer

    def findAnagrams2(self, s: str, p: str) -> list[int]:
        """滑动窗口+ 字符匹配"""
        n, m = len(s), len(p)

        if m > n:
            return

        # 记录26个字母出现次数
        p_count = [0] * 26
        window_count = [0] * 26

        # 初始化第一个窗口
        for i in range(m):
            p_count[ord(p[i]) - ord('a')] += 1
            window_count[ord(s[i]) - ord('a')] += 1

        answer = []

        if p_count == window_count:
            answer.append(0)
        
        # 窗口向右移动
        for right in range(m, n):

            # 移除左侧字符
            left = right - m
            window_count[ord(s[left]) - ord('a')] -= 1

            # 添加右侧字符
            window_count[ord(s[right]) - ord('a')] += 1

            if window_count == p_count:
                answer.append(left + 1)
        
        return answer





if __name__ == "__main__":
    
    solution = Solution() 
    print(solution.findAnagrams(s = "cbaebabacd", p = "abc"))
    print(solution.findAnagrams(s = "abab", p = "ab"))
    
    print(solution.findAnagrams2(s = "cbaebabacd", p = "abc"))
    print(solution.findAnagrams2(s = "abab", p = "ab"))

    

