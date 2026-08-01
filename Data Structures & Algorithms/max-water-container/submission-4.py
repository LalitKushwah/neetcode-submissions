import math

class Solution:
    def maxArea(self, heights: List[int]) -> int:
        first, last = 0, len(heights) - 1
        max_area = 0
        while first < last:
            max_area = max(max_area, (last - first) * min(heights[last], heights[first]))
            if heights[last] < heights[first]:
                last -= 1
            else:
                first += 1
        return max_area

        