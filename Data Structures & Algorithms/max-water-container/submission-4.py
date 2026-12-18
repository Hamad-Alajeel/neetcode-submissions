class Solution:
    def maxArea(self, heights: List[int]) -> int:
        lp, rp = 0, len(heights) - 1
        maxArea = 0

        while lp != rp:
            curArea = (rp - lp) * min(heights[lp],heights[rp])
            if heights[lp] < heights[rp]:
                lp += 1
            else:
                rp -= 1
            maxArea = max(maxArea, curArea)
        return maxArea
