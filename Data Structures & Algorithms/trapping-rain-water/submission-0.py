class Solution:
    def trap(self, height) -> int:
        max_left = [] * len(height)
        max_right = [0] * len(height)
        max_so_far_left = 0
        max_so_far_right = 0
        for i in range(len(height)):
            if i > 0:
                max_so_far_left = max(height[i-1], max_so_far_left)
            max_left.append(max_so_far_left)
        for i in range(len(height) - 1, -1, -1):
            max_right[i] = max_so_far_right
            max_so_far_right = max(height[i], max_so_far_right)
        sum = 0
        for i in range(len(height)):
            sum += max(0, min(max_left[i], max_right[i]) - height[i])
        return sum           
