import math

class Solution:
    def maxArea(self, heights: List[int]) -> int:
        first, last = 0, len(heights) - 1
        max_area = 0
        while first < last:
            w = last - first
            h = min(heights[last], heights[first])
            a = w * h
            max_area = max(max_area, a)
            if heights[last] < heights[first]:
                last -= 1
            else:
                first += 1
        return max_area

        