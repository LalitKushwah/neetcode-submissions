import math

class Solution:
    def maxArea(self, heights: List[int]) -> int:
        res = 0
        p1, p2 = 0, len(heights) - 1
        while p1 < p2:
            w = p2 - p1
            h = min(heights[p1], heights[p2])
            a = w * h
            res = max(a, res)
            if heights[p1] < heights[p2]:
                p1 += 1
            else:
                p2 -= 1
        return res

        