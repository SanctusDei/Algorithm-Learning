class Solution:
    
    def trap(self, height: list[int]) -> int:
        """双指针"""
        left = 0
        right = len(height) - 1

        left_max = 0
        right_max = 0

        water = 0

        while left <= right:
            if left_max <= right_max:
                left_max = max(left_max, height[left])
                water += left_max - height[left]
                left += 1
            else:
                right_max = max(right_max, height[right])
                water += right_max - height[right]
                right -= 1

        return water


    def trap2(self, height: list[int]) -> int:
        """动态规划"""
        n = len(height)
        leftmax = [0] * n
        rightmax = [0] * n
        water = 0
        
        leftmax[0] = height[0]
        rightmax[n-1] = height[n - 1]
        
        for i in range(1, n):
            leftmax[i] = max(leftmax[i-1], height[i])
            rightmax[n-i-1] = max(rightmax[n-i], height[n-i-1])

        for i in range(n):
            water += min(leftmax[i], rightmax[i]) - height[i]

        return water
    
    def trap3(self, height: list[int]) -> int:

        """单调栈"""
        stack = []
        water = 0

        for right in range(len(height)):

            # 当前柱子比栈顶高，可能形成凹槽
            while stack and height[right] > height[stack[-1]]:
                
                # 凹槽底部
                bottom = stack.pop()

                # 左侧没有挡板，不能接水
                if not stack:
                    break

                # 左边界
                left = stack[-1]

                # 凹槽宽度
                width = right - left - 1

                # 凹槽高度
                bounded_height = min(height[left], height[right])- height[bottom]
                
                water += width * bounded_height
            
            stack.append(right)

        return water


if __name__ == "__main__":
    solution = Solution()
    print(solution.trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))
    print(solution.trap([4, 2, 0, 3, 2, 5]))
    
    print(solution.trap2([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))
    print(solution.trap2([4, 2, 0, 3, 2, 5]))
    
    print(solution.trap3([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))
    print(solution.trap3([4, 2, 0, 3, 2, 5]))

