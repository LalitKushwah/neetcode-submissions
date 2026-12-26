import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low, high = 1, max(piles)
        answer = high
        while low <= high:
            k  = low + (high - low) // 2            
            total_sum = 0
            for p in piles:
                total_sum += (p + k - 1) // k
            if total_sum <= h:
                answer = k
                high = k - 1
            else:
                low = k + 1
        return answer
        