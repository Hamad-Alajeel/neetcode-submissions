class Solution:
    def trap(self, height: List[int]) -> int:
        leftList = [0] * len(height)
        rightList = [0] * len(height)
        maxLeft = 0
        maxRight = 0
        total = 0
        for i in range(0,len(height)-1):
            maxLeft = max(maxLeft, height[i])
            maxRight = max(maxRight, height[len(height)-1-i])
            leftList[i+1] = maxLeft
            rightList[len(height)-2-i] = maxRight

        for i in range(len(height)):
            curWater = min(leftList[i],rightList[i]) - height[i]
            if curWater > 0:
                total += curWater
        return total 
