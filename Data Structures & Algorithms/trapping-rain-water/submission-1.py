class Solution:
    def trap(self, height) -> int:
        resL = [0]
        resR = [0] * len(height)
        minLeftRight = []
        result = []

        maxLeftSoFar = height[0]
        p = len(height) - 2
        maxRightSoFar = height[len(height)-1]

        for i in range(len(height)):
            if i == 0:
                continue
            resL.append(maxLeftSoFar)
            maxLeftSoFar = max(height[i], maxLeftSoFar)

        while p >= 0:
            resR[p] = maxRightSoFar
            maxRightSoFar = max(maxRightSoFar, height[p])
            p -= 1
        
        for i in range(len(height)):
            minLeftRight.append(min(resL[i], resR[i]))
        
        for i in range(len(height)):
            cap = minLeftRight[i] - height[i]
            if cap > 0:
                result.append(cap)
        return sum(result)


    
    
            